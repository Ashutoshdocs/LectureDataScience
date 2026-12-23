"""
MAE and R² - Gradual Improvement Teaching Demo

Run:
    python mae_r2_demo.py

This program:
1. Trains a real Linear Regression model.
2. Calculates MAE and R² for its predictions.
3. Runs a separate, controlled prediction-improvement exercise.
4. Shows MAE decreasing and R² increasing as predictions approach actual values.
5. Demonstrates the perfect-prediction case: MAE = 0 and R² = 1.

The improvement exercise is for understanding metrics. It is not model training.
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


# ------------------------------------------------------------
# PART 1: Our small teaching dataset
# ------------------------------------------------------------

# X = input feature (study hours)
# y = actual target values (exam scores)
data = pd.DataFrame({
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "exam_score":  [50, 60, 70, 80, 90, 100, 110, 120, 130, 140],
})

X = data[["study_hours"]]
y = data["exam_score"]


def show_metrics(actual, predicted, title):
    """Calculate and print MAE and R², plus the row-by-row errors."""
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    errors = actual - predicted
    absolute_errors = np.abs(errors)

    mae = mean_absolute_error(actual, predicted)
    r2 = r2_score(actual, predicted)

    report = pd.DataFrame({
        "Actual": actual,
        "Predicted": predicted,
        "Error (actual - predicted)": errors,
        "Absolute error": absolute_errors,
    })

    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)
    print(report.round(2).to_string(index=False))
    print("-" * 72)
    print(f"Sum of absolute errors : {absolute_errors.sum():.2f}")
    print(f"Number of examples     : {len(actual)}")
    print(f"MAE                    : {mae:.4f}")
    print(f"R²                     : {r2:.4f}")
    print("-" * 72)

    if np.isclose(mae, 0):
        print("MAE interpretation: 0 means every prediction is exact.")
    else:
        print(
            f"MAE interpretation: predictions are {mae:.2f} "
            "target points away on average."
        )

    if np.isclose(r2, 1):
        print("R² interpretation: 1 means a perfect fit on these examples.")
    elif np.isclose(r2, 0):
        print("R² interpretation: same squared error as predicting the actual mean.")
    elif r2 < 0:
        print("R² interpretation: worse than predicting the actual mean.")
    else:
        print(
            f"R² interpretation: squared error is {r2 * 100:.1f}% "
            "lower than the mean-baseline squared error."
        )

    return mae, r2


def calculate_metrics_manually(actual, predicted, explain=False):
    """Calculate MAE and R² using the formulas, without metric functions."""
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    absolute_errors = np.abs(actual - predicted)
    mae_manual = np.sum(absolute_errors) / len(actual)

    actual_mean = np.mean(actual)
    ss_res = np.sum((actual - predicted) ** 2)
    ss_tot = np.sum((actual - actual_mean) ** 2)

    # R² is undefined when all actual values are identical (SS_tot = 0).
    r2_manual = 1 - (ss_res / ss_tot) if not np.isclose(ss_tot, 0) else float("nan")

    if explain:
        print("\nMANUAL CALCULATION")
        print("-" * 72)
        print("MAE = sum of absolute errors / number of examples")
        print(f"MAE = {absolute_errors.sum():.2f} / {len(actual)}")
        print(f"MAE = {mae_manual:.4f}")
        print()
        print(f"Mean of actual values (y-bar) = {actual_mean:.2f}")
        print(f"SS_res = sum((actual - predicted)^2) = {ss_res:.2f}")
        print(f"SS_tot = sum((actual - actual mean)^2) = {ss_tot:.2f}")
        print("R² = 1 - (SS_res / SS_tot)")
        print(f"R² = 1 - ({ss_res:.2f} / {ss_tot:.2f})")
        print(f"R² = {r2_manual:.4f}")

    return mae_manual, r2_manual


def ask_for_prediction_values(actual, suggested):
    """Allow the learner to accept suggested values or type a full prediction list."""
    print("\nSuggested predictions (closer to actual values):")
    print(", ".join(f"{value:.1f}" for value in suggested))
    print("\nYou can:")
    print("  1. Press Enter to accept the suggested predictions.")
    print("  2. Type your own comma-separated predictions.")
    print("     Example: 49, 59, 69, 79, 89, 99, 109, 119, 129, 139")

    while True:
        answer = input("\nYour predictions: ").strip()

        if answer == "":
            return np.asarray(suggested, dtype=float)

        try:
            values = [float(item.strip()) for item in answer.split(",")]
            if len(values) != len(actual):
                print(f"Please enter exactly {len(actual)} numbers.")
                continue
            return np.asarray(values, dtype=float)
        except ValueError:
            print("Invalid input. Enter numbers separated by commas, or press Enter.")


def main():
    print("\nMAE AND R² - LINEAR REGRESSION TEACHING PRACTICAL")
    print("=" * 72)

    print("\nDATASET")
    print(data.to_string(index=False))
    print("\nInput feature (X): study_hours")
    print("Target (y): exam_score")

    # --------------------------------------------------------
    # PART 2: Train a real Linear Regression model
    # --------------------------------------------------------
    print("\n\nPART A - REAL LINEAR REGRESSION MODEL")
    print("=" * 72)

    model = LinearRegression()
    model.fit(X, y)
    model_predictions = model.predict(X)

    print(f"Learned slope     : {model.coef_[0]:.4f}")
    print(f"Learned intercept : {model.intercept_:.4f}")
    print(
        f"Equation          : exam_score = {model.intercept_:.2f} "
        f"+ ({model.coef_[0]:.2f} * study_hours)"
    )

    show_metrics(y, model_predictions, "REAL MODEL: TRAINING-DATA METRICS")
    print(
        "\nTeaching note: this simple dataset follows an exact straight line, "
        "so Linear Regression can fit it perfectly. In real projects, use a "
        "separate test set to estimate performance on unseen data."
    )

    # --------------------------------------------------------
    # PART 3: Manual formula calculation
    # --------------------------------------------------------
    print("\n\nPART B - LEARN THE FORMULAS")
    print("=" * 72)

    actual = np.array([50, 60, 70, 80, 90], dtype=float)
    initial_predictions = np.array([40, 52, 62, 75, 82], dtype=float)

    show_metrics(actual, initial_predictions, "STARTING EXAMPLE")
    calculate_metrics_manually(actual, initial_predictions, explain=True)

    # Verify manual calculation agrees with scikit-learn.
    manual_mae, manual_r2 = calculate_metrics_manually(actual, initial_predictions)
    library_mae = mean_absolute_error(actual, initial_predictions)
    library_r2 = r2_score(actual, initial_predictions)

    print("\nCheck: manual formula vs scikit-learn")
    print(f"MAE: manual={manual_mae:.4f}, scikit-learn={library_mae:.4f}")
    print(f"R² : manual={manual_r2:.4f}, scikit-learn={library_r2:.4f}")

    # --------------------------------------------------------
    # PART 4: Improve predictions gradually
    # --------------------------------------------------------
    print("\n\nPART C - IMPROVE THE PREDICTIONS GRADUALLY")
    print("=" * 72)
    print(
        "For this controlled exercise, the program moves predictions closer "
        "to the known actual values. After every round, metrics are recalculated."
    )
    print(
        "This is a metric demonstration, not a way to train a real model: "
        "real-world test answers must not be used to edit test predictions."
    )

    current = initial_predictions.copy()
    show_metrics(actual, current, "ROUND 0 - INITIAL PREDICTIONS")

    # The target distances shrink each round. The learner may accept the
    # suggested values or type their own values for each round.
    for round_number, remaining_fraction in enumerate([0.60, 0.30, 0.10], start=1):
        # Keep a fraction of the current error, so the suggested prediction
        # gets closer to the actual value in each round.
        suggested = actual - (actual - current) * remaining_fraction

        print(f"\n\nROUND {round_number} - MAKE THE PREDICTIONS BETTER")
        print("-" * 72)
        print("Current absolute errors:")
        print(", ".join(f"{value:.2f}" for value in np.abs(actual - current)))

        new_predictions = ask_for_prediction_values(actual, suggested)
        new_mae, new_r2 = show_metrics(
            actual,
            new_predictions,
            f"ROUND {round_number} - UPDATED PREDICTIONS"
        )

        old_mae = mean_absolute_error(actual, current)
        old_r2 = r2_score(actual, current)

        print("\nCHANGE FROM THE PREVIOUS ROUND")
        print(f"MAE: {old_mae:.4f} -> {new_mae:.4f}")
        print(f"R² : {old_r2:.4f} -> {new_r2:.4f}")

        if new_mae < old_mae:
            print("Good: MAE decreased.")
        elif np.isclose(new_mae, old_mae):
            print("MAE stayed the same.")
        else:
            print("MAE increased. Try predictions closer to the actual values next round.")

        if new_r2 > old_r2:
            print("Good: R² increased.")
        elif np.isclose(new_r2, old_r2):
            print("R² stayed the same.")
        else:
            print("R² decreased. Check the squared errors.")

        current = new_predictions

    # --------------------------------------------------------
    # PART 5: Perfect prediction demonstration
    # --------------------------------------------------------
    print("\n\nPART D - THE PERFECT-PREDICTION CASE")
    print("=" * 72)
    print("Now every predicted value is exactly equal to its actual value.")

    perfect_predictions = actual.copy()
    perfect_mae, perfect_r2 = show_metrics(
        actual,
        perfect_predictions,
        "PERFECT PREDICTIONS"
    )

    print("\nWHY ARE THESE THE BEST VALUES?")
    print(f"MAE = {perfect_mae:.4f}: every absolute error is zero.")
    print(f"R²  = {perfect_r2:.4f}: SS_res is zero, so R² = 1 - (0 / SS_tot) = 1.")

    print("\nFINAL TAKEAWAY")
    print("-" * 72)
    print("MAE: lower is better. The ideal value is 0.")
    print("R² : higher is better. The ideal value is 1.")
    print(
        "The gradual rounds demonstrate how prediction errors affect metrics. "
        "The perfect round is a mathematical best-case illustration."
    )
    print("\nPractical completed.")


if __name__ == "__main__":
    main()
