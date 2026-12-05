
from pathlib import Path  # Import Path to work with file and folder locations
import logging  # Import logging to record information about model training

import joblib  # Import joblib to save the trained machine learning model
import matplotlib.pyplot as plt  # Import Matplotlib to create graphs and visualizations
import pandas as pd  # Import Pandas to load and manipulate house price data

from sklearn.compose import ColumnTransformer  # Import ColumnTransformer to apply different preprocessing to different columns
from sklearn.ensemble import RandomForestRegressor  # Import Random Forest for predicting continuous numerical values
from sklearn.impute import SimpleImputer  # Import SimpleImputer to handle missing values
from sklearn.linear_model import LinearRegression  # Import Linear Regression for predicting house prices
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score  # Import regression evaluation metrics
from sklearn.model_selection import train_test_split  # Import train_test_split to divide data into training and testing sets
from sklearn.pipeline import Pipeline  # Import Pipeline to combine preprocessing and model training
from sklearn.preprocessing import OneHotEncoder, StandardScaler  # Import OneHotEncoder for categories and StandardScaler for numerical data


BASE_DIR = Path(__file__).resolve().parent  # Get the absolute path of the folder containing this Python file
INPUT_DIR = BASE_DIR / "data" / "input"  # Define the folder containing the input dataset
OUTPUT_DIR = BASE_DIR / "output"  # Define the folder where model results will be saved
LOG_DIR = BASE_DIR / "logs"  # Define the folder where log files will be stored

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  # Create the output folder if it does not already exist
LOG_DIR.mkdir(parents=True, exist_ok=True)  # Create the logs folder if it does not already exist


logging.basicConfig(  # Configure the logging system
    filename=LOG_DIR / "house_price_training.log",  # Save log messages in this file
    level=logging.INFO,  # Record INFO-level messages and more serious messages
    format="%(asctime)s %(levelname)s %(message)s"  # Define the format of each log message
)


def make_preprocessor(numeric_features, categorical_features):  # Define a reusable function to prepare numerical and categorical columns

    numeric = Pipeline([  # Create a preprocessing pipeline for numerical columns
        ("imputer", SimpleImputer(strategy="median")),  # Replace missing numerical values with the median
        ("scaler", StandardScaler()),  # Standardize numerical values so they have comparable scales
    ])

    categorical = Pipeline([  # Create a preprocessing pipeline for categorical columns
        ("imputer", SimpleImputer(strategy="most_frequent")),  # Replace missing categories with the most frequently occurring value
        ("encoder", OneHotEncoder(handle_unknown="ignore")),  # Convert text categories into numerical columns and ignore unseen categories
    ])

    return ColumnTransformer([  # Combine both preprocessing pipelines into one transformer
        ("numeric", numeric, numeric_features),  # Apply numerical preprocessing to numerical columns
        ("categorical", categorical, categorical_features),  # Apply categorical preprocessing to categorical columns
    ])


