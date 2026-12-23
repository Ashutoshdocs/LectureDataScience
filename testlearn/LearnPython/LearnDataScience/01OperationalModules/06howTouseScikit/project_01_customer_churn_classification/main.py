
from pathlib import Path  # Import Path to work with file and folder locations
import json  # Import json to save model evaluation metrics in JSON format
import logging  # Import logging to record information about model training

import joblib  # Import joblib to save the trained machine learning model
import matplotlib.pyplot as plt  # Import Matplotlib to create charts and visualizations
import pandas as pd  # Import Pandas to load and manipulate customer data

from sklearn.compose import ColumnTransformer  # Import ColumnTransformer to apply different preprocessing to different columns
from sklearn.impute import SimpleImputer  # Import SimpleImputer to replace missing values
from sklearn.linear_model import LogisticRegression  # Import LogisticRegression for binary classification
from sklearn.metrics import (  # Import different metrics to evaluate model performance
    accuracy_score, precision_score, recall_score, f1_score,  # Import accuracy, precision, recall, and F1-score
    roc_auc_score, classification_report, ConfusionMatrixDisplay  # Import ROC-AUC, classification report, and confusion matrix
)
from sklearn.model_selection import train_test_split  # Import train_test_split to divide data into training and testing sets
from sklearn.pipeline import Pipeline  # Import Pipeline to combine preprocessing and model training steps
from sklearn.preprocessing import OneHotEncoder, StandardScaler  # Import OneHotEncoder for categories and StandardScaler for numerical values


BASE_DIR = Path(__file__).resolve().parent  # Get the absolute path of the folder containing this Python file
INPUT_DIR = BASE_DIR / "data" / "input"  # Define the folder containing the input customer dataset
OUTPUT_DIR = BASE_DIR / "output"  # Define the folder where model outputs will be saved
LOG_DIR = BASE_DIR / "logs"  # Define the folder where log files will be stored

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  # Create the output folder if it does not already exist
LOG_DIR.mkdir(parents=True, exist_ok=True)  # Create the logs folder if it does not already exist


logging.basicConfig(  # Configure the logging system
    filename=LOG_DIR / "churn_training.log",  # Save log messages in this file
    level=logging.INFO,  # Record INFO-level messages and more serious messages
    format="%(asctime)s %(levelname)s %(message)s",  # Define the format of each log message
)


