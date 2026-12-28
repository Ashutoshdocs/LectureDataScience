"""
LESSON 3A - LOGISTIC REGRESSION WITH SCIKIT-LEARN (short version)

The whole of Lesson 2 in a few lines. No graphs, no questions.

Run it:  python logistic_regression_basic.py
"""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Step 1: the same three made-up students as Lesson 2: [CGPA, IQ]
X = np.array([
    [8.0, 120.0],
    [7.0, 110.0],
    [5.0,  90.0],
])
y = np.array([1, 1, 0])  # 1 = placed, 0 = not placed

# Step 2: create the model. The pipeline scales the data, then classifies it.
model = make_pipeline(StandardScaler(), LogisticRegression())

# Step 3: train it. This one line replaces our whole training loop.
model.fit(X, y)

# Step 4: look at what it learned
classifier = model.named_steps["logisticregression"]
print("Bias (intercept):       ", np.round(classifier.intercept_, 3))
print("Weights (coefficients): ", np.round(classifier.coef_, 3))

# Step 5: predict a new student
new_student = np.array([[6.5, 105.0]])
print("\nNew student: CGPA = 6.5, IQ = 105")
print("Predicted class:", model.predict(new_student)[0])

# predict_proba gives one probability per class, in the order of model.classes_
probabilities = model.predict_proba(new_student)[0]
for label, p in zip(model.classes_, probabilities):
    print(f"Probability of class {label}: {p:.1%}")
