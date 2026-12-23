from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


FEATURES = [
    "study_hours",
    "attendance_percent",
    "previous_marks",
    "assignments_completed",
    "sleep_hours",
]
TARGET = "final_marks"


def main():
    # Find the CSV beside this script, regardless of the terminal's current folder.
    csv_path = Path(__file__).with_name("student_marks.csv")

    if not csv_path.exists():
        print("CSV file not found.")
        print("Keep student_marks.csv in the same folder as predict.py.")
        return

    # 1. Load the dataset.
    data = pd.read_csv(csv_path)
    print("\n=== MULTIPLE LINEAR REGRESSION: STUDENT MARKS ===")
    print(f"Loaded {len(data)} student records from {csv_path.name}")

    # 2. Separate multiple input features (X) from the target (y).
    X = data[FEATURES]
    y = data[TARGET]

    # 3. Split the records: training examples teach the model;
    #    testing examples are held aside to evaluate it.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42
    )

    # 4. Create and train a Multiple Linear Regression model.
    model = LinearRegression()
    model.fit(X_train, y_train)

    # 5. Evaluate using records that were not used for training.
    test_predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, test_predictions)

    print("\n--- Dataset split ---")
    print(f"Training records: {len(X_train)}")
    print(f"Testing records : {len(X_test)}")

    print("\n--- Model evaluation on test data ---")
    print(f"MAE  : {mean_absolute_error(y_test, test_predictions):.2f} marks")
    print(f"MSE  : {mse:.2f} marks squared")
    print(f"RMSE : {mse ** 0.5:.2f} marks")
    print(f"R-squared (R²): {r2_score(y_test, test_predictions):.3f}")

    # 6. Display the equation terms learned by the model.
    print("\n--- Coefficients learned by the model ---")
    for feature, coefficient in zip(FEATURES, model.coef_):
        print(f"{feature:25s}: {coefficient:8.3f}")
    print(f"{'Intercept':25s}: {model.intercept_:8.3f}")

    # 7. Collect values for one new student and predict their final marks.
    print("\n--- Enter a new student's details ---")
    print("Use numeric values. Attendance and previous marks should be 0-100.")

    try:
        values = {
            "study_hours": float(input("Study hours per day: ")),
            "attendance_percent": float(input("Attendance percentage (0-100): ")),
            "previous_marks": float(input("Previous marks (0-100): ")),
            "assignments_completed": float(input("Assignments completed: ")),
            "sleep_hours": float(input("Sleep hours per day: ")),
        }

        if not 0 <= values["attendance_percent"] <= 100:
            raise ValueError("Attendance must be between 0 and 100.")
        if not 0 <= values["previous_marks"] <= 100:
            raise ValueError("Previous marks must be between 0 and 100.")
        if any(value < 0 for value in values.values()):
            raise ValueError("Input values cannot be negative.")

        # DataFrame column names and order must match the training features.
        new_student = pd.DataFrame([values], columns=FEATURES)
        predicted_marks = model.predict(new_student)[0]

        print("\n========== PREDICTION RESULT ==========")
        print(f"Estimated final marks: {predicted_marks:.2f} / 100")
        print("=======================================")
        print("This is a practice estimate, not a guaranteed exam result.")

    except ValueError as error:
        print(f"\nInvalid input: {error}")
        print("Run the program again and enter valid numeric values.")


if __name__ == "__main__":
    main()
