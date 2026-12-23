import pandas as pd
from sklearn.naive_bayes import GaussianNB

# Student data: numbers (study hours) + 0/1 (assignments)
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Pass"],
}
df = pd.DataFrame(data)

X = df[["study_hours", "assignments"]]
y = df["result"]

model = GaussianNB()
model.fit(X, y)

new_student = pd.DataFrame({"study_hours": [5], "assignments": [1]})

print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(new_student)[0].round(3))
print("Prediction    :", model.predict(new_student)[0])
