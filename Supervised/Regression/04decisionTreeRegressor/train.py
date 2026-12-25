# ============================================================
# train.py  -  THE TEACHER
# Learns by asking YES / NO questions, like a guessing game.
# Run this file FIRST:   python train.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path                                # finds files on the computer

import joblib                                           # saves the trained models
import pandas as pd                                     # reads tables
from sklearn.linear_model import LinearRegression       # the straight line, to compare
from sklearn.metrics import mean_absolute_error         # measures the mistakes
from sklearn.model_selection import train_test_split    # study houses + exam houses
from sklearn.tree import DecisionTreeRegressor, export_text  # the tree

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

# STEP 5: First try a STRAIGHT LINE, to see how badly it does
line = LinearRegression()
line.fit(X_train, y_train)

# STEP 6: Now grow a DECISION TREE
# max_leaf_nodes=6 -> the tree may have at most 6 leaves (6 different answers)
tree = DecisionTreeRegressor(max_leaf_nodes=6, random_state=42)
tree.fit(X_train, y_train)

# STEP 7: Give both of them the exam
for name, model in [("Straight line", line), ("Decision tree", tree)]:
    guesses = model.predict(X_test)
    print(name)
    print(f"  Study score     : {model.score(X_train, y_train):.3f}")
    print(f"  Exam score      : {model.score(X_test, y_test):.3f}   (1.0 is perfect)")
    print(f"  Average mistake : {mean_absolute_error(y_test, guesses):.2f} lakhs")

# STEP 8: Show the questions the tree learned to ask
print("The questions in the tree:")
print(export_text(tree, feature_names=["distance_km"]))

# STEP 9: Save both brains into one file
joblib.dump({"line": line, "tree": tree}, FOLDER / "house_model.pkl")
print("Saved! Now run:  python predict.py")
