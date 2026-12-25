import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# STEP 1: The data (20 students)
hours = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0,
                  5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0])
passed = np.array([0, 0, 0, 0, 0, 0, 0, 1, 0, 0,
                   1, 0, 1, 1, 1, 1, 1, 1, 1, 1])

# STEP 2: Put the hours into table shape
X = hours.reshape(-1, 1)
y = passed

# STEP 3: Keep some students aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# STEP 4: Create the model and let it learn
model = LogisticRegression()
model.fit(X_train, y_train)

# STEP 5: Test it on students it has never seen
predictions = model.predict(X_test)
print("Hours studied :", X_test.ravel())
print("Real answers  :", y_test)
print("Model guesses :", predictions)
print("Accuracy      :", accuracy_score(y_test, predictions))
print("Confusion matrix:")
print(confusion_matrix(y_test, predictions))

# STEP 6: Look at what it learned
w = model.coef_[0][0]
b = model.intercept_[0]
print(f"Weight = {w:.2f}, Bias = {b:.2f}")
print(f"50-50 point = {-b / w:.2f} hours")

# STEP 7: Draw the S-curve
line = np.linspace(0, 11, 200).reshape(-1, 1)
plt.scatter(hours, passed, label="Students")
plt.plot(line, model.predict_proba(line)[:, 1], color="red", label="Chance of passing")
plt.axhline(0.5, color="gray", linestyle="--", label="50% line")
plt.xlabel("Hours studied")
plt.ylabel("Chance of passing")
plt.legend()
plt.savefig("logistic_curve.png")
print("Picture saved as logistic_curve.png")

# STEP 8: Live demo
while True:
    text = input("\nHours studied (or q to quit): ")
    if text.strip().lower() == "q":
        break
    try:
        value = float(text)
    except ValueError:
        print("Please type a number, like 5 or 6.5")
        continue
    chance = model.predict_proba([[value]])[0][1]
    result = "PASS" if chance >= 0.5 else "FAIL"
    print(f"Chance of passing: {chance:.0%} -> {result}")
