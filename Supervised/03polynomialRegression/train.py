# ============================================================
# train.py  -  THE TEACHER
# Learns a CURVE:   price = start + (a x age) + (b x age x age)
# Run this file FIRST:   python train.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path                                # finds files on the computer

import joblib                                           # saves the trained model
import pandas as pd                                     # reads tables
from sklearn.linear_model import LinearRegression       # the "learner"
from sklearn.pipeline import make_pipeline              # joins two steps into one
from sklearn.preprocessing import PolynomialFeatures    # makes the "age x age" clue

FOLDER = Path(__file__).resolve().parent                # the folder this file is in

# STEP 2: Open the CSV file
data = pd.read_csv(FOLDER / "house_data.csv")
print("Number of houses:", len(data))

# STEP 3: Separate the CLUE from the ANSWER
X = data[["age_years"]]      # the one clue: age of the house
y = data["price_lakhs"]      # the answer: price of the house

# STEP 4: First try a STRAIGHT LINE, to see how badly it does
line = LinearRegression()
line.fit(X, y)
print(f"Straight line score: {line.score(X, y):.3f}")

# STEP 5: Now learn a CURVE
# degree=2 means: use age, and also age x age
model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),   # first: make the extra clue
    LinearRegression(),                                 # then: learn the best numbers
)
model.fit(X, y)              # fit = "study these houses"
print(f"Curve score:         {model.score(X, y):.3f}   (1.0 is perfect)")

# STEP 6: Show the rule it learned
learner = model[-1]          # the last step of the pipeline is the learner
start = learner.intercept_
a, b = learner.coef_
print("The rule is:")
print(f"  price = {start:.2f} + ({a:.4f} x age) + ({b:.5f} x age x age)")

# STEP 7: Save the brain into a file
joblib.dump(model, FOLDER / "house_model.pkl")
print("Saved! Now run:  python predict.py")
