# ============================================================
# train.py  -  THE TEACHER
# Learns ONE simple rule:   price = start + (number x area)
# Run this file FIRST:   python train.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path                            # finds files on the computer

import joblib                                       # saves the trained model
import pandas as pd                                 # reads tables
from sklearn.linear_model import LinearRegression   # the "learner"

FOLDER = Path(__file__).resolve().parent            # the folder this file is in

# STEP 2: Open the CSV file
data = pd.read_csv(FOLDER / "house_data.csv")
print("Number of houses:", len(data))

# STEP 3: Separate the CLUE from the ANSWER
X = data[["area_sqft"]]      # the one clue: size of the house
y = data["price_lakhs"]      # the answer: price of the house

# STEP 4: Learn!
model = LinearRegression()   # a new, empty brain
model.fit(X, y)              # fit = "study these houses"

# STEP 5: Show the rule it learned
start = model.intercept_     # where the line begins
slope = model.coef_[0]       # how much 1 extra square foot adds
print("Learning finished! The rule is:")
print(f"  price = {start:.2f} + {slope:.4f} x area")
print(f"  Score: {model.score(X, y):.3f}   (1.0 is perfect)")

# STEP 6: Save the brain into a file
joblib.dump(model, FOLDER / "house_model.pkl")
print("Saved! Now run:  python predict.py")
