# Decision Tree with Gini Impurity: Student Pass/Fail Predictor

A beginner-friendly project that builds a **Decision Tree using Gini impurity** (`criterion="gini"`). It predicts whether a student will **Pass** or **Fail** from **study hours** and **assignment completion**, and shows **every Gini calculation** the tree makes, by hand and with scikit-learn.

> **One-line definition:** A Gini Decision Tree asks, at every node, the question that **lowers Gini impurity the most**, and keeps asking until each group is pure or a stopping rule is reached.

> This is one of a pair. The companion README builds the **same tree with Entropy**, so you can compare the two side by side.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Setup](#3-setup)
4. [The Dataset](#4-the-dataset)
5. [What Is Gini Impurity?](#5-what-is-gini-impurity)
6. [The Program](#6-the-program)
7. [Execution and Output](#7-execution-and-output)
8. [Execution Flow](#8-execution-flow)
9. [Building the Tree Step by Step with Gini](#9-building-the-tree-step-by-step-with-gini)
10. [The Final Tree and Its Leaf Nodes](#10-the-final-tree-and-its-leaf-nodes)
11. [Predicting for a New Student](#11-predicting-for-a-new-student)
12. [Troubleshooting](#12-troubleshooting)
13. [Interview Questions](#13-interview-questions)
14. [Cheat Sheet](#14-cheat-sheet)

---

## 1. Project Overview

| Item | Details |
|---|---|
| Algorithm | Decision Tree Classifier |
| Split criterion | **Gini impurity** (`criterion="gini"`, the scikit-learn default) |
| Task | Binary classification (Pass / Fail) |
| Input features | `study_hours`, `assignments` (0 = No, 1 = Yes) |
| Output label | `result` |
| Library | scikit-learn, pandas, matplotlib |
| New student | 6 study hours, assignments = Yes |

---

## 2. Project Structure

```
decision-tree-gini/
├── README.md                 # This documentation
├── requirements.txt          # Python dependencies
├── decision_tree_gini.py     # Gini by hand + scikit-learn tree + prediction + diagram
└── tree_gini.png             # Tree diagram saved by the program
```

---

## 3. Setup

### Step 1: Create the project folder

```bash
mkdir decision-tree-gini
cd decision-tree-gini
```

### Step 2: Create and activate a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install pandas scikit-learn matplotlib
```

or put these lines in `requirements.txt` and run `pip install -r requirements.txt`:

```text
pandas
scikit-learn
matplotlib
```

### Step 4: Verify

```bash
python -c "import pandas, sklearn, matplotlib; print('All libraries installed')"
```

---

## 4. The Dataset

| Student | Study hours | Assignments | Result |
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

**Totals: 5 Pass, 5 Fail.** `assignments` is stored as **0 = No, 1 = Yes** because scikit-learn needs numbers.

---

## 5. What Is Gini Impurity?

### 5.1 Formula

```
Gini = 1 − (p_pass² + p_fail²)
```

`p_pass` = fraction of students in the group who passed; `p_fail` = fraction who failed.

### 5.2 Meaning

> **Gini = the chance that two students picked at random from the group have different results.**

| Gini | Meaning |
|---|---|
| **0** | Pure: every student has the same result |
| **0.5** | Most mixed possible for two classes (50% Pass, 50% Fail) |
| **Lower is better** | The tree looks for questions that make Gini smaller |

### 5.3 Quick examples

| Group | Calculation | Gini |
|---|---|---|
| 10 Pass, 0 Fail | 1 − (1.0² + 0.0²) = 1 − 1 | **0.0000** |
| 9 Pass, 1 Fail | 1 − (0.9² + 0.1²) = 1 − 0.82 | 0.1800 |
| 8 Pass, 2 Fail | 1 − (0.8² + 0.2²) = 1 − 0.68 | 0.3200 |
| 5 Pass, 1 Fail | 1 − ((5/6)² + (1/6)²) = 1 − 0.7222 | 0.2778 |
| 5 Pass, 5 Fail | 1 − (0.5² + 0.5²) = 1 − 0.5 | **0.5000** |

### 5.4 How Gini chooses a question

After a split there are two groups, so their Gini values are **weighted by size**:

```
Weighted Gini = (n_left / n) × Gini(left) + (n_right / n) × Gini(right)

Gini gain     = Gini(parent) − Weighted Gini
```

**The question with the largest Gini gain wins.**

---

## 6. The Program

The program does three things in one run:

1. **Calculates Gini by hand** for every possible question at every level of the tree.
2. **Trains scikit-learn's tree** with `criterion="gini"` and prints its rules and every node's Gini, so you can check them against your hand calculations.
3. **Predicts** for the new student and **draws** the tree.

### Create `decision_tree_gini.py`

```python
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

CRITERION = "gini"

# ---------------- Step 1: Historical student data ----------------
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Pass"],
}
df = pd.DataFrame(data)
features = ["study_hours", "assignments"]


# ---------------- Step 2: The impurity formula ----------------
def impurity(n_pass, n_fail):
    """Gini = 1 - (p_pass^2 + p_fail^2)"""
    total = n_pass + n_fail
    p_pass, p_fail = n_pass / total, n_fail / total
    return 1 - (p_pass ** 2 + p_fail ** 2)


def counts(rows):
    n_pass = int((rows["result"] == "Pass").sum())
    return n_pass, len(rows) - n_pass


# ---------------- Step 3: Score every possible split by hand ----------------
def best_split(rows, title):
    n_pass, n_fail = counts(rows)
    parent = impurity(n_pass, n_fail)
    print(f"\n{title}: {n_pass} Pass, {n_fail} Fail -> Gini = {parent:.4f}")
    print(f"{'Question':<22}{'Left (<=)':<12}{'Right (>)':<12}{'Weighted':>10}{'Gini gain':>12}")
    results = []
    for feature in features:
        values = sorted(rows[feature].unique())
        for a, b in zip(values, values[1:]):
            threshold = (a + b) / 2
            left = rows[rows[feature] <= threshold]
            right = rows[rows[feature] > threshold]
            lp, lf = counts(left)
            rp, rf = counts(right)
            weighted = (len(left) / len(rows)) * impurity(lp, lf) \
                     + (len(right) / len(rows)) * impurity(rp, rf)
            gain = parent - weighted
            print(f"{feature + ' <= ' + str(threshold):<22}{f'{lp}P {lf}F':<12}{f'{rp}P {rf}F':<12}"
                  f"{weighted:>10.4f}{gain:>12.4f}")
            results.append((feature, threshold, gain))
    top = max(r[2] for r in results)
    winners = [r for r in results if abs(r[2] - top) < 1e-9]
    for feature, threshold, gain in winners:
        print(f"Best question: {feature} <= {threshold}  (Gini gain = {gain:.4f})")
    if len(winners) > 1:
        print("TIE! These questions are equally good. scikit-learn keeps one of them.")
    return winners


# Root: all students. scikit-learn chooses study_hours <= 4.5
best_split(df, "ROOT (all 10 students)")

# Left side (study_hours <= 4.5) is already pure (4 Fail) -> LEAF.
# Right side is mixed, so search again. scikit-learn chooses assignments <= 0.5
right_branch = df[df["study_hours"] > 4.5]
best_split(right_branch, "LEVEL 2 (students with study_hours > 4.5)")

# Assignments = Yes side is pure (4 Pass) -> LEAF.
# Assignments = No side is mixed (S7, S9), so search again.
no_branch = right_branch[right_branch["assignments"] == 0]
best_split(no_branch, "LEVEL 3 (study_hours > 4.5 and assignments = No)")


# ---------------- Step 4: Let scikit-learn build the same tree ----------------
X = df[features]
y = df["result"]
model = DecisionTreeClassifier(criterion=CRITERION, random_state=42)
model.fit(X, y)

print("\nLearned rules (scikit-learn, criterion='" + CRITERION + "'):")
print(export_text(model, feature_names=features, show_weights=True))

tree = model.tree_
print(f"{'Node':<6}{'Type':<10}{'Samples':>8}{'[Fail, Pass]':>14}{'Gini':>10}")
for node in range(tree.node_count):
    kind = "Leaf" if tree.children_left[node] == -1 else "Decision"
    samples = int(tree.n_node_samples[node])
    fail, pas = [int(v) for v in (tree.value[node][0] * samples).round()]
    print(f"{node:<6}{kind:<10}{samples:>8}{str([fail, pas]):>14}{tree.impurity[node]:>10.4f}")


# ---------------- Step 5: Predict for a new student ----------------
new_student = pd.DataFrame({"study_hours": [6], "assignments": [1]})
print("\nNew student: study_hours = 6, assignments = Yes")
print("Leaf reached       :", model.apply(new_student)[0])
print("Classes            :", model.classes_)
print("Probabilities      :", model.predict_proba(new_student)[0])
print("Predicted Result   :", model.predict(new_student)[0])


# ---------------- Step 6: Draw the tree ----------------
plt.figure(figsize=(14, 8))
plot_tree(model, feature_names=features, class_names=model.classes_,
          filled=True, rounded=True)
plt.title("Decision Tree (criterion = '" + CRITERION + "')")
plt.savefig("tree_gini.png", dpi=120, bbox_inches="tight")
plt.show()
```

### How candidate questions are made

For `study_hours`, the program sorts the unique values and uses the **midpoint** between each neighbouring pair as a threshold (1.5, 2.5, …, 8.5). For `assignments` (0 or 1) the only threshold is **0.5**, which simply means "No vs Yes". scikit-learn generates candidates the same way.

---

## 7. Execution and Output

### Run

```bash
python decision_tree_gini.py
```

### Full output

```text
ROOT (all 10 students): 5 Pass, 5 Fail -> Gini = 0.5000
Question              Left (<=)   Right (>)     Weighted   Gini gain
study_hours <= 1.5    0P 1F       5P 4F           0.4444      0.0556
study_hours <= 2.5    0P 2F       5P 3F           0.3750      0.1250
study_hours <= 3.5    0P 3F       5P 2F           0.2857      0.2143
study_hours <= 4.5    0P 4F       5P 1F           0.1667      0.3333
study_hours <= 5.5    1P 5F       4P 0F           0.1667      0.3333
study_hours <= 6.5    2P 5F       3P 0F           0.2857      0.2143
study_hours <= 7.5    3P 5F       2P 0F           0.3750      0.1250
study_hours <= 8.5    4P 5F       1P 0F           0.4444      0.0556
assignments <= 0.5    1P 4F       4P 1F           0.3200      0.1800
Best question: study_hours <= 4.5  (Gini gain = 0.3333)
Best question: study_hours <= 5.5  (Gini gain = 0.3333)
TIE! These questions are equally good. scikit-learn keeps one of them.

LEVEL 2 (students with study_hours > 4.5): 5 Pass, 1 Fail -> Gini = 0.2778
Question              Left (<=)   Right (>)     Weighted   Gini gain
study_hours <= 5.5    1P 1F       4P 0F           0.1667      0.1111
study_hours <= 6.5    2P 1F       3P 0F           0.2222      0.0556
study_hours <= 7.5    3P 1F       2P 0F           0.2500      0.0278
study_hours <= 8.5    4P 1F       1P 0F           0.2667      0.0111
assignments <= 0.5    1P 1F       4P 0F           0.1667      0.1111
Best question: study_hours <= 5.5  (Gini gain = 0.1111)
Best question: assignments <= 0.5  (Gini gain = 0.1111)
TIE! These questions are equally good. scikit-learn keeps one of them.

LEVEL 3 (study_hours > 4.5 and assignments = No): 1 Pass, 1 Fail -> Gini = 0.5000
Question              Left (<=)   Right (>)     Weighted   Gini gain
study_hours <= 6.0    0P 1F       1P 0F           0.0000      0.5000
Best question: study_hours <= 6.0  (Gini gain = 0.5000)

Learned rules (scikit-learn, criterion='gini'):
|--- study_hours <= 4.50
|   |--- weights: [4.00, 0.00] class: Fail
|--- study_hours >  4.50
|   |--- assignments <= 0.50
|   |   |--- study_hours <= 6.00
|   |   |   |--- weights: [1.00, 0.00] class: Fail
|   |   |--- study_hours >  6.00
|   |   |   |--- weights: [0.00, 1.00] class: Pass
|   |--- assignments >  0.50
|   |   |--- weights: [0.00, 4.00] class: Pass

Node  Type       Samples  [Fail, Pass]      Gini
0     Decision        10        [5, 5]    0.5000
1     Leaf             4        [4, 0]    0.0000
2     Decision         6        [1, 5]    0.2778
3     Decision         2        [1, 1]    0.5000
4     Leaf             1        [1, 0]    0.0000
5     Leaf             1        [0, 1]    0.0000
6     Leaf             4        [0, 4]    0.0000

New student: study_hours = 6, assignments = Yes
Leaf reached       : 6
Classes            : ['Fail' 'Pass']
Probabilities      : [0. 1.]
Predicted Result   : Pass
```

A window also opens with the tree diagram, which is saved as `tree_gini.png`:

![Decision tree built with Gini](tree_gini.png)

---

## 8. Execution Flow

```mermaid
flowchart TD
    A[10 students: 5 Pass, 5 Fail] --> B["Gini(parent) = 0.5"]
    B --> C[Try every question: 8 study_hours thresholds + assignments]
    C --> D[Weighted Gini for each question]
    D --> E["Pick largest Gini gain: study_hours <= 4.5 (gain 0.3333)"]
    E --> F["Left: 4 Fail → Gini 0 → LEAF"]
    E --> G["Right: 5 Pass, 1 Fail → Gini 0.2778 → search again"]
    G --> H["assignments <= 0.5 (gain 0.1111)"]
    H --> I["Yes: 4 Pass → Gini 0 → LEAF"]
    H --> J["No: 1 Pass, 1 Fail → Gini 0.5 → search again"]
    J --> K["study_hours <= 6.0 (gain 0.5)"]
    K --> L["S9: Fail → LEAF"]
    K --> M["S7: Pass → LEAF"]
```

| Phase | Code | What happens |
|---|---|---|
| Data | `pd.DataFrame(data)` | Builds the 10-student table |
| Gini by hand | `best_split(...)` | Scores every question at each level |
| Model | `DecisionTreeClassifier(criterion="gini")` | Tells scikit-learn to use Gini |
| Training | `model.fit(X, y)` | Grows the tree using the same Gini search |
| Check | `model.tree_.impurity` | Gini of every node, matching the hand calculations |
| Predict | `model.predict(new_student)` | Follows the questions down to a leaf |
| Draw | `plot_tree(...)` | Saves `tree_gini.png` |

---

## 9. Building the Tree Step by Step with Gini

### Level 1: Root (all 10 students)

**Parent Gini**

```
5 Pass, 5 Fail
Gini = 1 − (0.5² + 0.5²) = 1 − 0.5 = 0.5000
```

**Best candidate: `study_hours <= 4.5`**

| Side | Students | Count | Gini |
|---|---|---|---|
| Left (≤ 4.5) | S1, S2, S3, S4 | 0 Pass, 4 Fail | 1 − (0² + 1²) = **0** |
| Right (> 4.5) | S5–S10 | 5 Pass, 1 Fail | 1 − ((5/6)² + (1/6)²) = **0.2778** |

```
Weighted Gini = (4/10)(0) + (6/10)(0.2778) = 0.1667
Gini gain     = 0.5000 − 0.1667 = 0.3333
```

**Compare with `assignments <= 0.5`**

| Side | Students | Count | Gini |
|---|---|---|---|
| No | S1, S2, S4, S7, S9 | 1 Pass, 4 Fail | 1 − (0.2² + 0.8²) = **0.32** |
| Yes | S3, S5, S6, S8, S10 | 4 Pass, 1 Fail | 1 − (0.8² + 0.2²) = **0.32** |

```
Weighted Gini = (5/10)(0.32) + (5/10)(0.32) = 0.3200
Gini gain     = 0.5000 − 0.3200 = 0.1800
```

**Decision:** `study_hours <= 4.5` (gain **0.3333**) beats `assignments` (gain 0.1800).

> **Tie:** `study_hours <= 5.5` also has gain 0.3333. When questions tie, scikit-learn keeps one of them; here it keeps 4.5.

The **left side is pure** (Gini = 0), so it becomes **Leaf 1: FAIL**.

---

### Level 2: Students with study_hours > 4.5

**Parent Gini**

```
S5, S6, S7, S8, S9, S10 → 5 Pass, 1 Fail
Gini = 1 − ((5/6)² + (1/6)²) = 1 − 0.7222 = 0.2778
```

**Chosen question: `assignments <= 0.5`**

| Side | Students | Count | Gini |
|---|---|---|---|
| No | S7, S9 | 1 Pass, 1 Fail | 1 − (0.5² + 0.5²) = **0.5** |
| Yes | S5, S6, S8, S10 | 4 Pass, 0 Fail | **0** |

```
Weighted Gini = (2/6)(0.5) + (4/6)(0) = 0.1667
Gini gain     = 0.2778 − 0.1667 = 0.1111
```

> **Tie:** `study_hours <= 5.5` also gives a gain of 0.1111 here. scikit-learn keeps `assignments`.

The **Yes side is pure**, so it becomes **Leaf 6: PASS**.

---

### Level 3: study_hours > 4.5 and assignments = No

**Parent Gini**

```
S7 (7 h, Pass), S9 (5 h, Fail) → 1 Pass, 1 Fail
Gini = 1 − (0.5² + 0.5²) = 0.5000
```

**Question: `study_hours <= 6.0`**

| Side | Student | Gini |
|---|---|---|
| ≤ 6.0 | S9 (Fail) | **0** |
| > 6.0 | S7 (Pass) | **0** |

```
Weighted Gini = 0
Gini gain     = 0.5000 − 0 = 0.5000
```

Both sides are pure, so they become **Leaf 4: FAIL** and **Leaf 5: PASS**. Every leaf is now pure, so the tree stops.

---

### Gini falls at every level

| Level | Node | Students | Gini before | Question | Gini gain |
|---|---|---|---|---|---|
| 1 | Node 0 | 10 | 0.5000 | `study_hours <= 4.5` | 0.3333 |
| 2 | Node 2 | 6 | 0.2778 | `assignments <= 0.5` | 0.1111 |
| 3 | Node 3 | 2 | 0.5000 | `study_hours <= 6.0` | 0.5000 |

---

## 10. The Final Tree and Its Leaf Nodes

```
                    [Node 0] study_hours <= 4.5 ?
                    Gini 0.5000 · [5 Fail, 5 Pass]
                   /                            \
               True                              False
                 /                                  \
     [Node 1] LEAF                       [Node 2] assignments <= 0.5 ?
     Gini 0 · [4 Fail, 0 Pass]           Gini 0.2778 · [1 Fail, 5 Pass]
     → FAIL                              /                          \
                                    True (No)                    False (Yes)
                                      /                              \
                   [Node 3] study_hours <= 6.0 ?          [Node 6] LEAF
                   Gini 0.5000 · [1 Fail, 1 Pass]         Gini 0 · [0 Fail, 4 Pass]
                     /                  \                 → PASS
                  True                  False
                   /                      \
        [Node 4] LEAF               [Node 5] LEAF
        Gini 0 · [1 Fail, 0 Pass]   Gini 0 · [0 Fail, 1 Pass]
        → FAIL (S9)                 → PASS (S7)
```

### Leaf nodes

| Leaf | Students inside | [Fail, Pass] | Gini | Prediction | P(Pass) |
|---|---|---|---|---|---|
| Node 1 | S1, S2, S3, S4 | [4, 0] | 0 | Fail | 0.00 |
| Node 4 | S9 | [1, 0] | 0 | Fail | 0.00 |
| Node 5 | S7 | [0, 1] | 0 | Pass | 1.00 |
| Node 6 | S5, S6, S8, S10 | [0, 4] | 0 | Pass | 1.00 |

- A **leaf node** has no question; it gives the final answer.
- **Prediction** = the majority class in the leaf.
- **Probability** = class count ÷ total students in the leaf.
- Leaves 4 and 5 hold **one student each**. Pure, but a rule built on a single student may be **overfitting**. Setting `max_depth=2` would stop the tree before that split.

### Reading a box in `tree_gini.png`

```
assignments <= 0.5      ← the question (True goes left)
gini = 0.278            ← Gini impurity of this node
samples = 6             ← students reaching this node
value = [1, 5]          ← [Fail, Pass] counts (order = model.classes_)
class = Pass            ← majority class
```

---

## 11. Predicting for a New Student

New student: **study_hours = 6, assignments = Yes (1)**

```
Node 0: study_hours <= 4.5 ?   6 <= 4.5 → False → Node 2
Node 2: assignments <= 0.5 ?   1 <= 0.5 → False → Node 6
Node 6: LEAF [0 Fail, 4 Pass]
```

```
P(Fail) = 0 / 4 = 0.0
P(Pass) = 4 / 4 = 1.0     → Predicted Result: PASS
```

This matches the program output: `Leaf reached: 6`, `Probabilities: [0. 1.]`, `Predicted Result: Pass`.

### Try other students

```python
for hours, assign in [(3, 1), (5, 0), (7, 0), (8, 1)]:
    s = pd.DataFrame({"study_hours": [hours], "assignments": [assign]})
    print(hours, assign, "→ leaf", model.apply(s)[0], model.predict(s)[0])
```

| Study hours | Assignments | Leaf | Prediction |
|---|---|---|---|
| 3 | Yes | 1 | Fail |
| 5 | No | 4 | Fail |
| 7 | No | 5 | Pass |
| 8 | Yes | 6 | Pass |

---

## 12. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` | Library missing or venv not active | Activate the venv, then `pip install pandas scikit-learn matplotlib` |
| `could not convert string to float: 'Yes'` | Text feature passed to the tree | Encode as numbers: `df["assignments"].map({"No": 0, "Yes": 1})` |
| `X has 1 features, but ... expecting 2` | New student missing a column | Give both `study_hours` and `assignments` |
| No window appears | No display available | Open the saved `tree_gini.png` |
| Hand calculation picks a different tied question | Ties are broken differently | Any tied question is equally good; the program prints all ties |
| Different tree on each run | Random tie-breaking | Keep `random_state=42` |

---

## 13. Interview Questions

**Q1. What is Gini impurity?**
`1 − Σ pᵢ²`: the probability that two randomly picked samples from a node belong to different classes.

**Q2. What are its minimum and maximum values?**
0 for a pure node. For two classes the maximum is 0.5; for k classes it is `1 − 1/k`.

**Q3. How does a Decision Tree use Gini to choose a split?**
It computes the weighted Gini of the two child groups for every candidate question and picks the one with the largest drop from the parent's Gini.

**Q4. Why weight the child Gini values?**
So a large mixed group counts more than a small pure one.

**Q5. Is Gini the default in scikit-learn?**
Yes, `DecisionTreeClassifier()` uses `criterion="gini"`.

**Q6. Why is Gini sometimes preferred over Entropy?**
It avoids logarithms, so it is slightly faster, and it usually produces almost the same tree.

**Q7. Which algorithm family uses Gini?**
CART (Classification and Regression Trees), which scikit-learn implements.

**Q8. What does a leaf with Gini 0 mean?**
All its training samples share one class, so its predicted probability is 0% or 100%.

---

## 14. Cheat Sheet

```
GINI                 = 1 − (p_pass² + p_fail²)
Pure node            = 0        Max (2 classes) = 0.5
Weighted Gini        = (nL/n)·Gini(L) + (nR/n)·Gini(R)
Gini gain            = Gini(parent) − Weighted Gini
Best question        = largest Gini gain
Leaf                 = node with no question → majority class
Leaf probability     = class count / samples in leaf
scikit-learn         = DecisionTreeClassifier(criterion="gini")
```

| Our tree | Gini before | Question | Gini gain |
|---|---|---|---|
| Root | 0.5000 | `study_hours <= 4.5` | 0.3333 |
| Level 2 | 0.2778 | `assignments <= 0.5` | 0.1111 |
| Level 3 | 0.5000 | `study_hours <= 6.0` | 0.5000 |
| **New student (6 h, Yes)** | | Leaf 6 [0, 4] | **PASS** |
