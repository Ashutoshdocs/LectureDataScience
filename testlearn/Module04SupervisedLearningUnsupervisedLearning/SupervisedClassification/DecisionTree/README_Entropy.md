# Decision Tree with Entropy: Student Pass/Fail Predictor

A beginner-friendly project that builds a **Decision Tree using Entropy and Information Gain** (`criterion="entropy"`). It predicts whether a student will **Pass** or **Fail** from **study hours** and **assignment completion**, and shows **every Entropy calculation** the tree makes, by hand and with scikit-learn.

> **One-line definition:** An Entropy Decision Tree asks, at every node, the question with the **highest Information Gain** (the biggest drop in uncertainty), and keeps asking until each group is pure or a stopping rule is reached.

> This is one of a pair. The companion README builds the **same tree with Gini**, so you can compare the two side by side.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Setup](#3-setup)
4. [The Dataset](#4-the-dataset)
5. [What Is Entropy?](#5-what-is-entropy)
6. [The Program](#6-the-program)
7. [Execution and Output](#7-execution-and-output)
8. [Execution Flow](#8-execution-flow)
9. [Building the Tree Step by Step with Entropy](#9-building-the-tree-step-by-step-with-entropy)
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
| Split criterion | **Entropy / Information Gain** (`criterion="entropy"`) |
| Task | Binary classification (Pass / Fail) |
| Input features | `study_hours`, `assignments` (0 = No, 1 = Yes) |
| Output label | `result` |
| Library | scikit-learn, pandas, matplotlib |
| New student | 6 study hours, assignments = Yes |

---

## 2. Project Structure

```
decision-tree-entropy/
├── README.md                   # This documentation
├── requirements.txt            # Python dependencies
├── decision_tree_entropy.py    # Entropy by hand + scikit-learn tree + prediction + diagram
└── tree_entropy.png            # Tree diagram saved by the program
```

---

## 3. Setup

### Step 1: Create the project folder

```bash
mkdir decision-tree-entropy
cd decision-tree-entropy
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

## 5. What Is Entropy?

### 5.1 Formula

```
Entropy = −( p_pass · log₂(p_pass) + p_fail · log₂(p_fail) )
```

`p_pass` = fraction of students in the group who passed; `p_fail` = fraction who failed.

### 5.2 Meaning

> **Entropy = how uncertain we are about a random student's result**, measured as the average number of yes/no questions needed to find it out.

| Entropy | Meaning |
|---|---|
| **0** | Pure: no uncertainty, every student has the same result |
| **1** | Most uncertain possible for two classes (50% Pass, 50% Fail) |
| **Lower is better** | The tree looks for questions that reduce Entropy |

### 5.3 A quick log₂ refresher

`log₂(x)` answers: "2 to what power gives x?"

| x | log₂(x) |
|---|---|
| 1 | 0 |
| 0.9 | −0.1520 |
| 0.8 | −0.3219 |
| 5/6 ≈ 0.8333 | −0.2630 |
| 0.5 | −1 |
| 0.2 | −2.3219 |
| 1/6 ≈ 0.1667 | −2.5850 |
| 0.1 | −3.3219 |

- For fractions between 0 and 1, `log₂` is **negative**, so the formula starts with a **minus sign** to make Entropy positive.
- **Special rule:** `log₂(0)` is undefined, so we treat `0 · log₂(0) = 0`. A class with no students adds no uncertainty. The program does this with `if p > 0`.

### 5.4 Quick examples

| Group | Calculation | Entropy |
|---|---|---|
| 10 Pass, 0 Fail | −(1·0 + 0) | **0.0000** |
| 9 Pass, 1 Fail | −(0.9·(−0.1520) + 0.1·(−3.3219)) = 0.1368 + 0.3322 | 0.4690 |
| 8 Pass, 2 Fail | −(0.8·(−0.3219) + 0.2·(−2.3219)) = 0.2575 + 0.4644 | 0.7219 |
| 5 Pass, 1 Fail | −(0.8333·(−0.2630) + 0.1667·(−2.5850)) = 0.2192 + 0.4308 | 0.6500 |
| 5 Pass, 5 Fail | −(0.5·(−1) + 0.5·(−1)) | **1.0000** |

### 5.5 How Entropy chooses a question: Information Gain

After a split there are two groups, so their Entropy values are **weighted by size**:

```
Weighted Entropy = (n_left / n) × Entropy(left) + (n_right / n) × Entropy(right)

Information Gain = Entropy(parent) − Weighted Entropy
```

**The question with the highest Information Gain wins.**

---

## 6. The Program

The program does three things in one run:

1. **Calculates Entropy and Information Gain by hand** for every possible question at every level of the tree.
2. **Trains scikit-learn's tree** with `criterion="entropy"` and prints its rules and every node's Entropy, so you can check them against your hand calculations.
3. **Predicts** for the new student and **draws** the tree.

### Create `decision_tree_entropy.py`

```python
import math
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

CRITERION = "entropy"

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
    """Entropy = -(p_pass * log2(p_pass) + p_fail * log2(p_fail))"""
    total = n_pass + n_fail
    result = 0.0
    for count in (n_pass, n_fail):
        p = count / total
        if p > 0:                      # 0 * log2(0) is treated as 0
            result -= p * math.log2(p)
    return result


def counts(rows):
    n_pass = int((rows["result"] == "Pass").sum())
    return n_pass, len(rows) - n_pass


# ---------------- Step 3: Score every possible split by hand ----------------
def best_split(rows, title):
    n_pass, n_fail = counts(rows)
    parent = impurity(n_pass, n_fail)
    print(f"\n{title}: {n_pass} Pass, {n_fail} Fail -> Entropy = {parent:.4f}")
    print(f"{'Question':<22}{'Left (<=)':<12}{'Right (>)':<12}{'Weighted':>10}{'Info gain':>12}")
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
        print(f"Best question: {feature} <= {threshold}  (Info gain = {gain:.4f})")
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
print(f"{'Node':<6}{'Type':<10}{'Samples':>8}{'[Fail, Pass]':>14}{'Entropy':>10}")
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
plt.savefig("tree_entropy.png", dpi=120, bbox_inches="tight")
plt.show()
```

### How candidate questions are made

For `study_hours`, the program sorts the unique values and uses the **midpoint** between each neighbouring pair as a threshold (1.5, 2.5, …, 8.5). For `assignments` (0 or 1) the only threshold is **0.5**, which simply means "No vs Yes". scikit-learn generates candidates the same way.

---

## 7. Execution and Output

### Run

```bash
python decision_tree_entropy.py
```

### Full output

```text
ROOT (all 10 students): 5 Pass, 5 Fail -> Entropy = 1.0000
Question              Left (<=)   Right (>)     Weighted   Info gain
study_hours <= 1.5    0P 1F       5P 4F           0.8920      0.1080
study_hours <= 2.5    0P 2F       5P 3F           0.7635      0.2365
study_hours <= 3.5    0P 3F       5P 2F           0.6042      0.3958
study_hours <= 4.5    0P 4F       5P 1F           0.3900      0.6100
study_hours <= 5.5    1P 5F       4P 0F           0.3900      0.6100
study_hours <= 6.5    2P 5F       3P 0F           0.6042      0.3958
study_hours <= 7.5    3P 5F       2P 0F           0.7635      0.2365
study_hours <= 8.5    4P 5F       1P 0F           0.8920      0.1080
assignments <= 0.5    1P 4F       4P 1F           0.7219      0.2781
Best question: study_hours <= 4.5  (Info gain = 0.6100)
Best question: study_hours <= 5.5  (Info gain = 0.6100)
TIE! These questions are equally good. scikit-learn keeps one of them.

LEVEL 2 (students with study_hours > 4.5): 5 Pass, 1 Fail -> Entropy = 0.6500
Question              Left (<=)   Right (>)     Weighted   Info gain
study_hours <= 5.5    1P 1F       4P 0F           0.3333      0.3167
study_hours <= 6.5    2P 1F       3P 0F           0.4591      0.1909
study_hours <= 7.5    3P 1F       2P 0F           0.5409      0.1092
study_hours <= 8.5    4P 1F       1P 0F           0.6016      0.0484
assignments <= 0.5    1P 1F       4P 0F           0.3333      0.3167
Best question: study_hours <= 5.5  (Info gain = 0.3167)
Best question: assignments <= 0.5  (Info gain = 0.3167)
TIE! These questions are equally good. scikit-learn keeps one of them.

LEVEL 3 (study_hours > 4.5 and assignments = No): 1 Pass, 1 Fail -> Entropy = 1.0000
Question              Left (<=)   Right (>)     Weighted   Info gain
study_hours <= 6.0    0P 1F       1P 0F           0.0000      1.0000
Best question: study_hours <= 6.0  (Info gain = 1.0000)

Learned rules (scikit-learn, criterion='entropy'):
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

Node  Type       Samples  [Fail, Pass]   Entropy
0     Decision        10        [5, 5]    1.0000
1     Leaf             4        [4, 0]    0.0000
2     Decision         6        [1, 5]    0.6500
3     Decision         2        [1, 1]    1.0000
4     Leaf             1        [1, 0]    0.0000
5     Leaf             1        [0, 1]    0.0000
6     Leaf             4        [0, 4]    0.0000

New student: study_hours = 6, assignments = Yes
Leaf reached       : 6
Classes            : ['Fail' 'Pass']
Probabilities      : [0. 1.]
Predicted Result   : Pass
```

A window also opens with the tree diagram, which is saved as `tree_entropy.png`:

![Decision tree built with Entropy](tree_entropy.png)

---

## 8. Execution Flow

```mermaid
flowchart TD
    A[10 students: 5 Pass, 5 Fail] --> B["Entropy(parent) = 1.0"]
    B --> C[Try every question: 8 study_hours thresholds + assignments]
    C --> D[Weighted Entropy for each question]
    D --> E["Pick highest Information Gain: study_hours <= 4.5 (IG 0.6100)"]
    E --> F["Left: 4 Fail → Entropy 0 → LEAF"]
    E --> G["Right: 5 Pass, 1 Fail → Entropy 0.6500 → search again"]
    G --> H["assignments <= 0.5 (IG 0.3167)"]
    H --> I["Yes: 4 Pass → Entropy 0 → LEAF"]
    H --> J["No: 1 Pass, 1 Fail → Entropy 1.0 → search again"]
    J --> K["study_hours <= 6.0 (IG 1.0)"]
    K --> L["S9: Fail → LEAF"]
    K --> M["S7: Pass → LEAF"]
```

| Phase | Code | What happens |
|---|---|---|
| Data | `pd.DataFrame(data)` | Builds the 10-student table |
| Entropy by hand | `best_split(...)` | Scores every question at each level |
| Model | `DecisionTreeClassifier(criterion="entropy")` | Tells scikit-learn to use Entropy |
| Training | `model.fit(X, y)` | Grows the tree using the same Information Gain search |
| Check | `model.tree_.impurity` | Entropy of every node, matching the hand calculations |
| Predict | `model.predict(new_student)` | Follows the questions down to a leaf |
| Draw | `plot_tree(...)` | Saves `tree_entropy.png` |

---

## 9. Building the Tree Step by Step with Entropy

### Level 1: Root (all 10 students)

**Parent Entropy**

```
5 Pass, 5 Fail
Entropy = −(0.5 · log₂0.5 + 0.5 · log₂0.5)
        = −(0.5 · (−1) + 0.5 · (−1))
        = 1.0000
```

**Best candidate: `study_hours <= 4.5`**

| Side | Students | Count | Entropy |
|---|---|---|---|
| Left (≤ 4.5) | S1, S2, S3, S4 | 0 Pass, 4 Fail | **0** |
| Right (> 4.5) | S5–S10 | 5 Pass, 1 Fail | −(5/6·log₂(5/6) + 1/6·log₂(1/6)) = **0.6500** |

```
Weighted Entropy = (4/10)(0) + (6/10)(0.6500) = 0.3900
Information Gain = 1.0000 − 0.3900 = 0.6100
```

**Compare with `assignments <= 0.5`**

| Side | Students | Count | Entropy |
|---|---|---|---|
| No | S1, S2, S4, S7, S9 | 1 Pass, 4 Fail | −(0.2·log₂0.2 + 0.8·log₂0.8) = **0.7219** |
| Yes | S3, S5, S6, S8, S10 | 4 Pass, 1 Fail | −(0.8·log₂0.8 + 0.2·log₂0.2) = **0.7219** |

```
Weighted Entropy = (5/10)(0.7219) + (5/10)(0.7219) = 0.7219
Information Gain = 1.0000 − 0.7219 = 0.2781
```

**Decision:** `study_hours <= 4.5` (IG **0.6100**) beats `assignments` (IG 0.2781).

> **Tie:** `study_hours <= 5.5` also has IG 0.6100. When questions tie, scikit-learn keeps one of them; here it keeps 4.5.

The **left side is pure** (Entropy = 0), so it becomes **Leaf 1: FAIL**.

---

### Level 2: Students with study_hours > 4.5

**Parent Entropy**

```
S5, S6, S7, S8, S9, S10 → 5 Pass, 1 Fail
Entropy = −(0.8333 · (−0.2630) + 0.1667 · (−2.5850))
        = 0.2192 + 0.4308
        = 0.6500
```

**Chosen question: `assignments <= 0.5`**

| Side | Students | Count | Entropy |
|---|---|---|---|
| No | S7, S9 | 1 Pass, 1 Fail | −(0.5·(−1) + 0.5·(−1)) = **1.0** |
| Yes | S5, S6, S8, S10 | 4 Pass, 0 Fail | **0** |

```
Weighted Entropy = (2/6)(1.0) + (4/6)(0) = 0.3333
Information Gain = 0.6500 − 0.3333 = 0.3167
```

> **Tie:** `study_hours <= 5.5` also gives IG 0.3167 here. scikit-learn keeps `assignments`.

The **Yes side is pure**, so it becomes **Leaf 6: PASS**.

---

### Level 3: study_hours > 4.5 and assignments = No

**Parent Entropy**

```
S7 (7 h, Pass), S9 (5 h, Fail) → 1 Pass, 1 Fail
Entropy = 1.0000
```

**Question: `study_hours <= 6.0`**

| Side | Student | Entropy |
|---|---|---|
| ≤ 6.0 | S9 (Fail) | **0** |
| > 6.0 | S7 (Pass) | **0** |

```
Weighted Entropy = 0
Information Gain = 1.0000 − 0 = 1.0000   ← the maximum possible: all uncertainty removed
```

Both sides are pure, so they become **Leaf 4: FAIL** and **Leaf 5: PASS**. Every leaf is now pure, so the tree stops.

---

### Entropy falls at every level

| Level | Node | Students | Entropy before | Question | Information Gain |
|---|---|---|---|---|---|
| 1 | Node 0 | 10 | 1.0000 | `study_hours <= 4.5` | 0.6100 |
| 2 | Node 2 | 6 | 0.6500 | `assignments <= 0.5` | 0.3167 |
| 3 | Node 3 | 2 | 1.0000 | `study_hours <= 6.0` | 1.0000 |

---

## 10. The Final Tree and Its Leaf Nodes

```
                    [Node 0] study_hours <= 4.5 ?
                    Entropy 1.0000 · [5 Fail, 5 Pass]
                   /                              \
               True                                False
                 /                                    \
     [Node 1] LEAF                         [Node 2] assignments <= 0.5 ?
     Entropy 0 · [4 Fail, 0 Pass]          Entropy 0.6500 · [1 Fail, 5 Pass]
     → FAIL                                /                            \
                                      True (No)                      False (Yes)
                                        /                                \
                   [Node 3] study_hours <= 6.0 ?              [Node 6] LEAF
                   Entropy 1.0000 · [1 Fail, 1 Pass]          Entropy 0 · [0 Fail, 4 Pass]
                     /                    \                   → PASS
                  True                    False
                   /                        \
        [Node 4] LEAF                 [Node 5] LEAF
        Entropy 0 · [1 Fail, 0 Pass]  Entropy 0 · [0 Fail, 1 Pass]
        → FAIL (S9)                   → PASS (S7)
```

### Leaf nodes

| Leaf | Students inside | [Fail, Pass] | Entropy | Prediction | P(Pass) |
|---|---|---|---|---|---|
| Node 1 | S1, S2, S3, S4 | [4, 0] | 0 | Fail | 0.00 |
| Node 4 | S9 | [1, 0] | 0 | Fail | 0.00 |
| Node 5 | S7 | [0, 1] | 0 | Pass | 1.00 |
| Node 6 | S5, S6, S8, S10 | [0, 4] | 0 | Pass | 1.00 |

- A **leaf node** has no question; it gives the final answer.
- **Prediction** = the majority class in the leaf.
- **Probability** = class count ÷ total students in the leaf.
- Leaves 4 and 5 hold **one student each**. Pure, but a rule built on a single student may be **overfitting**. Setting `max_depth=2` would stop the tree before that split.

### Reading a box in `tree_entropy.png`

```
assignments <= 0.5      ← the question (True goes left)
entropy = 0.65          ← Entropy of this node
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
| `ValueError: math domain error` | Calling `math.log2(0)` | Skip classes with `p = 0` (the program uses `if p > 0`) |
| `could not convert string to float: 'Yes'` | Text feature passed to the tree | Encode as numbers: `df["assignments"].map({"No": 0, "Yes": 1})` |
| `X has 1 features, but ... expecting 2` | New student missing a column | Give both `study_hours` and `assignments` |
| No window appears | No display available | Open the saved `tree_entropy.png` |
| Hand calculation picks a different tied question | Ties are broken differently | Any tied question is equally good; the program prints all ties |
| Different tree on each run | Random tie-breaking | Keep `random_state=42` |

---

## 13. Interview Questions

**Q1. What is Entropy in a Decision Tree?**
`−Σ pᵢ log₂ pᵢ`: a measure of uncertainty in a node. 0 means pure; higher means more mixed.

**Q2. What are its minimum and maximum values?**
0 for a pure node. For two classes the maximum is 1; for k classes it is `log₂(k)`.

**Q3. What is Information Gain?**
Parent Entropy minus the weighted Entropy of the children. The tree picks the question with the highest Information Gain.

**Q4. Why is there a minus sign in the formula?**
`log₂` of a probability (between 0 and 1) is negative, so the minus sign makes Entropy positive.

**Q5. How do you handle a class with probability 0?**
Treat `0 · log₂(0)` as 0, since an empty class adds no uncertainty.

**Q6. How do you use Entropy in scikit-learn?**
`DecisionTreeClassifier(criterion="entropy")`. (`criterion="log_loss"` gives the same result.)

**Q7. Which algorithms use Entropy / Information Gain?**
ID3 and C4.5. C4.5 uses a variation called *Gain Ratio* to avoid favouring features with many values.

**Q8. Entropy vs Gini: which should I use?**
They usually build almost the same tree. Entropy is slightly slower because of the logarithm; Gini is scikit-learn's default.

---

## 14. Cheat Sheet

```
ENTROPY              = −(p_pass·log₂ p_pass + p_fail·log₂ p_fail)
Pure node            = 0        Max (2 classes) = 1.0
0 · log₂(0)          = 0
Weighted Entropy     = (nL/n)·E(L) + (nR/n)·E(R)
Information Gain     = E(parent) − Weighted Entropy
Best question        = highest Information Gain
Leaf                 = node with no question → majority class
Leaf probability     = class count / samples in leaf
scikit-learn         = DecisionTreeClassifier(criterion="entropy")
```

| Our tree | Entropy before | Question | Information Gain |
|---|---|---|---|
| Root | 1.0000 | `study_hours <= 4.5` | 0.6100 |
| Level 2 | 0.6500 | `assignments <= 0.5` | 0.3167 |
| Level 3 | 1.0000 | `study_hours <= 6.0` | 1.0000 |
| **New student (6 h, Yes)** | | Leaf 6 [0, 4] | **PASS** |
