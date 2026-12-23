"""
Linear Regression practical: MAE and R²
Run from the project root:
    python train.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# STEP 1: Load the CSV file
DATA_FILE = Path(__file__).parent / "data" / "student_scores.csv"
df = pd.read_csv(DATA_FILE)

print("\n========== DATASET ==========")
print(df.to_string(index=False))
print(f"\nNumber of rows: {len(df)}")

# STEP 2: Select input feature (X) and target (y)
X = df[["study_hours"]]  # 2D DataFrame required by scikit-learn
y = df["exam_score"]     # 1D target series

# STEP 3: Split data into training and testing portions
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

print("\n========== DATA SPLIT ==========")
print(f"Training rows: {len(X_train)}")
print(f"Testing rows : {len(X_test)}")

# STEP 4: Create and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

print("\n========== LEARNED MODEL ==========")
print(f"Slope (coefficient): {model.coef_[0]:.4f}")
print(f"Intercept         : {model.intercept_:.4f}")
print(
    f"Learned equation  : exam_score = "
    f"{model.intercept_:.2f} + ({model.coef_[0]:.2f} * study_hours)"
)

# STEP 5: Predict the held-out test data
y_pred = model.predict(X_test)

# STEP 6: Evaluate model performance on the test data
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")
print(f"MAE: {mae:.3f} score points")
print(f"R² : {r2:.3f}")

print("\n========== ACTUAL vs PREDICTED ==========")
comparison = pd.DataFrame({
    "Study hours": X_test["study_hours"].to_numpy(),
    "Actual score": y_test.to_numpy(),
    "Predicted score": y_pred,
})
comparison["Absolute error"] = (
    comparison["Actual score"] - comparison["Predicted score"]
).abs()
print(comparison.sort_values("Study hours").round(2).to_string(index=False))

print("\nMAE interpretation:")
print(f"On this test split, predictions are off by about {mae:.2f} score points on average.")

print("\nR² interpretation:")
if r2 >= 0:
    print(
        f"R² = {r2:.3f}: the model accounts for about {r2 * 100:.1f}% "
        "of the test target variation relative to the mean baseline."
    )
else:
    print(
        f"R² = {r2:.3f}: on this test split, the model performs worse "
        "than predicting the test-set mean under the R² definition."
    )

# STEP 7: Graph 1 - observed data and fitted regression line
plt.figure(figsize=(9, 5))
plt.scatter(
    X["study_hours"], y,
    label="Observed data", alpha=0.8
)
line_x = pd.DataFrame({
    "study_hours": sorted(X["study_hours"].unique())
})
line_y = model.predict(line_x)
plt.plot(line_x["study_hours"], line_y, label="Regression line")
plt.xlabel("Study hours")
plt.ylabel("Exam score")
plt.title("Linear Regression: Study Hours vs Exam Score")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# STEP 8: Graph 2 - residuals on the test set
residuals = y_test.to_numpy() - y_pred
plt.figure(figsize=(9, 5))
plt.scatter(y_pred, residuals, alpha=0.85, label="Test residuals")
plt.axhline(0, linestyle="--", label="Zero error")
plt.xlabel("Predicted exam score")
plt.ylabel("Residual (actual - predicted)")
plt.title("Residual Plot: How Far Are Predictions from Actual Values?")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()

# STEP 9: Interactive user input
print("\n========== TRY YOUR OWN PREDICTION ==========")
minimum = float(df["study_hours"].min())
maximum = float(df["study_hours"].max())
print(f"Observed study-hours range: {minimum:g} to {maximum:g}")

while True:
    user_value = input(
        "\nEnter study hours to predict (or type 'q' to quit): "
    ).strip()

    if user_value.lower() in {"q", "quit", "exit"}:
        print("Thank you for completing the practical!")
        break

    try:
        hours = float(user_value)
        if hours < 0:
            print("Please enter zero or a positive number.")
            continue
    except ValueError:
        print("Please enter a valid number, for example 6.5, or type q.")
        continue

    user_df = pd.DataFrame({"study_hours": [hours]})
    predicted_score = model.predict(user_df)[0]

    print(f"Predicted exam score for {hours:g} study hours: {predicted_score:.2f}")

    if not minimum <= hours <= maximum:
        print(
            "Note: this input is outside the observed data range. "
            "The prediction is extrapolation and may be unreliable."
        )
    if predicted_score < 0 or predicted_score > 100:
        print(
            "Note: the estimate is outside the 0-100 score scale. "
            "Linear Regression does not automatically enforce score limits."
        )