def main():  # Define the main function that runs the complete machine learning workflow

    df = pd.read_csv(INPUT_DIR / "customers.csv")  # Load customer information from the CSV file into a Pandas DataFrame
    target = "churn"  # Specify the column that contains the answer we want the model to predict

    # Separate model inputs from the target column.
    X = df.drop(columns=[target, "customer_id"])  # Create input features by removing churn and customer_id columns
    y = df[target]  # Store the churn column separately as the target variable

    numeric_features = X.select_dtypes(include="number").columns.tolist()  # Find all numerical columns and store their names in a list
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()  # Find all non-numerical columns and store their names in a list

    # Define independent preprocessing paths for numerical and categorical data.
    numeric_pipeline = Pipeline([  # Create a preprocessing pipeline for numerical columns
        ("imputer", SimpleImputer(strategy="median")),  # Replace missing numerical values with the median of each column
        ("scaler", StandardScaler()),  # Standardize numerical values so they have comparable scales
    ])

    categorical_pipeline = Pipeline([  # Create a preprocessing pipeline for categorical columns
        ("imputer", SimpleImputer(strategy="most_frequent")),  # Replace missing categories with the most frequently occurring value
        ("encoder", OneHotEncoder(handle_unknown="ignore")),  # Convert categories into numerical columns and safely handle unseen categories
    ])

    preprocessor = ColumnTransformer([  # Combine the numerical and categorical preprocessing pipelines
        ("numeric", numeric_pipeline, numeric_features),  # Apply the numerical pipeline only to numerical columns
        ("categorical", categorical_pipeline, categorical_features),  # Apply the categorical pipeline only to categorical columns
    ])

    # Stratification preserves the churn/non-churn ratio in both partitions.
    X_train, X_test, y_train, y_test = train_test_split(  # Divide the input features and target into training and testing datasets
        X, y, test_size=0.25, random_state=42, stratify=y  # Use 75% for training, 25% for testing, and preserve the target class ratio
    )

    model = Pipeline([  # Create one complete pipeline containing preprocessing and machine learning
        ("preprocessor", preprocessor),  # First clean, scale, and encode the input data
        ("classifier", LogisticRegression(max_iter=1500, random_state=42)),  # Then train Logistic Regression with up to 1500 iterations
    ])

    model.fit(X_train, y_train)  # Train the complete pipeline using the training data and actual churn labels

    predictions = model.predict(X_test)  # Predict whether each customer in the test dataset will churn
    probabilities = model.predict_proba(X_test)[:, 1]  # Get the predicted probability of the positive class, assumed to be churn = 1

    metrics = {  # Create a dictionary to store the model evaluation results
        "accuracy": accuracy_score(y_test, predictions),  # Calculate the percentage of all predictions that are correct
        "precision": precision_score(y_test, predictions, zero_division=0),  # Calculate how many predicted churn customers actually churned
        "recall": recall_score(y_test, predictions, zero_division=0),  # Calculate how many actual churn customers were correctly identified
        "f1": f1_score(y_test, predictions, zero_division=0),  # Calculate the balance between precision and recall
        "roc_auc": roc_auc_score(y_test, probabilities),  # Measure how well the model distinguishes between churn and non-churn customers
        "train_rows": int(len(X_train)),  # Store the number of rows used for model training
        "test_rows": int(len(X_test)),  # Store the number of rows used for model testing
    }

    # Save metrics, per-class report, predictions, and the full pipeline.
    (OUTPUT_DIR / "metrics.json").write_text(  # Create and write the evaluation metrics into a JSON file
        json.dumps(metrics, indent=4), encoding="utf-8"  # Convert the metrics dictionary into readable JSON text
    )

    (OUTPUT_DIR / "classification_report.txt").write_text(  # Create a text file containing detailed classification results
        classification_report(y_test, predictions, zero_division=0),  # Generate precision, recall, F1-score, and support for each class
        encoding="utf-8"  # Use UTF-8 encoding when writing the report
    )

    result = X_test.copy()  # Create a copy of the test input data so we can attach prediction results
    result["actual_churn"] = y_test  # Add the real churn values from the original dataset
    result["predicted_churn"] = predictions  # Add the churn predictions made by the model
    result["churn_probability"] = probabilities  # Add the predicted probability of churn for each customer
    result.to_csv(OUTPUT_DIR / "predictions.csv", index=False)  # Save the actual values and predictions into a CSV file

    joblib.dump(model, OUTPUT_DIR / "churn_model.joblib")  # Save the complete trained pipeline so it can be reused later

    fig, ax = plt.subplots(figsize=(6, 5))  # Create a figure and chart area with a width of 6 and height of 5 inches
    ConfusionMatrixDisplay.from_predictions(y_test, predictions, ax=ax, cmap="Blues")  # Draw a confusion matrix comparing actual and predicted classes
    ax.set_title("Customer Churn — Confusion Matrix")  # Add a title to the confusion matrix chart
    fig.tight_layout()  # Adjust chart spacing to prevent labels from being cut off
    fig.savefig(OUTPUT_DIR / "confusion_matrix.png", dpi=180, bbox_inches="tight")  # Save the confusion matrix as a high-resolution PNG image
    plt.close(fig)  # Close the figure to release memory after saving it

    logging.info("Churn model trained. Metrics: %s", metrics)  # Record the model training results in the log file

    print("Customer churn model evaluation:")  # Display a heading for the evaluation results

    for key, value in metrics.items():  # Loop through every metric and its calculated value
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")  # Print decimal metrics to four places and integer metrics normally

    print(f"Artifacts saved in: {OUTPUT_DIR}")  # Display the folder where all generated files are stored


if __name__ == "__main__":  # Check whether this Python file is being executed directly
    main()  # Execute the main function