def main():  # Define the main function that runs the complete machine learning workflow

    df = pd.read_csv(INPUT_DIR / "houses.csv")  # Load house information from the CSV file into a Pandas DataFrame

    X = df.drop(columns=["sale_price", "property_id"])  # Create input features by removing the target price and property identifier
    y = df["sale_price"]  # Store the actual house sale prices as the target variable

    numeric_features = X.select_dtypes(include="number").columns.tolist()  # Identify all numerical input columns
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()  # Identify all categorical or text-based input columns

    X_train, X_test, y_train, y_test = train_test_split(  # Divide the dataset into training and testing portions
        X, y, test_size=0.25, random_state=42  # Use 75% of the data for training and 25% for testing
    )

    estimators = {  # Create a dictionary containing the machine learning models we want to compare
        "Linear Regression": LinearRegression(),  # Create a Linear Regression model
        "Random Forest": RandomForestRegressor(  # Create a Random Forest Regression model
            n_estimators=250,  # Build 250 decision trees inside the Random Forest
            min_samples_leaf=2,  # Require at least two training samples in each leaf
            random_state=42,  # Make the model results reproducible
            n_jobs=-1  # Use all available CPU cores to train the trees
        ),
    }

    fitted = {}  # Create an empty dictionary to store trained models and their predictions
    rows = []  # Create an empty list to store evaluation results for each model

    for name, estimator in estimators.items():  # Loop through each model in the dictionary

        pipeline = Pipeline([  # Create a complete pipeline for preprocessing and model training
            ("preprocessor", make_preprocessor(numeric_features, categorical_features)),  # Prepare numerical and categorical input features
            ("model", estimator),  # Apply the selected machine learning model after preprocessing
        ])

        pipeline.fit(X_train, y_train)  # Train the preprocessing steps and model using the training dataset

        prediction = pipeline.predict(X_test)  # Predict house prices for the test dataset

        mse = mean_squared_error(y_test, prediction)  # Calculate Mean Squared Error between actual and predicted prices

        rows.append({  # Add the evaluation results of the current model to the results list
            "model": name,  # Store the model name
            "mae": mean_absolute_error(y_test, prediction),  # Calculate Mean Absolute Error
            "rmse": mse ** 0.5,  # Calculate Root Mean Squared Error by taking the square root of MSE
            "r2": r2_score(y_test, prediction),  # Calculate R-squared to measure how well the model explains price variation
        })

        fitted[name] = (pipeline, prediction)  # Store the trained pipeline and its predictions for later use

    comparison = pd.DataFrame(rows).sort_values("mae")  # Convert evaluation results into a DataFrame and sort by lowest MAE

    comparison.to_csv(OUTPUT_DIR / "model_comparison.csv", index=False)  # Save the model comparison results into a CSV file

    best_name = comparison.iloc[0]["model"]  # Select the model name from the first row because it has the lowest MAE

    best_pipeline, best_prediction = fitted[best_name]  # Retrieve the trained best model and its predictions

    joblib.dump(best_pipeline, OUTPUT_DIR / "best_house_price_model.joblib")  # Save the complete best preprocessing and model pipeline

    result = X_test.copy()  # Create a copy of the test input data to store actual and predicted prices
    result["actual_price"] = y_test  # Add the actual house sale prices
    result["predicted_price"] = best_prediction  # Add the prices predicted by the best model

    result.to_csv(OUTPUT_DIR / "predictions.csv", index=False)  # Save actual and predicted prices into a CSV file

    fig, ax = plt.subplots(figsize=(7, 6))  # Create a graph with a width of 7 and height of 6 inches

    ax.scatter(y_test, best_prediction, alpha=0.75)  # Draw a scatter plot comparing actual prices with predicted prices

    low = min(float(y_test.min()), float(best_prediction.min()))  # Find the smallest value across actual and predicted prices
    high = max(float(y_test.max()), float(best_prediction.max()))  # Find the largest value across actual and predicted prices

    ax.plot(  # Draw a reference line representing perfect predictions
        [low, high],  # Set the starting and ending X-axis values
        [low, high],  # Set the starting and ending Y-axis values
        linestyle="--",  # Display the reference line as a dashed line
        color="red",  # Set the reference line color to red
        label="Perfect prediction"  # Give the reference line a legend label
    )

    ax.set_title(f"Actual vs Predicted House Prices — {best_name}")  # Set the graph title and include the selected model name
    ax.set_xlabel("Actual sale price")  # Set the X-axis label
    ax.set_ylabel("Predicted sale price")  # Set the Y-axis label
    ax.legend()  # Display the legend explaining the reference line
    ax.grid(alpha=0.25)  # Display a light grid to make the graph easier to read

    fig.tight_layout()  # Adjust graph spacing so labels and titles are not cut off

    fig.savefig(  # Save the graph as a PNG image
        OUTPUT_DIR / "actual_vs_predicted.png",  # Specify the image output location
        dpi=180,  # Set the image resolution to 180 dots per inch
        bbox_inches="tight"  # Remove unnecessary whitespace around the saved graph
    )

    plt.close(fig)  # Close the graph to release memory after saving it

    logging.info("House price models evaluated. Best model: %s", best_name)  # Record the selected model name in the log file

    print(comparison.to_string(index=False))  # Display the comparison table without the default DataFrame index
    print(f"Best model: {best_name}")  # Display the name of the model with the lowest MAE
    print(f"Artifacts saved in: {OUTPUT_DIR}")  # Display the folder containing all generated output files


if __name__ == "__main__":  # Check whether this Python file is being executed directly
    main()  # Execute the main function
