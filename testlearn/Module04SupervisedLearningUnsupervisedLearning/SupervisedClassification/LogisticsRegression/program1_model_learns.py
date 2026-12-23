import math
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Step 1: Historical student data
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "result": ["Fail", "Fail", "Fail", "Pass",
               "Fail", "Pass", "Pass", "Pass"]
}
df = pd.DataFrame(data)

# Step 2: Separate input (X) and output (y)
X = df[["study_hours"]]
y = df["result"]

# Step 3: Create and train the model (the model LEARNS b0 and b1)
model = LogisticRegression()
model.fit(X, y)

# Step 4: New student
x = 5.5
new_student = pd.DataFrame({"study_hours": [x]})

# Step 5: Read the learned parameters
b1 = model.coef_[0][0]      # Coefficient
b0 = model.intercept_[0]    # Intercept

# Step 6: Calculate the mathematical score z = b0 + b1 * x
z = b0 + b1 * x

# Step 7: Sigmoid by hand
manual_probability = 1 / (1 + math.exp(-z))

# Step 8: Let scikit-learn do the same thing
probability = model.predict_proba(new_student)
prediction = model.predict(new_student)

print("Coefficient (b1)       :", round(b1, 4))
print("Intercept (b0)         :", round(b0, 4))
print("Mathematical score (z) :", round(z, 4))
print("Sigmoid by hand        :", round(manual_probability, 4))
print()
print("Classes                :", model.classes_)
print("Fail probability       :", round(probability[0][0], 4))
print("Pass probability       :", round(probability[0][1], 4))
print()
print("Final prediction       :", prediction[0])
