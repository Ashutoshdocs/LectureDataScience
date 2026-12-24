# ============================================================
# train.py  -  THE TEACHER
# This file reads the example houses and LEARNS how price works.
# Run this file FIRST:   python train.py
# ============================================================

# ---------- STEP 1: Bring in our tools ----------
from pathlib import Path                               # finds files on the computer

import joblib                                          # saves the trained model to a file
import pandas as pd                                    # reads tables (like Excel, but in Python)
from sklearn.linear_model import LinearRegression      # the "learner"
from sklearn.metrics import mean_absolute_error, r2_score  # the "exam checkers"
from sklearn.model_selection import train_test_split   # splits data into study + exam

# The folder this file lives in, so Python always finds the other files
FOLDER = Path(__file__).resolve().parent

# ---------- STEP 2: Open the CSV file ----------
data = pd.read_csv(FOLDER / "house_data.csv")
print("STEP 2: I opened the data. Number of houses:", len(data))
print(data.head())   # head() shows only the first 5 rows

# ---------- STEP 3: Separate the CLUES from the ANSWER ----------
FEATURES = ["area_sqft", "bedrooms", "bathrooms", "age_years", "distance_km"]
X = data[FEATURES]           # X = the clues (what we know about a house)
y = data["price_lakhs"]      # y = the answer (what we want to guess)

# ---------- STEP 4: Split into STUDY houses and EXAM houses ----------
# test_size=0.2   -> keep 20% of the houses hidden for the exam
# random_state=42 -> shuffle the same way every time, so results repeat
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("\nSTEP 4: Houses to study:", len(X_train), "| Houses for the exam:", len(X_test))

# ---------- STEP 5: LEARN! (this is the whole "machine learning" part) ----------
model = LinearRegression()   # a new, empty brain
model.fit(X_train, y_train)  # fit = "study these clues and answers"
print("\nSTEP 5: Learning finished!")

# ---------- STEP 6: Give the model its exam ----------
guesses = model.predict(X_test)                    # guess the hidden houses
average_mistake = mean_absolute_error(y_test, guesses)
score = r2_score(y_test, guesses)
print("\nSTEP 6: Exam results")
print(f"  Average mistake : {average_mistake:.2f} lakhs")
print(f"  R2 score        : {score:.3f}   (1.0 is perfect)")

# ---------- STEP 7: Look inside the brain ----------
print("\nSTEP 7: What the model learned")
print(f"  Starting price : {model.intercept_:.2f} lakhs")
for name, number in zip(FEATURES, model.coef_):
    print(f"  {name:<12} : {number:+.4f} lakhs for each 1 extra")

# ---------- STEP 8: Save the brain into a file ----------
joblib.dump(model, FOLDER / "house_model.pkl")
print("\nSTEP 8: Saved the model as house_model.pkl")
print("Now run:  python predict.py")
