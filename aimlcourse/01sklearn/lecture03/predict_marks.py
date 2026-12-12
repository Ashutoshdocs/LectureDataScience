from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


# Keep the CSV beside this Python file.
CSV_FILE = Path(__file__).with_name("students.csv")

FEATURE_COLUMNS = [
    "study_hours",
    "attendance_percent",
    "previous_marks",
    "assignments_completed",
    "sleep_hours",
]


def ask_number(question, minimum=None, maximum=None, whole_number=False):
    """Ask until the user enters a valid number."""
    while True:
        answer = input(question).strip()

        try:
            value = float(answer)

            if minimum is not None and value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter a value no greater than {maximum}.")
                continue

            if whole_number and not value.is_integer():
                print("Please enter a whole number.")
                continue

            return int(value) if whole_number else value

        except ValueError:
            print("Please enter a number, for example 6 or 75.5.")


def main():
    # 1. Read the CSV file.
    if not CSV_FILE.exists():
        print(f"Could not find the CSV file: {CSV_FILE}")
        print("Keep students.csv in the same folder as this Python file.")
        return

    df = pd.read_csv(CSV_FILE)

    # 2. Check that the CSV has the columns this program needs.
    required_columns = FEATURE_COLUMNS + ["final_marks"]
    missing_columns = [column for column in required_columns if column not in df.columns]

    if missing_columns:
        print("The CSV is missing these required columns:")
        for column in missing_columns:
            print(f"- {column}")
        return

    # 3. Separate features (X) and target (y).
    X = df[FEATURE_COLUMNS]
    y = df["final_marks"]

    if len(df) < 4:
        print("Please add at least 4 student rows to students.csv before running.")
        return

    # 4. Split data: some examples teach the model; the rest test it.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42
    )

    # 5. Create and train the model.
    model = LinearRegression()
    model.fit(X_train, y_train)

    # 6. Check the model on examples it did not train on.
    test_predictions = model.predict(X_test)
    error = mean_absolute_error(y_test, test_predictions)

    print("\nStudent Marks Prediction")
    print("-----------------------")
    print(f"CSV rows loaded: {len(df)}")
    print(f"Rows used for training: {len(X_train)}")
    print(f"Rows used for testing: {len(X_test)}")
    print(f"Mean Absolute Error (MAE): {error:.2f} marks")

    # 7. Ask the user for a new student's information.
    print("\nEnter the new student's information.")

    study_hours = ask_number(
        "How many hours does the student study per day? ",
        minimum=0,
        maximum=24
    )
    attendance = ask_number(
        "What is the student's attendance percentage? ",
        minimum=0,
        maximum=100
    )
    previous_marks = ask_number(
        "What were the student's previous marks (out of 100)? ",
        minimum=0,
        maximum=100
    )
    assignments = ask_number(
        "How many assignments has the student completed? ",
        minimum=0,
        whole_number=True
    )
    sleep_hours = ask_number(
        "How many hours does the student sleep per day? ",
        minimum=0,
        maximum=24
    )

    # 8. Put the answers into a one-row table with the same feature names.
    new_student = pd.DataFrame(
        [[study_hours, attendance, previous_marks, assignments, sleep_hours]],
        columns=FEATURE_COLUMNS
    )

    # 9. Ask the trained model to predict.
    predicted_marks = model.predict(new_student)[0]

    # Marks are usually between 0 and 100. Keep the displayed estimate in that range.
    displayed_marks = max(0, min(100, predicted_marks))

    print("\nPrediction")
    print("----------")
    print(f"Estimated final marks: {displayed_marks:.1f} / 100")
    print("\nThis is an estimate from a small teaching dataset, not a guaranteed result.")


if __name__ == "__main__":
    main()
