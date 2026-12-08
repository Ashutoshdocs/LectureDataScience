import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text

# Step 1: Create historical student data
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail",
               "Pass", "Pass", "Pass", "Pass",
               "Fail", "Pass"]
}
df = pd.DataFrame(data)
print("Historical Data:")
print(df)

# Step 2: Separate features and target
X = df[["study_hours", "assignments"]]
y = df["result"]

# Step 3: Create the Decision Tree model
model = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42)

# Step 4: Train the model (learns the decision rules)
model.fit(X, y)

# Step 5: Predict for a new student
new_student = pd.DataFrame({"study_hours": [6], "assignments": [1]})
prediction = model.predict(new_student)
probability = model.predict_proba(new_student)

print("\nClasses:", model.classes_)
print("Probabilities:", probability)
print("Predicted Result:", prediction[0])

# Step 6: Print the learned rules as text
print("\nLearned decision rules:")
print(export_text(model, feature_names=["study_hours", "assignments"]))

# Step 7: Visualize the decision tree
plt.figure(figsize=(14, 8))
plot_tree(model, feature_names=["study_hours", "assignments"],
          class_names=model.classes_, filled=True, rounded=True)
plt.savefig("decision_tree.png", dpi=120, bbox_inches="tight")
plt.show()
