# Decision Tree Classifier: Student Pass/Fail Predictor

A beginner-friendly project that explains how a **Decision Tree Classifier** works. It uses a small dataset to predict whether a student will **Pass** or **Fail** from **study hours** and **assignment completion**.

> **One-line definition:** A Decision Tree predicts a category by asking a series of yes/no questions about the features, choosing at each step the question that best separates the classes, until it reaches a final answer (a leaf).

Already know **KNN** and **Logistic Regression**? This README follows the same structure, so you can compare all three. See [Section 14](#14-comparing-knn-logistic-regression-and-decision-tree).

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Prerequisites](#3-prerequisites)
4. [Setup](#4-setup)
5. [Execution](#5-execution)
   - [5.1 Program 1: The model learns the rules](#51-program-1-the-model-learns-the-rules)
   - [5.2 Program 2: Calculate every split by hand](#52-program-2-calculate-every-split-by-hand)
6. [Execution Flow (Step by Step)](#6-execution-flow-step-by-step)
7. [Tree Structure and Terms](#7-tree-structure-and-terms)
8. [How the Tree Chooses a Question: Gini and Entropy](#8-how-the-tree-chooses-a-question-gini-and-entropy)
9. [Reading the Learned Tree](#9-reading-the-learned-tree)
10. [How a Decision Tree Calculates Probability](#10-how-a-decision-tree-calculates-probability)
11. [max_depth and Overfitting](#11-max_depth-and-overfitting)
12. [Feature Importance](#12-feature-importance)
13. [Experiments to Try](#13-experiments-to-try)
14. [Comparing KNN, Logistic Regression and Decision Tree](#14-comparing-knn-logistic-regression-and-decision-tree)
15. [Troubleshooting](#15-troubleshooting)
16. [Interview Questions](#16-interview-questions)
17. [Next Steps](#17-next-steps)

---

## 1. Project Overview

| Item | Details |
|---|---|
| Algorithm | Decision Tree Classifier |
| Learning type | Supervised (learns from labeled data) |
| Task | Binary classification (Pass / Fail) |
| Input features | `study_hours`, `assignments` (0 = No, 1 = Yes) |
| Output label | `result` |
| Split criterion | Gini impurity (default) or Entropy |
| Library | scikit-learn (`DecisionTreeClassifier`) |

### The intuition

Think about how a teacher decides whether a student is likely to pass:

1. Did the student study more than 4 hours?
2. Did the student complete the assignments?
3. Did the student attend classes regularly?

Based on the answers, the teacher reaches a conclusion. **A Decision Tree works exactly like this.** Instead of measuring distances (KNN) or fitting an S-curve (Logistic Regression), it **asks questions**.

### Where Decision Trees are used

| Problem | Prediction |
|---|---|
| Student performance | Pass / Fail |
| Email detection | Spam / Not Spam |
| Loan application | Approved / Rejected |
| Customer behaviour | Buy / Not Buy |
| Employee retention | Stay / Leave |

It is called a *tree* because, when drawn, it looks like an **upside-down tree**: the root at the top, branches in the middle, and leaves at the bottom.

---

## 2. Project Structure

```
decision-tree-student-predictor/
├── README.md            # This documentation
├── requirements.txt     # Python dependencies
├── decision_tree.py     # Program 1: train the tree, predict, and draw it
├── gini_by_hand.py      # Program 2: calculate Gini for every split by hand
└── decision_tree.png    # Tree diagram saved by Program 1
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
mkdir decision-tree-student-predictor
cd decision-tree-student-predictor
```

### Step 2: Create and activate a virtual environment (recommended)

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

This project also needs **matplotlib** to draw the tree.

```bash
pip install pandas scikit-learn matplotlib
```

Or create `requirements.txt`:

```text
pandas
scikit-learn
matplotlib
```

and run:

```bash
pip install -r requirements.txt
```

### Step 4: Verify the installation

```bash
python -c "import pandas, sklearn, matplotlib; print('pandas', pandas.__version__); print('scikit-learn', sklearn.__version__); print('matplotlib', matplotlib.__version__)"
```

---

## 5. Execution

### The dataset

We have historical information about 10 students:

| Student | Study hours | Assignments completed | Result |
|---|---|---|---|
| S1 | 1 | No | Fail |
| S2 | 2 | No | Fail |
| S3 | 3 | Yes | Fail |
| S4 | 4 | No | Fail |
| S5 | 5 | Yes | Pass |
| S6 | 6 | Yes | Pass |
| S7 | 7 | No | Pass |
| S8 | 8 | Yes | Pass |
| S9 | 5 | No | Fail |
| S10 | 9 | Yes | Pass |

**Totals: 5 Pass and 5 Fail.**

**New student:** study hours = **6**, assignments completed = **Yes**, result = **?**

> **Encoding:** scikit-learn needs numbers, so `assignments` is stored as **0 = No** and **1 = Yes**.

This section has **two programs**:

| Program | File | What it shows |
|---|---|---|
| **Program 1:** Model learns the rules | `decision_tree.py` | `model.fit()` discovers the questions automatically, predicts, and draws the tree |
| **Program 2:** Calculate by hand | `gini_by_hand.py` | The Gini calculation for **every possible first question**, so you can see *why* the tree picks the one it does |

> **Teaching tip:** run Program 2 first so students see how a split is scored. Then run Program 1 and show that the tree picked exactly the split Program 2 ranked best.

---

### 5.1 Program 1: The model learns the rules

#### Create `decision_tree.py`

```python
import pandas as pd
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
```

#### Run it

```bash
python decision_tree.py
```

#### Expected output

```text
Historical Data:
   study_hours  assignments result
0            1            0   Fail
1            2            0   Fail
2            3            1   Fail
3            4            0   Fail
4            5            1   Pass
5            6            1   Pass
6            7            0   Pass
7            8            1   Pass
8            5            0   Fail
9            9            1   Pass

Classes: ['Fail' 'Pass']
Probabilities: [[0. 1.]]
Predicted Result: Pass

Learned decision rules:
|--- study_hours <= 4.50
|   |--- class: Fail
|--- study_hours >  4.50
|   |--- assignments <= 0.50
|   |   |--- study_hours <= 6.00
|   |   |   |--- class: Fail
|   |   |--- study_hours >  6.00
|   |   |   |--- class: Pass
|   |--- assignments >  0.50
|   |   |--- class: Pass
```

A window also opens with the tree diagram, and the same picture is saved as `decision_tree.png` (shown in [Section 9](#9-reading-the-learned-tree)).

#### What the output tells you

1. **The tree discovered the rules itself.** You never wrote `study_hours <= 4.5`; the algorithm found it from the data.
2. **The new student (6 hours, assignments = Yes) is predicted Pass**, with probability `[0, 1]`: 0% Fail, 100% Pass.
3. **The rules are human-readable.** You can explain each prediction to anyone, which is a big strength of Decision Trees.

---

### 5.2 Program 2: Calculate every split by hand

This program uses **no scikit-learn**. It tries every possible first question and scores each with **weighted Gini impurity**, exactly as the algorithm does internally.

#### Create `gini_by_hand.py`

```python
import math

# Same 10 students: (study_hours, assignments, result)
students = [
    (1, 0, "Fail"), (2, 0, "Fail"), (3, 1, "Fail"), (4, 0, "Fail"),
    (5, 1, "Pass"), (6, 1, "Pass"), (7, 0, "Pass"), (8, 1, "Pass"),
    (5, 0, "Fail"), (9, 1, "Pass"),
]


def gini(group):
    """Gini = 1 - sum(p_i^2)"""
    if not group:
        return 0.0
    n = len(group)
    p_pass = sum(1 for s in group if s[2] == "Pass") / n
    p_fail = 1 - p_pass
    return 1 - (p_pass ** 2 + p_fail ** 2)


def entropy(group):
    """Entropy = -sum(p_i * log2(p_i))"""
    n = len(group)
    result = 0.0
    for label in ("Pass", "Fail"):
        p = sum(1 for s in group if s[2] == label) / n
        if p > 0:
            result -= p * math.log2(p)
    return result


def counts(group):
    p = sum(1 for s in group if s[2] == "Pass")
    return f"{p} Pass, {len(group) - p} Fail"


# Step 1: Impurity of the whole group (root node)
root_gini = gini(students)
print(f"Root: {counts(students)}")
print(f"Root Gini    = {root_gini:.4f}")
print(f"Root Entropy = {entropy(students):.4f}\n")

# Step 2: Candidate splits (threshold = midpoint between neighbouring values)
hours = sorted(set(s[0] for s in students))
candidates = [("study_hours", (a + b) / 2) for a, b in zip(hours, hours[1:])]
candidates.append(("assignments", 0.5))

# Step 3: Score every split by weighted Gini
print(f"{'Split':<22}{'Left (<=)':<18}{'Right (>)':<18}{'Weighted Gini':>14}{'Gain':>8}")
best = None
for feature, threshold in candidates:
    col = 0 if feature == "study_hours" else 1
    left = [s for s in students if s[col] <= threshold]
    right = [s for s in students if s[col] > threshold]
    n = len(students)
    weighted = len(left) / n * gini(left) + len(right) / n * gini(right)
    gain = root_gini - weighted
    print(f"{feature + ' <= ' + str(threshold):<22}{counts(left):<18}{counts(right):<18}"
          f"{weighted:>14.4f}{gain:>8.4f}")
    if best is None or gain > best[2]:
        best = (feature, threshold, gain)

print(f"\nBest split: {best[0]} <= {best[1]} (Gini reduction = {best[2]:.4f})")
```

#### Run it

```bash
python gini_by_hand.py
```

#### Expected output

```text
Root: 5 Pass, 5 Fail
Root Gini    = 0.5000
Root Entropy = 1.0000

Split                 Left (<=)         Right (>)          Weighted Gini    Gain
study_hours <= 1.5    0 Pass, 1 Fail    5 Pass, 4 Fail            0.4444  0.0556
study_hours <= 2.5    0 Pass, 2 Fail    5 Pass, 3 Fail            0.3750  0.1250
study_hours <= 3.5    0 Pass, 3 Fail    5 Pass, 2 Fail            0.2857  0.2143
study_hours <= 4.5    0 Pass, 4 Fail    5 Pass, 1 Fail            0.1667  0.3333
study_hours <= 5.5    1 Pass, 5 Fail    4 Pass, 0 Fail            0.1667  0.3333
study_hours <= 6.5    2 Pass, 5 Fail    3 Pass, 0 Fail            0.2857  0.2143
study_hours <= 7.5    3 Pass, 5 Fail    2 Pass, 0 Fail            0.3750  0.1250
study_hours <= 8.5    4 Pass, 5 Fail    1 Pass, 0 Fail            0.4444  0.0556
assignments <= 0.5    1 Pass, 4 Fail    4 Pass, 1 Fail            0.3200  0.1800

Best split: study_hours <= 4.5 (Gini reduction = 0.3333)
```

#### What the output tells you

- The algorithm tries **9 candidate questions**: 8 thresholds for study hours (midpoints between neighbouring values) and 1 for assignments.
- **`study_hours <= 4.5` gives the biggest Gini reduction (0.3333)**, so it becomes the root question, exactly as Program 1 learned.
- `assignments` alone is a weaker first question (reduction 0.18), so the tree saves it for the next level.

> **A note on ties:** `study_hours <= 4.5` and `study_hours <= 5.5` both reduce Gini by 0.3333. When splits tie, scikit-learn keeps the first one it finds, which here is 4.5. Both are equally good according to Gini.

---

## 6. Execution Flow (Step by Step)

### High-level flow

```
┌─────────────────────────────────┐
│ 1. Historical data              │  10 students with known results
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 2. Split X and y                │  X = study_hours, assignments
│                                 │  y = result
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 3. Create model                 │  DecisionTreeClassifier(max_depth=3)
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 4. fit(X, y): grow the tree     │  For each node:
│                                 │   a. try every feature + threshold
│                                 │   b. compute weighted Gini
│                                 │   c. keep the best split
│                                 │   d. repeat on each child until
│                                 │      pure or max_depth reached
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 5. New data point               │  study_hours = 6, assignments = 1
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 6. Follow the branches          │  6 <= 4.5? No → assignments <= 0.5? No
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 7. Reach a leaf                 │  Leaf contains [0 Fail, 4 Pass]
└────────────────┬────────────────┘
                 ▼
┌─────────────────────────────────┐
│ 8. Final prediction             │  PASS (probability 4/4 = 1.0)
└─────────────────────────────────┘
```

### Mermaid diagram (renders on GitHub)

```mermaid
flowchart TD
    A[Historical training data] --> B[Separate X features and y labels]
    B --> C["Create DecisionTreeClassifier(max_depth=3)"]
    C --> D["model.fit(X, y)"]
    D --> E[Try every feature and threshold]
    E --> F[Score each split with weighted Gini]
    F --> G[Keep the split with the largest impurity reduction]
    G --> H{Node pure or max_depth reached?}
    H -->|No| E
    H -->|Yes| I[Make it a leaf]
    I --> J[New student: 6 hours, assignments = Yes]
    J --> K[Follow the questions from root to leaf]
    K --> L[Leaf: 0 Fail, 4 Pass]
    L --> M[Prediction: PASS]
```

### What happens in each phase

| Phase | Code | What happens inside |
|---|---|---|
| Data preparation | `pd.DataFrame(data)` | Builds a table of 10 students |
| Feature/label split | `X = df[["study_hours", "assignments"]]`, `y = df["result"]` | `X` has 2 input columns; `y` is the answer |
| Model creation | `DecisionTreeClassifier(...)` | Sets the rules for growing (criterion, depth); nothing is learned yet |
| Training | `model.fit(X, y)` | Grows the tree by repeatedly choosing the best split |
| Prediction | `model.predict(new_student)` | Walks from the root to a leaf and returns that leaf's majority class |
| Probability | `model.predict_proba(new_student)` | Returns the class proportions in that leaf |
| Explanation | `export_text`, `plot_tree` | Show the learned rules as text or a picture |

### What `model.fit()` actually does

1. Takes the historical student data.
2. Examines `study_hours`.
3. Examines `assignments`.
4. Tries different splitting conditions.
5. Calculates impurity for each split.
6. Selects the best split.
7. Repeats steps 2–6 on each new branch until the branches are pure or `max_depth` is reached.

> Unlike Logistic Regression, a Decision Tree does **not** learn a coefficient (b1) and intercept (b0). It learns a **collection of decision rules**.

---

## 7. Tree Structure and Terms

A simple tree a teacher might draw:

```
                 ┌───────────────────────────┐
                 │ Study hours greater than 4?│   ← Root node
                 └─────────────┬─────────────┘
                     NO        │        YES
              ┌────────────────┴────────────────┐
              ▼                                 ▼
         ┌─────────┐               ┌──────────────────────────┐
         │  FAIL   │ ← Leaf node   │ Assignments completed?    │ ← Decision node
         └─────────┘               └────────────┬─────────────┘
                                       NO       │       YES
                                  ┌─────────────┴─────────────┐
                                  ▼                           ▼
                             ┌─────────┐                 ┌─────────┐
                             │  FAIL   │ ← Leaf          │  PASS   │ ← Leaf
                             └─────────┘                 └─────────┘
```

| Term | Meaning |
|---|---|
| **Root node** | The first question, at the top. It sees all the training data |
| **Decision (internal) node** | Any question below the root |
| **Branch** | The path taken for one answer (Yes / No, True / False) |
| **Leaf (terminal) node** | A final answer; no more questions |
| **Depth** | Number of questions from the root to the deepest leaf |
| **Split** | Dividing a group of rows into two groups using a condition |
| **Pure node** | A node where every row has the same class (Gini = 0) |

---

## 8. How the Tree Chooses a Question: Gini and Entropy

**This is the most important concept.** The algorithm does not pick questions at random. At every node it asks:

> "Which question separates Pass and Fail students the **most cleanly**?"

To measure "cleanly", it uses an **impurity** score: **Gini** or **Entropy**.

### 8.1 Gini impurity

```
Gini = 1 − Σ pᵢ²
```

where `pᵢ` is the proportion of class `i` in the group.

**Example 1: a mixed group (5 Pass, 5 Fail)**, our whole dataset

```
Gini = 1 − (0.5² + 0.5²)
     = 1 − (0.25 + 0.25)
     = 0.5          ← maximum impurity for two classes
```

**Example 2: a pure group (10 Pass, 0 Fail)**

```
Gini = 1 − (1² + 0²) = 0     ← completely pure
```

| Gini | Meaning |
|---|---|
| 0 | Every row is the same class (pure) |
| 0.5 | Perfect 50/50 mix (worst case for two classes) |
| Lower is better | The algorithm prefers splits that **reduce** Gini |

### 8.2 Entropy

```
Entropy = − Σ pᵢ · log₂(pᵢ)
```

| Group | Calculation | Entropy |
|---|---|---|
| 5 Pass, 5 Fail | −(0.5·log₂0.5 + 0.5·log₂0.5) | **1.0** (maximum for two classes) |
| 10 Pass, 0 Fail | −(1·log₂1) | **0** (pure) |

The reduction in entropy after a split is called **Information Gain**.

### 8.3 Gini vs Entropy

| | Gini | Entropy |
|---|---|---|
| Range (two classes) | 0 to 0.5 | 0 to 1 |
| Speed | Slightly faster (no logarithm) | Slightly slower |
| scikit-learn setting | `criterion="gini"` (default) | `criterion="entropy"` |
| Results | Usually almost identical trees | Usually almost identical trees |

On our dataset, both criteria produce **exactly the same tree**.

### 8.4 Worked example: choosing the root question

**Start:** 10 students, 5 Pass and 5 Fail → **Gini = 0.5**

#### Candidate A: `study_hours <= 4.5`

| Group | Students | Count | Gini |
|---|---|---|---|
| Left (≤ 4.5) | S1, S2, S3, S4 | 0 Pass, 4 Fail | 1 − (0² + 1²) = **0** |
| Right (> 4.5) | S5, S6, S7, S8, S9, S10 | 5 Pass, 1 Fail | 1 − ((5/6)² + (1/6)²) = **0.2778** |

```
Weighted Gini = (4/10) × 0 + (6/10) × 0.2778
              = 0 + 0.1667
              = 0.1667

Gini reduction = 0.5 − 0.1667 = 0.3333
```

#### Candidate B: `assignments <= 0.5` (No vs Yes)

| Group | Students | Count | Gini |
|---|---|---|---|
| Left (No) | S1, S2, S4, S7, S9 | 1 Pass, 4 Fail | 1 − (0.2² + 0.8²) = **0.32** |
| Right (Yes) | S3, S5, S6, S8, S10 | 4 Pass, 1 Fail | 1 − (0.8² + 0.2²) = **0.32** |

```
Weighted Gini = (5/10) × 0.32 + (5/10) × 0.32 = 0.32

Gini reduction = 0.5 − 0.32 = 0.18
```

#### Decision

| Split | Weighted Gini | Reduction | Winner? |
|---|---|---|---|
| `study_hours <= 4.5` | 0.1667 | **0.3333** | ✅ |
| `assignments <= 0.5` | 0.3200 | 0.1800 | |

**`study_hours <= 4.5` wins**, so it becomes the root. Program 2 checks all 9 candidates and confirms this.

#### The same split measured with Entropy

```
Left  (0 Pass, 4 Fail): Entropy = 0
Right (5 Pass, 1 Fail): Entropy = −(5/6·log₂(5/6) + 1/6·log₂(1/6)) = 0.650

Weighted Entropy = (4/10) × 0 + (6/10) × 0.650 = 0.390
Information Gain = 1.0 − 0.390 = 0.610
```

### 8.5 The next level

The left branch (4 Fail) is already **pure**, so it becomes a leaf. The right branch (5 Pass, 1 Fail) is still mixed, so the algorithm repeats the search **only on those 6 students**:

| Split (on the 6 students) | Left | Right | Weighted Gini |
|---|---|---|---|
| `assignments <= 0.5` | S7 Pass, S9 Fail | S5, S6, S8, S10 (4 Pass) | (2/6)·0.5 + (4/6)·0 = **0.1667** |

The "Yes" side is now pure. The "No" side (S7 and S9) still has one of each, so the tree asks one more question, `study_hours <= 6.0`, which separates S9 (5 hours, Fail) from S7 (7 hours, Pass). Now every leaf is pure.

---

## 9. Reading the Learned Tree

Program 1 draws this tree and saves it as `decision_tree.png`:

![Decision tree learned from the student data](decision_tree.png)

### What each box shows

Root node from our tree:

```
study_hours <= 4.5
gini = 0.5
samples = 10
value = [5, 5]
class = Fail
```

| Line | Meaning |
|---|---|
| `study_hours <= 4.5` | The question asked at this node. **True** goes left, **False** goes right |
| `gini = 0.5` | Impurity of the rows at this node |
| `samples = 10` | Number of training rows that reach this node |
| `value = [5, 5]` | Count of each class, in the order of `model.classes_` → `[Fail, Pass]` |
| `class = Fail` | Majority class at this node (on a 5–5 tie, the first class in `classes_` is shown) |

**Colours:** orange = Fail, blue = Pass. The darker the colour, the purer the node. White means an even mix.

### Following the path for our new student

New student: **study_hours = 6, assignments = 1 (Yes)**

```
Root:   study_hours <= 4.5 ?     6 <= 4.5 → False  → go RIGHT
Node:   assignments <= 0.5 ?     1 <= 0.5 → False  → go RIGHT
Leaf:   value = [0, 4]           0 Fail, 4 Pass    → PASS
```

### Paths for other students

| Study hours | Assignments | Path | Leaf `value` | Prediction |
|---|---|---|---|---|
| 3 | Yes | `hours <= 4.5` True | [4, 0] | Fail |
| 5 | Yes | `hours <= 4.5` False → `assignments <= 0.5` False | [0, 4] | Pass |
| 5 | No | `hours <= 4.5` False → `assignments <= 0.5` True → `hours <= 6` True | [1, 0] | Fail |
| 7 | No | `hours <= 4.5` False → `assignments <= 0.5` True → `hours <= 6` False | [0, 1] | Pass |
| **6** | **Yes** | `hours <= 4.5` False → `assignments <= 0.5` False | **[0, 4]** | **Pass** |

> **Key insight:** you never wrote `study_hours <= 4.5`. **The algorithm discovered that rule from the historical data.** That is what "learning" means for a Decision Tree.

### Why thresholds look like 4.5 and 0.5

The tree places thresholds **halfway between neighbouring values** in the data. Between 4 and 5 hours it uses 4.5; between assignments 0 and 1 it uses 0.5. So `assignments <= 0.5` simply means "assignments = No".

---

## 10. How a Decision Tree Calculates Probability

Decision Trees also support `predict_proba()`, but the calculation is different from Logistic Regression:

| Algorithm | How it computes probability |
|---|---|
| Logistic Regression | Sigmoid of a mathematical score: `1 / (1 + e^(−z))` |
| KNN | Fraction of the K nearest neighbours in each class |
| **Decision Tree** | **Fraction of training rows in each class inside the leaf the new point lands in** |

```
P(class) = (training rows of that class in the leaf) / (total training rows in the leaf)
```

**General example:** a leaf holds 8 Pass and 2 Fail students:

```
P(Pass) = 8 / 10 = 0.80
P(Fail) = 2 / 10 = 0.20
```

**Our new student** lands in a leaf with `value = [0, 4]`:

```
P(Fail) = 0 / 4 = 0.0
P(Pass) = 4 / 4 = 1.0      → output: [[0. 1.]]
```

### Why the probability is 100% here

With `max_depth=3`, the tree splits until every leaf is pure, so every probability is 0 or 1. That is a sign of a tree that may be **too confident**. Limit the depth and the probabilities soften:

| `max_depth` | Leaf reached by (6 h, Yes) | P(Pass) | Leaf reached by (5 h, No) | P(Pass) |
|---|---|---|---|---|
| 1 | [1 Fail, 5 Pass] | 0.833 | [1 Fail, 5 Pass] | 0.833 |
| 2 | [0 Fail, 4 Pass] | 1.000 | [1 Fail, 1 Pass] | **0.500** |
| 3 | [0 Fail, 4 Pass] | 1.000 | [1 Fail, 0 Pass] | 0.000 |

---

## 11. max_depth and Overfitting

`max_depth` controls how many questions deep the tree can grow.

| `max_depth` | Meaning | On our data |
|---|---|---|
| 1 | Only one question (a "decision stump") | 2 leaves, 90% training accuracy |
| 2 | At most two questions on any path | 3 leaves, 90% training accuracy |
| 3 | At most three questions | 4 leaves, 100% training accuracy |
| `None` | No limit: grows until every leaf is pure | Same as 3 here |

### Why this matters

Imagine 100 students. If the tree keeps splitting until it **memorises** every training row, it scores perfectly on the historical data but performs poorly on new students. This is called **overfitting**.

| Shallow tree | Very deep tree |
|---|---|
| Simpler model | Complex model |
| Fewer decision rules | Many decision rules |
| May miss important patterns (**underfitting**) | Can memorise training data (**overfitting**) |
| More stable | Changes a lot with small changes in data |

Look at our own tree: the third question (`study_hours <= 6.0`) exists only to separate **one** student (S9) from **one** other (S7). With so little evidence, that rule might not hold for new students.

### Other settings that control tree growth

| Parameter | Default | What it does |
|---|---|---|
| `max_depth` | `None` | Maximum number of levels |
| `min_samples_split` | `2` | A node needs at least this many rows to be split |
| `min_samples_leaf` | `1` | Every leaf must keep at least this many rows |
| `max_leaf_nodes` | `None` | Maximum number of leaves |
| `ccp_alpha` | `0.0` | Cost-complexity pruning; larger values prune more |
| `criterion` | `"gini"` | `"gini"`, `"entropy"` or `"log_loss"` |
| `class_weight` | `None` | `"balanced"` for imbalanced classes |
| `random_state` | `None` | Fixes randomness so results are reproducible |

---

## 12. Feature Importance

A trained tree tells you which features mattered most:

```python
for name, score in zip(X.columns, model.feature_importances_):
    print(f"{name}: {score:.3f}")
```

```text
study_hours: 0.867
assignments: 0.133
```

**Study hours** accounts for about 87% of the total impurity reduction, which matches the root question being about study hours. Importances always add up to 1.

---

## 13. Experiments to Try

### Experiment 1: Predict for different students

```python
for hours, assign in [(3, 1), (5, 1), (5, 0), (7, 0), (6, 1)]:
    s = pd.DataFrame({"study_hours": [hours], "assignments": [assign]})
    print(hours, "h,", "Yes" if assign else "No", "→",
          model.predict(s)[0], model.predict_proba(s)[0])
```

### Experiment 2: Change `max_depth`

```python
for depth in [1, 2, 3, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(X, y)
    print(f"max_depth={depth}: depth={m.get_depth()}, leaves={m.get_n_leaves()}, "
          f"train accuracy={m.score(X, y):.1f}")
    print(export_text(m, feature_names=list(X.columns)))
```

### Experiment 3: Use Entropy instead of Gini

```python
m = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=42).fit(X, y)
print(export_text(m, feature_names=list(X.columns)))
```

Compare it with the Gini tree. On this data they are identical.

### Experiment 4: See the path a student takes

```python
path = model.decision_path(new_student)
print("Nodes visited:", path.indices)   # [0 2 6] → root, assignments node, leaf
```

### Experiment 5: Add a student and watch the tree change

Add a 10-hour student who failed and rerun Program 1 and Program 2. Notice how one new row can change the questions. Decision Trees are **sensitive to small changes in data**.

---

## 14. Comparing KNN, Logistic Regression and Decision Tree

| Concept | KNN | Logistic Regression | Decision Tree |
|---|---|---|---|
| Approach | Nearest neighbours | Mathematical equation + sigmoid | Questions and conditions |
| What `fit()` learns | Nothing; stores the data | Coefficient (b1) and intercept (b0) | Decision rules (a tree) |
| How it predicts | Majority vote of K neighbours | Sigmoid probability + threshold | Follows branches to a leaf |
| How `predict_proba` works | Fraction of neighbours per class | `1 / (1 + e^(−z))` | Fraction of training rows per class in the leaf |
| Uses distance? | Yes | No | No |
| Feature scaling | Important | Recommended | **Not required** |
| Decision boundary | Irregular, follows the data | Always a straight line / plane | Rectangular, axis-aligned steps |
| Easy to explain? | Medium | Yes (odds ratios) | **Very easy** (readable rules) |
| Main risk | Slow on large data; noise when K is small | Can't capture non-linear patterns | **Overfitting** when grown too deep |
| Regression version | `KNeighborsRegressor` | None (its regression counterpart is Linear Regression) | `DecisionTreeRegressor` |

---

## 15. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'sklearn'` | scikit-learn not installed, or the venv is not active | Activate the venv, then `pip install scikit-learn` |
| `ModuleNotFoundError: No module named 'matplotlib'` | matplotlib not installed | `pip install matplotlib` |
| `ValueError: could not convert string to float: 'Yes'` | Text features passed to the tree | Encode them as numbers (`0 = No`, `1 = Yes`), e.g. `df["assignments"].map({"No": 0, "Yes": 1})` |
| `ValueError: X has 1 features, but DecisionTreeClassifier is expecting 2` | New student is missing a column | Give the new student **both** `study_hours` and `assignments` |
| Tree window doesn't appear | No display (remote server, some IDEs) | Open the saved `decision_tree.png` instead |
| Tree text overlaps in the picture | Figure too small | Increase `figsize`, or set `fontsize=10` in `plot_tree` |
| Different tree on each run | Random tie-breaking between equal splits | Set `random_state=42` |
| 100% training accuracy but poor results on new data | Overfitting | Lower `max_depth`, raise `min_samples_leaf`, or use `ccp_alpha` |

---

## 16. Interview Questions

**Q1. What is a Decision Tree Classifier?**
A supervised algorithm that predicts a class by following a sequence of feature-based questions from the root to a leaf.

**Q2. What are the root, decision and leaf nodes?**
The root is the first question; decision nodes are later questions; leaves hold the final prediction.

**Q3. How does a Decision Tree choose which feature to split on?**
It tries every feature and threshold and picks the split that gives the largest reduction in impurity (Gini or Entropy).

**Q4. What is Gini impurity?**
`1 − Σ pᵢ²`. It measures how mixed a group is: 0 is pure, and 0.5 is the maximum for two classes.

**Q5. What is Entropy and Information Gain?**
Entropy is `−Σ pᵢ log₂ pᵢ` (0 = pure, 1 = maximum for two classes). Information Gain is the drop in entropy after a split.

**Q6. Gini or Entropy: which should I use?**
They usually give very similar trees. Gini is the default and slightly faster.

**Q7. How does a Decision Tree compute `predict_proba`?**
From the class proportions of the training rows in the leaf the new sample reaches.

**Q8. Why are Decision Trees prone to overfitting, and how do you prevent it?**
They can keep splitting until they memorise the training data. Use `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_leaf_nodes` or pruning (`ccp_alpha`).

**Q9. Do Decision Trees need feature scaling?**
No. Each split compares one feature with a threshold, so the scale of the feature doesn't matter.

**Q10. Can a Decision Tree do regression?**
Yes, with `DecisionTreeRegressor`. Leaves predict the average of their training values, and splits minimise squared error instead of Gini.

**Q11. What are the main advantages and disadvantages?**
Advantages: easy to understand, no scaling needed, handles non-linear patterns, gives feature importance. Disadvantages: overfits easily, unstable with small data changes, and the boundaries are always axis-aligned steps.

**Q12. How do ensembles improve Decision Trees?**
Random Forest averages many trees trained on random samples; Gradient Boosting builds trees one after another, each fixing the last one's errors. Both are usually more accurate and stable than a single tree.

---

## 17. Next Steps

1. **Train-test split:** evaluate the tree on students it has never seen.
2. **Tune hyperparameters:** search `max_depth` and `min_samples_leaf` with `GridSearchCV`.
3. **Pruning:** use `ccp_alpha` to cut away weak branches.
4. **Random Forest:** combine many trees for better accuracy.
5. **Real dataset:** load a CSV with `pd.read_csv()` and apply the full workflow.

```python
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report

# df = pd.read_csv("students.csv")
# X = df.drop(columns="result"); y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

grid = GridSearchCV(
    DecisionTreeClassifier(random_state=42),
    {"max_depth": [2, 3, 4, 5, None], "min_samples_leaf": [1, 2, 5]},
    cv=5,
)
grid.fit(X_train, y_train)

print("Best settings:", grid.best_params_)
print(classification_report(y_test, grid.predict(X_test)))
```

> This snippet needs a larger dataset (dozens of rows or more). The 10-row example is too small for a 5-fold cross-validation.

---

## Summary

```
Historical data → Try every question → Score with Gini/Entropy → Keep the best split
      → Repeat on each branch → Tree of rules → New student follows the branches
      → Leaf → Prediction (and probability from the leaf's class counts)
```

| Step | For our new student (6 hours, assignments = Yes) |
|---|---|
| Root question | study_hours <= 4.5? → No |
| Next question | assignments <= 0.5? → No |
| Leaf | 0 Fail, 4 Pass |
| Probability | P(Pass) = 4/4 = 1.0 |
| Prediction | **PASS** |

**Decision Tree = "Ask the question that separates the classes best, then keep asking until the answer is clear."**
