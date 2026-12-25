import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# STEP 1: The data. Each row is one day: [temperature in C, raining? 1=yes 0=no]
X = np.array([
    [22, 0], [25, 0], [28, 0], [24, 0], [30, 0], [26, 0], [21, 0], [27, 0],
    [38, 0], [40, 0], [37, 0], [41, 0],
    [22, 1], [25, 1], [28, 1], [24, 1], [30, 1], [39, 1], [26, 1], [21, 1],
])
y = np.array(["play"] * 8 + ["stay home"] * 12)
feature_names = ["temperature", "raining"]

# STEP 2: Keep some days aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# STEP 3: Create the tree and let it learn
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# STEP 4: Test it on days it has never seen
predictions = model.predict(X_test)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))

# STEP 5: Print the rules it discovered
print("\nRules the tree learned:")
print(export_text(model, feature_names=feature_names))

# STEP 6: Which question mattered more?
for name, score in zip(feature_names, model.feature_importances_):
    print(f"Importance of {name}: {score:.2f}")

# STEP 7: Draw the tree
plt.figure(figsize=(9, 6))
plot_tree(model, feature_names=feature_names,
          class_names=list(model.classes_), filled=True, fontsize=10)
plt.savefig("decision_tree.png")
print("Picture saved as decision_tree.png")

# STEP 8: Live demo
while True:
    text = input("\nTemperature and rain (1=yes, 0=no), e.g. 25 0 (or q to quit): ")
    if text.strip().lower() == "q":
        break
    try:
        temperature, raining = [float(part) for part in text.split()]
    except ValueError:
        print("Please type two numbers with a space, like 25 0")
        continue
    print("Final answer:", model.predict([[temperature, raining]])[0])
