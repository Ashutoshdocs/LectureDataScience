# K-Nearest Neighbors (KNN): Student Pass/Fail Predictor

A beginner-friendly project that explains how **K-Nearest Neighbors (KNN)** works. It uses a small dataset to predict whether a student will **Pass** or **Fail** from the number of hours they studied.

> **One-line definition:** KNN predicts the output for a new data point by finding the K closest existing data points and using their outputs to make the prediction.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Prerequisites](#3-prerequisites)
4. [Setup](#4-setup)
5. [Execution](#5-execution)
6. [Execution Flow (Step by Step)](#6-execution-flow-step-by-step)
7. [Worked Example: The Math by Hand](#7-worked-example-the-math-by-hand)
8. [Code Walkthrough](#8-code-walkthrough)
9. [Key Concepts](#9-key-concepts)
10. [Experiments to Try](#10-experiments-to-try)
11. [Troubleshooting](#11-troubleshooting)
12. [Interview Questions](#12-interview-questions)
13. [Next Steps](#13-next-steps)

---

## 1. Project Overview

| Item | Details |
|---|---|
| Algorithm | K-Nearest Neighbors (KNN) |
| Learning type | Supervised (learns from labeled data) |
| Task | Binary classification (Pass / Fail) |
| Input feature | `study_hours` |
| Output label | `result` |
| Library | scikit-learn (`KNeighborsClassifier`) |
| Default K | 3 |

### The intuition

Say you join a new company and want to guess whether a colleague is a **Junior** or **Senior** developer. You find the 5 employees whose experience is closest to theirs. If 4 are Senior and 1 is Junior, you guess **Senior**.

KNN does the same thing: **look at the nearest known examples and let them vote.**

---

## 2. Project Structure

```
knn-student-predictor/
├── README.md          # This documentation
├── requirements.txt   # Python dependencies
└── knn_demo.py        # KNN implementation and prediction script
```

---

## 3. Prerequisites

| Requirement | Version | Check with |
|---|---|---|
| Python | 3.9 or newer | `python --version` |
| pip | Latest | `pip --version` |
| Terminal | Any (Command Prompt, PowerShell, bash, zsh) | — |

> On some systems (macOS/Linux) the commands are `python3` and `pip3` instead of `python` and `pip`.

---

## 4. Setup

### Step 1: Create the project folder

```bash
mkdir knn-student-predictor
cd knn-student-predictor
```

### Step 2: Create and activate a virtual environment (recommended)

A virtual environment keeps this project's libraries separate from the rest of your system.

**Windows (Command Prompt / PowerShell)**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

When it is active, your terminal prompt starts with `(venv)`.

### Step 3: Install dependencies

Install directly:

```bash
pip install pandas scikit-learn
```

Or create a `requirements.txt` file with this content:

```text
pandas
scikit-learn
```

and run:

```bash
pip install -r requirements.txt
```

### Step 4: Verify the installation

```bash
python -c "import pandas, sklearn; print('pandas', pandas.__version__); print('scikit-learn', sklearn.__version__)"
```

If version numbers print without errors, setup is complete.

---

## 5. Execution

### Step 1: Create `knn_demo.py`

```python
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

# Step 1: Create historical student data
data = {
    "study_hours": [1, 2, 3, 5, 6, 7],
    "result": ["Fail", "Fail", "Fail",
               "Pass", "Pass", "Pass"]
}

df = pd.DataFrame(data)

# Step 2: Separate input (features) and output (labels)
X = df[["study_hours"]]
y = df["result"]

# Step 3: Create the KNN model
model = KNeighborsClassifier(n_neighbors=3)

# Step 4: Train the model
model.fit(X, y)

# Step 5: Predict for a new student
new_student = pd.DataFrame({"study_hours": [4]})
prediction = model.predict(new_student)

print("Predicted Result:", prediction[0])
```

### Step 2: Run the script

```bash
python knn_demo.py
```

### Step 3: Expected output

```text
Predicted Result: Fail
```

### Optional: See which neighbors were used

Add these lines to the end of `knn_demo.py` to see inside the prediction:

```python
distances, indices = model.kneighbors(new_student)
print("Neighbor distances:", distances[0])
print("Neighbor rows     :", indices[0])
print("Neighbor details:")
print(df.iloc[indices[0]].assign(distance=distances[0]))

print("Class order      :", model.classes_)
print("Vote probability :", model.predict_proba(new_student)[0])
```

Output:

```text
Neighbor distances: [1. 1. 2.]
Neighbor rows     : [3 2 1]
Neighbor details:
   study_hours result  distance
3            5   Pass       1.0
2            3   Fail       1.0
1            2   Fail       2.0
Class order      : ['Fail' 'Pass']
Vote probability : [0.66666667 0.33333333]
```

So 2 of the 3 neighbors (66.7%) voted **Fail** and 1 (33.3%) voted **Pass**.

---

## 6. Execution Flow (Step by Step)

### High-level flow

```
┌──────────────────────────┐
│ 1. Historical data       │  Students with known results
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 2. Split X and y         │  X = study_hours, y = result
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 3. Create model (K = 3)  │  KNeighborsClassifier(n_neighbors=3)
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 4. fit(X, y)             │  Stores the training data (no equation learned)
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 5. New data point        │  New student: study_hours = 4
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 6. Calculate distances   │  Distance from 4 to every stored student
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 7. Select K nearest      │  Pick the 3 smallest distances
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 8. Majority voting       │  Fail = 2, Pass = 1
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐
│ 9. Final prediction      │  FAIL
└──────────────────────────┘
```

### Mermaid diagram (renders on GitHub)

```mermaid
flowchart TD
    A[Historical training data] --> B[Separate X features and y labels]
    B --> C["Create KNeighborsClassifier(n_neighbors=3)"]
    C --> D["model.fit(X, y): store training data"]
    D --> E[New student: study_hours = 4]
    E --> F[Calculate distance to every training point]
    F --> G[Sort by distance and pick K = 3 nearest]
    G --> H{Majority vote}
    H -->|Fail = 2, Pass = 1| I[Prediction: FAIL]
```

### What happens in each phase

| Phase | Code | What happens inside |
|---|---|---|
| Data preparation | `pd.DataFrame(data)` | Builds a table of 6 students and their results |
| Feature/label split | `X = df[["study_hours"]]`, `y = df["result"]` | `X` is a 2D table of inputs; `y` is a 1D list of answers |
| Model creation | `KNeighborsClassifier(n_neighbors=3)` | Sets K = 3; nothing is computed yet |
| Training | `model.fit(X, y)` | **Stores** the data (KNN is a *lazy learner*) |
| Prediction | `model.predict(new_student)` | Computes distances, picks the 3 nearest, votes, and returns the label |

---

## 7. Worked Example: The Math by Hand

### Training data

| Student | Study hours | Result |
|---|---|---|
| A | 1 | Fail |
| B | 2 | Fail |
| C | 3 | Fail |
| D | 5 | Pass |
| E | 6 | Pass |
| F | 7 | Pass |

**New student:** study hours = **4**, result = **?**

### Step 1: Calculate distances

With one feature, distance is just the absolute difference: `|4 − hours|`.

| Student | Study hours | Distance from 4 | Result |
|---|---|---|---|
| A | 1 | 3 | Fail |
| B | 2 | 2 | Fail |
| C | 3 | **1** | Fail |
| D | 5 | **1** | Pass |
| E | 6 | 2 | Pass |
| F | 7 | 3 | Pass |

### Step 2: Pick the K = 3 nearest

| Rank | Student | Distance | Result |
|---|---|---|---|
| 1 | C | 1 | Fail |
| 2 | D | 1 | Pass |
| 3 | B | 2 | Fail |

### Step 3: Majority vote

| Result | Votes |
|---|---|
| Fail | 2 |
| Pass | 1 |

### Step 4: Prediction → **FAIL**

> **A note on ties:** Students **B** and **E** are both exactly 2 hours away, but K = 3 only has room for one of them. scikit-learn breaks this tie by keeping the point that appears **first in the training data** (B, a Fail). If the data were ordered differently, E (a Pass) could be chosen and the vote would flip to **Pass**. Because the new student sits exactly halfway between the two groups, this is a borderline case. With real data, ties like this are rare, and you can also use `weights="distance"` (see [Experiments](#10-experiments-to-try)).

---

## 8. Code Walkthrough

| Python code | Meaning |
|---|---|
| `import pandas as pd` | Library for working with tables (DataFrames) |
| `from sklearn.neighbors import KNeighborsClassifier` | Imports the KNN classifier |
| `pd.DataFrame(data)` | Turns the dictionary into a table |
| `X = df[["study_hours"]]` | Input features. Double brackets keep it 2D, which scikit-learn requires |
| `y = df["result"]` | Target labels to predict |
| `KNeighborsClassifier(n_neighbors=3)` | Creates a KNN model that considers 3 neighbors |
| `model.fit(X, y)` | Stores the training examples for neighbor lookup |
| `pd.DataFrame({"study_hours": [4]})` | The new student, in the same column format as `X` |
| `model.predict(new_student)` | Finds the nearest neighbors and returns the majority label |
| `prediction[0]` | `predict` returns an array; `[0]` takes the first (and only) result |

### Useful `KNeighborsClassifier` parameters

| Parameter | Default | Description |
|---|---|---|
| `n_neighbors` | `5` | The value of K |
| `weights` | `"uniform"` | `"uniform"` gives every neighbor an equal vote; `"distance"` gives closer neighbors more weight |
| `metric` | `"minkowski"` | Distance formula (with `p=2` it is Euclidean distance) |
| `p` | `2` | `1` = Manhattan distance, `2` = Euclidean distance |
| `algorithm` | `"auto"` | How neighbors are searched: `"brute"`, `"kd_tree"`, `"ball_tree"` |

---

## 9. Key Concepts

### 9.1 What is K?

K is the number of nearest neighbors considered when making a prediction.

| K value | Meaning | Effect |
|---|---|---|
| K = 1 | Use the single nearest point | Very sensitive to noise and outliers |
| K = 3 | Use the 3 nearest points | Good balance for small datasets |
| K = 5 | Use the 5 nearest points | Smoother, more stable decisions |
| Very large K | Use many points | May include unrelated points, which pulls predictions toward the most common class |

**Tips for choosing K**
- Try several values and compare performance on test data (cross-validation).
- For two-class problems, use an **odd K** to avoid tied votes.
- A common starting point is K ≈ √(number of training samples).

### 9.2 Distance: Euclidean formula

When there are several features, KNN measures closeness with a distance formula. The most common is **Euclidean distance**:

```
d = √[(x₂ − x₁)² + (y₂ − y₁)²]
```

**Example:** Point A = (2, 3), Point B = (5, 7)

```
d = √[(5 − 2)² + (7 − 3)²]
  = √[9 + 16]
  = √25
  = 5
```

**The smaller the distance, the more similar the data points.**

### 9.3 Classification vs regression

KNN supports both kinds of prediction:

| | Classification | Regression |
|---|---|---|
| Predicts | A category | A number |
| Examples | Pass/Fail, Spam/Not Spam, Junior/Senior | Student marks, house price, salary |
| How | Majority vote of the neighbors | Average of the neighbors' values |
| scikit-learn class | `KNeighborsClassifier` | `KNeighborsRegressor` |

**Regression example:** the 3 nearest houses cost ₹40, ₹45 and ₹50 lakh.

```
Prediction = (40 + 45 + 50) / 3 = 45  →  ₹45 lakh
```

```python
from sklearn.neighbors import KNeighborsRegressor
import pandas as pd

X = pd.DataFrame({"area_sqft": [800, 900, 1000, 1500, 1600]})
y = [40, 45, 50, 80, 85]   # price in lakh

reg = KNeighborsRegressor(n_neighbors=3).fit(X, y)
print(reg.predict(pd.DataFrame({"area_sqft": [950]})))   # [45.]
```

### 9.4 KNN is a lazy learner

Unlike Linear Regression, KNN **does not learn an equation** during training. It:
- does almost no work during `fit()` (it just stores the data), and
- does most of its work during `predict()` (it computes distances to every stored point).

This makes training fast but prediction slower on large datasets.

### 9.5 Advantages and limitations

| Advantages | Limitations |
|---|---|
| Simple and easy to understand | Slow predictions on large datasets |
| No training phase | Needs feature scaling |
| Works for classification and regression | Sensitive to irrelevant features and noise |
| Naturally handles multiple classes | Struggles with high-dimensional data (the "curse of dimensionality") |

---

## 10. Experiments to Try

### Experiment 1: Change K

```python
for k in [1, 3, 5]:
    m = KNeighborsClassifier(n_neighbors=k).fit(X, y)
    print(f"K = {k}: {m.predict(new_student)[0]}")
```

### Experiment 2: Change the new student's hours

```python
for hours in [1, 2.5, 4, 4.5, 6]:
    student = pd.DataFrame({"study_hours": [hours]})
    print(f"{hours} hours → {model.predict(student)[0]}")
```

### Experiment 3: Distance-weighted voting

Closer neighbors get a stronger vote:

```python
weighted = KNeighborsClassifier(n_neighbors=3, weights="distance").fit(X, y)
print(weighted.predict(new_student)[0])
```

### Experiment 4: Add a second feature

```python
data = {
    "study_hours":   [1, 2, 3, 5, 6, 7],
    "attendance_pct":[40, 55, 60, 80, 85, 95],
    "result": ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
}
df = pd.DataFrame(data)
X = df[["study_hours", "attendance_pct"]]
y = df["result"]
model = KNeighborsClassifier(n_neighbors=3).fit(X, y)
print(model.predict(pd.DataFrame({"study_hours": [4], "attendance_pct": [75]}))[0])
```

> **Notice:** `attendance_pct` (range 40–95) is much larger than `study_hours` (range 1–7), so it will dominate the distance. This is why **feature scaling** matters (see [Next Steps](#13-next-steps)).

---

## 11. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'sklearn'` | scikit-learn not installed, or the venv is not active | Activate the venv, then `pip install scikit-learn` |
| `ModuleNotFoundError: No module named 'pandas'` | pandas not installed | `pip install pandas` |
| `'python' is not recognized...` | Python not on PATH | Use `python3` or `py`, or reinstall Python with "Add to PATH" checked |
| `ValueError: Expected 2D array, got 1D array` | Used `df["study_hours"]` instead of `df[["study_hours"]]` | Use double brackets for `X` |
| `UserWarning: X does not have valid feature names` | Predicting with a plain list such as `[[4]]` | Predict with a DataFrame that has the same column names as `X` |
| `ValueError: Expected n_neighbors <= n_samples` | K is larger than the number of training rows | Use a K less than or equal to the dataset size (6 here) |
| `venv\Scripts\activate` blocked on PowerShell | Script execution policy | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

---

## 12. Interview Questions

**Q1. What is KNN?**
A supervised Machine Learning algorithm that predicts the output for a new data point from its K nearest training data points.

**Q2. Is KNN supervised or unsupervised?**
Supervised, because it learns from labeled training data.

**Q3. Why is feature scaling important in KNN?**
KNN relies on distance calculations. Features with larger numeric ranges can dominate the distance and distort predictions.

**Q4. What happens if K = 1?**
The prediction depends only on the single closest point, which makes the model sensitive to noise.

**Q5. Is KNN used for classification or regression?**
Both: majority vote for classification, average for regression.

**Q6. Is KNN a lazy learning algorithm?**
Yes. It does very little computation during training and most of its work during prediction.

**Q7. How do you choose the best K?**
Try several K values and compare them with cross-validation; pick the one with the best validation score. Odd values help avoid ties in binary problems.

**Q8. What distance metrics can KNN use?**
Euclidean (most common), Manhattan, Minkowski, and others such as cosine similarity for text data.

---

## 13. Next Steps

1. **Feature scaling:** use `StandardScaler` or `MinMaxScaler` so every feature contributes fairly to the distance.
2. **Train-test split:** use `train_test_split` to evaluate the model on data it has not seen.
3. **Choosing the best K:** use `cross_val_score` or `GridSearchCV` to search over K values.
4. **Real dataset:** load a CSV with `pd.read_csv()` and apply the full workflow.

```python
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier

# df = pd.read_csv("students.csv")
# X = df.drop(columns="result"); y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipe = make_pipeline(StandardScaler(), KNeighborsClassifier())
grid = GridSearchCV(pipe, {"kneighborsclassifier__n_neighbors": [1, 3, 5, 7, 9]}, cv=5)
grid.fit(X_train, y_train)

print("Best K:", grid.best_params_)
print("Test accuracy:", grid.score(X_test, y_test))
```

> This snippet needs a larger dataset (dozens of rows or more). The 6-row example is too small for a 5-fold cross-validation.

---

## Summary

```
Historical data → New data point → Calculate distances → Pick K nearest → Majority vote → Prediction
```

**KNN = "Tell me who your neighbors are, and I'll tell you who you are."**
