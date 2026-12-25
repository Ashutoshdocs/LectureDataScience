# ============================================================
# train.py  -  THE TEACHER
# Grows 100 trees and takes the AVERAGE of their guesses.
# Run this file FIRST:   python train.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path                                # finds files on the computer

import joblib                                           # saves the trained models
import pandas as pd                                     # reads tables
from sklearn.ensemble import RandomForestRegressor      # the forest
from sklearn.metrics import mean_absolute_error         # measures the mistakes
from sklearn.model_selection import train_test_split    # study houses + exam houses
from sklearn.tree import DecisionTreeRegressor          # one tree, to compare

FOLDER = Path(__file__).resolve().parent                # the folder this file is in

# STEP 2: Open the CSV file
data = pd.read_csv(FOLDER / "house_data.csv")
print("Number of houses:", len(data))

# STEP 3: Separate the CLUE from the ANSWER
X = data[["distance_km"]]    # the one clue: distance from the city centre
y = data["price_lakhs"]      # the answer: price of the house

# STEP 4: Hide 20% of the houses for a surprise EXAM
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("Houses to study:", len(X_train), "| Houses for the exam:", len(X_test))

# STEP 5: First grow ONE BIG TREE with no limit, to see what goes wrong
tree = DecisionTreeRegressor(random_state=42)
tree.fit(X_train, y_train)

# STEP 6: Now grow a FOREST
# n_estimators=100 -> grow 100 trees
forest = RandomForestRegressor(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)

# STEP 7: Give both of them the exam
for name, model in [("One big tree", tree), ("Random forest", forest)]:
    guesses = model.predict(X_test)
    print(name)
    print(f"  Study score     : {model.score(X_train, y_train):.3f}")
    print(f"  Exam score      : {model.score(X_test, y_test):.3f}   (1.0 is perfect)")
    print(f"  Average mistake : {mean_absolute_error(y_test, guesses):.2f} lakhs")

# STEP 8: Save both brains into one file
joblib.dump({"tree": tree, "forest": forest}, FOLDER / "house_model.pkl")
print("Saved! Now run:  python predict.py")
