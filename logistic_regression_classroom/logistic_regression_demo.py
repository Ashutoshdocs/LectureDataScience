"""A small, classroom-friendly Logistic Regression demo.

Install: python -m pip install numpy scikit-learn
Run:     python logistic_regression_demo.py
"""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Eight tiny examples only. These are invented teaching data, not real student data.
# Features: [study hours per day, practice-test score out of 100]
X = np.array([
    [1.0, 35],
    [1.5, 42],
    [2.0, 48],
    [2.5, 55],
    [3.0, 60],
    [3.5, 68],
    [4.0, 72],
    [4.5, 80],
], dtype=float)

# 0 = Not ready, 1 = Ready
# The example at [3.0, 60] is deliberately labelled 0 although it is near the boundary.
# This represents a little real-world messiness/noise in the labels.
y = np.array([0,  0,  0,  0,  0,  1,  1,  1])

FEATURE_NAMES = ["study hours", "practice score"]


def make_model():
    """Scale the features, then train Logistic Regression."""
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(C=1.0, max_iter=1000, random_state=42)
    )


def show_training_data(labels):
    print("\nTRAINING EXAMPLES (only 8 rows)")
    print("No.  Study hours  Practice score  Actual class")
    for i, (features, label) in enumerate(zip(X, labels), start=1):
        name = "Ready" if label == 1 else "Not ready"
        print(f"{i:<4} {features[0]:<12.1f} {features[1]:<15.0f} {name}")


def explain_learning(model):
    scaler = model.named_steps["standardscaler"]
    classifier = model.named_steps["logisticregression"]
    print("\nWHAT THE PIPELINE LEARNED")
    print(f"Scaler mean: {np.round(scaler.mean_, 2)}")
    print(f"Scaler standard deviation: {np.round(scaler.scale_, 2)}")
    print(f"Learned coefficients: {np.round(classifier.coef_[0], 3)}")
    print(f"Learned intercept: {classifier.intercept_[0]:.3f}")
    print("\nMeaning:")
    print("- StandardScaler puts both input features on comparable scales.")
    print("- Logistic Regression learns coefficients and an intercept from the examples.")
    print("- Those learned values form a score z; the sigmoid turns z into a probability.")
    print("- Training adjusts the values to reduce log loss, with regularization discouraging")
    print("  unnecessarily large coefficients. The library performs these calculations in fit().")


def predict_for_user(model):
    print("\nTRY A NEW EXAMPLE")
    try:
        hours = float(input("Study hours per day (for example 2.8): "))
        score = float(input("Practice-test score from 0 to 100 (for example 58): "))
    except ValueError:
        print("Please enter numeric values. Run the program again to retry.")
        return

    new_example = np.array([[hours, score]])
    probabilities = model.predict_proba(new_example)[0]
    predicted_class = int(model.predict(new_example)[0])
    print(f"\nP(Not ready) = {probabilities[0]:.1%}")
    print(f"P(Ready)     = {probabilities[1]:.1%}")
    print("Predicted class:", "READY" if predicted_class == 1 else "NOT READY")
    print("Note: probability is the model's estimate, not a guarantee.")


def noise_experiment(original_model):
    print("\nNOISE EXPERIMENT")
    print("Noise means an example is unusual, measured incorrectly, or has a wrong label.")
    print("We will deliberately flip the label of one training example and train again.")
    answer = input("Run the noisy-data experiment? (y/n): ").strip().lower()
    if answer != "y":
        return

    noisy_y = y.copy()
    row = 4  # fifth row in human counting: [3.0 study hours, 60 score]
    noisy_y[row] = 1 - noisy_y[row]
    print("\nChanged row 5 label from Not ready to Ready.")
    print("All feature values stay the same; only one answer/label is changed.")

    noisy_model = make_model()
    noisy_model.fit(X, noisy_y)

    probe = np.array([[2.8, 58], [3.8, 73]])
    before = original_model.predict_proba(probe)[:, 1]
    after = noisy_model.predict_proba(probe)[:, 1]
    print("\nEffect on two example predictions:")
    print("Study hours  Score  Before noise  After noise")
    for values, p_before, p_after in zip(probe, before, after):
        print(f"{values[0]:<12.1f} {values[1]:<6.0f} {p_before:<13.1%} {p_after:.1%}")

    print("\nWhat should we learn from this?")
    print("- Logistic Regression does not automatically know which label is wrong.")
    print("- It learns from the labels it is given, so a wrong label can move the boundary.")
    print("- Regularization can reduce sensitivity to extreme coefficients, but it cannot")
    print("  identify or magically remove bad data.")
    print("- With only 8 examples, one changed label can have a noticeable effect.")


def main():
    print("=" * 58)
    print("LOGISTIC REGRESSION: WILL THIS LEARNER BE READY?")
    print("=" * 58)
    print("Purpose: classify an example into one of two classes (0 or 1).")
    print("This is a tiny teaching dataset, not a real readiness assessment.")

    show_training_data(y)
    model = make_model()
    print("\nSTEP 1: model.fit(X, y) — learn from the examples")
    model.fit(X, y)
    print("Training completed.")

    explain_learning(model)
    print("\nSTEP 2: predict_proba() — estimate probabilities for each class")
    print("STEP 3: predict() — choose a class using the model's default threshold")
    predict_for_user(model)
    noise_experiment(model)

    print("\nIMPORTANT LIMITATION")
    print("Eight examples are enough to demonstrate the mechanics, not to build a reliable")
    print("real-world model. A real project needs representative data, a separate test set,")
    print("validation, suitable metrics, and checks for bias and data quality.")


if __name__ == "__main__":
    main()
