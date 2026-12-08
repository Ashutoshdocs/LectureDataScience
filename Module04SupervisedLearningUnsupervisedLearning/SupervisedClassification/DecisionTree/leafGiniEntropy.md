# Leaf Nodes, Gini Impurity and Entropy: Explained Simply

A beginner-friendly guide to the three ideas that make a **Decision Tree** work:

| Idea | One-line meaning |
|---|---|
| **Leaf node** | Where the tree stops asking questions and gives its answer |
| **Gini impurity** | How mixed a group is (0 = all the same class) |
| **Entropy** | How uncertain a group is (0 = no uncertainty) |

Every example uses the **same 10-student dataset** as the Decision Tree lesson, and every number in this README comes from the program in [Section 2](#2-setup-and-run).

---

## Table of Contents

1. [The Big Picture](#1-the-big-picture)
2. [Setup and Run](#2-setup-and-run)
3. [The Dataset](#3-the-dataset)
4. [Leaf Nodes](#4-leaf-nodes)
5. [Gini Impurity](#5-gini-impurity)
6. [Entropy](#6-entropy)
7. [Gini vs Entropy Side by Side](#7-gini-vs-entropy-side-by-side)
8. [Using Gini and Entropy to Choose a Split](#8-using-gini-and-entropy-to-choose-a-split)
9. [Every Node in Our Tree](#9-every-node-in-our-tree)
10. [Impure Leaves and Probability](#10-impure-leaves-and-probability)
11. [More Than Two Classes](#11-more-than-two-classes)
12. [Common Mistakes](#12-common-mistakes)
13. [Interview Questions](#13-interview-questions)
14. [Cheat Sheet](#14-cheat-sheet)

---

## 1. The Big Picture

A Decision Tree is built by repeating one loop:

```
   ┌──────────────────────────────────────────────┐
   │  A group of students arrives at a node        │
   └───────────────────────┬──────────────────────┘
                           ▼
   ┌──────────────────────────────────────────────┐
   │  Measure how mixed it is (Gini or Entropy)    │
   └───────────────────────┬──────────────────────┘
                           ▼
              ┌─────────────────────────┐
              │ Pure, or a stop rule hit?│
              └──────┬───────────┬──────┘
                 YES │           │ NO
                     ▼           ▼
        ┌──────────────────┐  ┌────────────────────────────────────┐
        │ Make a LEAF node  │  │ Find the question that lowers      │
        │ (final answer)    │  │ Gini/Entropy the most, split, and  │
        └──────────────────┘  │ repeat the loop on each new group   │
                              └────────────────────────────────────┘
```

- **Gini and Entropy** decide **which question** to ask.
- **Leaf nodes** are **where the questions stop** and the answer is given.

---

## 2. Setup and Run

### Install

```bash
python -m venv venv
# Windows: venv\Scripts\activate    macOS/Linux: source venv/bin/activate
pip install pandas scikit-learn
```

### Create `impurity_explained.py`

The program has five parts:

1. Calculates Gini and Entropy by hand for every mix of 10 students.
2. Trains a Gini tree and prints every node, checking scikit-learn's impurity against the hand formula.
3. Does the same for an Entropy tree.
4. Trains a shallow tree (`max_depth=1`) to show **impure leaves**.
5. Shows which leaf a new student lands in, and the probability that leaf gives.

```python
import math
import pandas as pd
from sklearn.tree import DecisionTreeClassifier


# ---------- Part 1: Gini and Entropy by hand ----------
def gini(n_pass, n_fail):
    total = n_pass + n_fail
    p, f = n_pass / total, n_fail / total
    return 1 - (p ** 2 + f ** 2)


def entropy(n_pass, n_fail):
    total = n_pass + n_fail
    result = 0.0
    for count in (n_pass, n_fail):
        p = count / total
        if p > 0:                      # log2(0) is undefined; 0 * log2(0) is treated as 0
            result -= p * math.log2(p)
    return result


print("Part 1: Impurity of groups of 10 students")
print(f"{'Pass':>5}{'Fail':>6}{'Gini':>9}{'Entropy':>10}")
for n_pass in range(10, -1, -1):
    n_fail = 10 - n_pass
    print(f"{n_pass:>5}{n_fail:>6}{gini(n_pass, n_fail):>9.4f}{entropy(n_pass, n_fail):>10.4f}")


# ---------- Part 2: Train trees and inspect every node ----------
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Pass"],
}
df = pd.DataFrame(data)
X = df[["study_hours", "assignments"]]
y = df["result"]
features = list(X.columns)


def describe_nodes(model, title):
    tree = model.tree_
    print(f"\n{title}")
    print(f"{'Node':<6}{'Type':<10}{'Rule':<22}{'Samples':>8}{'[Fail, Pass]':>15}"
          f"{'Impurity':>10}{'Check':>8}")
    for node in range(tree.node_count):
        is_leaf = tree.children_left[node] == -1
        rule = "-" if is_leaf else f"{features[tree.feature[node]]} <= {tree.threshold[node]:.1f}"
        samples = int(tree.n_node_samples[node])
        n_fail, n_pass = [int(v) for v in (tree.value[node][0] * samples).round()]
        check = (gini if model.criterion == "gini" else entropy)(n_pass, n_fail)
        print(f"{node:<6}{'Leaf' if is_leaf else 'Decision':<10}{rule:<22}{samples:>8}"
              f"{str([n_fail, n_pass]):>15}{tree.impurity[node]:>10.4f}{check:>8.4f}")


full = DecisionTreeClassifier(criterion="gini", random_state=42).fit(X, y)
describe_nodes(full, "Part 2: Gini tree (no depth limit)")

ent = DecisionTreeClassifier(criterion="entropy", random_state=42).fit(X, y)
describe_nodes(ent, "Part 3: Entropy tree (no depth limit)")

stump = DecisionTreeClassifier(criterion="gini", max_depth=1, random_state=42).fit(X, y)
describe_nodes(stump, "Part 4: Gini tree with max_depth=1 (impure leaves)")


# ---------- Part 5: Which leaf does a new student land in? ----------
new_student = pd.DataFrame({"study_hours": [5], "assignments": [0]})
for name, model in [("Full tree", full), ("max_depth=1", stump)]:
    leaf = model.apply(new_student)[0]
    print(f"\nPart 5 ({name}): new student (5 h, No) lands in leaf node {leaf}")
    print("  predict_proba [Fail, Pass]:", model.predict_proba(new_student)[0].round(3))
    print("  prediction:", model.predict(new_student)[0])
```

### Run

```bash
python impurity_explained.py
```

The output is explained piece by piece in the sections below.

> **Note:** in scikit-learn 1.4 and later, `tree_.value` stores class **proportions**, so the program multiplies by `samples` to get counts.

---

## 3. The Dataset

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

**Totals: 5 Pass, 5 Fail.**

The tree learned from this data (node numbers are scikit-learn's):

```
                    [Node 0]  study_hours <= 4.5 ?
                    10 students: 5 Fail, 5 Pass
                   /                          \
              True                              False
               /                                  \
     [Node 1]  LEAF                    [Node 2]  assignments <= 0.5 ?
     4 students: 4 Fail, 0 Pass        6 students: 1 Fail, 5 Pass
     → FAIL                            /                          \
                                   True (No)                     False (Yes)
                                     /                              \
                     [Node 3]  study_hours <= 6.0 ?       [Node 6]  LEAF
                     2 students: 1 Fail, 1 Pass           4 students: 0 Fail, 4 Pass
                     /                 \                  → PASS
                  True                 False
                   /                     \
          [Node 4]  LEAF            [Node 5]  LEAF
          S9: 1 Fail, 0 Pass        S7: 0 Fail, 1 Pass
          → FAIL                    → PASS
```

---

## 4. Leaf Nodes

### 4.1 What is a leaf node?

A **leaf node** (also called a **terminal node**) is a node with **no question and no children**. It is the end of a path, where the tree gives its prediction.

| Node type | Has a question? | Has children? | Gives a prediction? |
|---|---|---|---|
| Root node | Yes | Yes | No (passes the student on) |
| Decision node | Yes | Yes | No (passes the student on) |
| **Leaf node** | **No** | **No** | **Yes** |

In our tree, **nodes 1, 4, 5 and 6 are leaves**. Nodes 0, 2 and 3 are decision nodes.

### 4.2 What does a leaf store?

A leaf remembers the **training students that ended up in it**:

| Leaf | Students | `value` [Fail, Pass] | Prediction |
|---|---|---|---|
| Node 1 | S1, S2, S3, S4 | [4, 0] | Fail |
| Node 4 | S9 | [1, 0] | Fail |
| Node 5 | S7 | [0, 1] | Pass |
| Node 6 | S5, S6, S8, S10 | [0, 4] | Pass |

From these counts the leaf produces:
- **The prediction:** the majority class.
- **The probability:** each class's share of the leaf (see [Section 10](#10-impure-leaves-and-probability)).

Notice that the leaves together hold **all 10 students exactly once** (4 + 1 + 1 + 4 = 10). Every training student ends up in exactly one leaf.

### 4.3 When does a node become a leaf?

A node stops splitting and becomes a leaf when **any** of these is true:

| Reason | Example | scikit-learn setting |
|---|---|---|
| **The node is pure** (Gini = 0 / Entropy = 0) | Node 1: all 4 students failed | Always applies |
| **Maximum depth reached** | With `max_depth=1`, node 2 must stop even though it is mixed | `max_depth` |
| **Too few students to split** | A node with 3 students when the minimum is 5 | `min_samples_split` |
| **A split would leave a child too small** | Each side must keep at least 2 students | `min_samples_leaf` |
| **No split improves impurity enough** | The best split only reduces Gini by 0.001 | `min_impurity_decrease` |
| **Too many leaves already** | Leaf budget used up | `max_leaf_nodes` |
| **No question can separate the students** | Two students with identical features but different results | Always applies |

### 4.4 Pure leaves vs impure leaves

| | Pure leaf | Impure leaf |
|---|---|---|
| Classes inside | Only one | More than one |
| Gini / Entropy | 0 | Greater than 0 |
| Probability | 0% or 100% | Between 0% and 100% |
| How it happens | Tree grows until it separates the classes | Tree stopped early (e.g. `max_depth`) |
| Example (our data) | Node 6: [0 Fail, 4 Pass] | Node 2 with `max_depth=1`: [1 Fail, 5 Pass] |

> **Pure leaves aren't always good.** Leaf 4 and leaf 5 each hold **one** student. A rule built on one student is very likely to be **overfitting**.

### 4.5 How a new student reaches a leaf

New student: **5 hours, assignments = No**

```
Node 0: study_hours <= 4.5 ?   5 <= 4.5 → False → go to Node 2
Node 2: assignments <= 0.5 ?   0 <= 0.5 → True  → go to Node 3
Node 3: study_hours <= 6.0 ?   5 <= 6.0 → True  → go to Node 4
Node 4: LEAF [1 Fail, 0 Pass]                    → FAIL
```

You can ask scikit-learn which leaf a student lands in with `model.apply()`:

```python
model.apply(new_student)   # array([4])
```

---

## 5. Gini Impurity

### 5.1 The formula

```
Gini = 1 − (p₁² + p₂² + ... + pₖ²)
```

For two classes (Pass and Fail):

```
Gini = 1 − (p_pass² + p_fail²)
```

where `p_pass` is the fraction of students who passed and `p_fail` the fraction who failed.

### 5.2 What it means in plain English

> **Gini = the chance that two students picked at random from the group have different results.**

- All students the same → you can never pick two different results → **Gini = 0**.
- Half Pass, half Fail → maximum chance of picking two different results → **Gini = 0.5**.

### 5.3 Step-by-step calculations

**Group A: 10 Pass, 0 Fail (pure)**

```
p_pass = 10/10 = 1.0      p_fail = 0/10 = 0.0
Gini = 1 − (1.0² + 0.0²)
     = 1 − (1 + 0)
     = 0
```

**Group B: 8 Pass, 2 Fail (mostly pure)**

```
p_pass = 8/10 = 0.8       p_fail = 2/10 = 0.2
Gini = 1 − (0.8² + 0.2²)
     = 1 − (0.64 + 0.04)
     = 1 − 0.68
     = 0.32
```

**Group C: 5 Pass, 5 Fail (perfectly mixed), our root node**

```
p_pass = 5/10 = 0.5       p_fail = 5/10 = 0.5
Gini = 1 − (0.5² + 0.5²)
     = 1 − (0.25 + 0.25)
     = 0.5
```

**Group D: 5 Pass, 1 Fail, our Node 2**

```
p_pass = 5/6 = 0.8333     p_fail = 1/6 = 0.1667
Gini = 1 − (0.8333² + 0.1667²)
     = 1 − (0.6944 + 0.0278)
     = 1 − 0.7222
     = 0.2778
```

### 5.4 Gini for every mix of 10 students

From Part 1 of the program:

| Pass | Fail | Gini | How mixed? |
|---|---|---|---|
| 10 | 0 | 0.0000 | Pure |
| 9 | 1 | 0.1800 | Almost pure |
| 8 | 2 | 0.3200 | |
| 7 | 3 | 0.4200 | |
| 6 | 4 | 0.4800 | |
| **5** | **5** | **0.5000** | **Most mixed** |
| 4 | 6 | 0.4800 | |
| 3 | 7 | 0.4200 | |
| 2 | 8 | 0.3200 | |
| 1 | 9 | 0.1800 | Almost pure |
| 0 | 10 | 0.0000 | Pure |

Notice the table is **symmetrical**: 8 Pass / 2 Fail is exactly as impure as 2 Pass / 8 Fail. Gini measures **how mixed** a group is, not **which class** is winning.

---

## 6. Entropy

### 6.1 The formula

```
Entropy = −(p₁·log₂(p₁) + p₂·log₂(p₂) + ... + pₖ·log₂(pₖ))
```

For two classes:

```
Entropy = −(p_pass · log₂(p_pass) + p_fail · log₂(p_fail))
```

### 6.2 What it means in plain English

Entropy comes from information theory. It measures **uncertainty** or **surprise**:

> **Entropy = on average, how many yes/no questions you would need to find out a random student's result.**

- All students passed → you already know the answer → **0 questions → Entropy = 0**.
- Half Pass, half Fail → you need exactly **1 yes/no question → Entropy = 1**.

### 6.3 A quick log₂ refresher

`log₂(x)` answers: "2 to what power gives x?"

| x | log₂(x) | Why |
|---|---|---|
| 1 | 0 | 2⁰ = 1 |
| 0.5 | −1 | 2⁻¹ = 0.5 |
| 0.8 | −0.3219 | |
| 0.2 | −2.3219 | |
| 5/6 ≈ 0.8333 | −0.2630 | |
| 1/6 ≈ 0.1667 | −2.5850 | |

For any fraction between 0 and 1, `log₂` is **negative**, which is why the formula starts with a **minus sign**: it makes Entropy positive.

> **Special rule:** `log₂(0)` is undefined, but in Entropy we treat `0 · log₂(0)` as **0**. A class with no students adds nothing to the uncertainty.

### 6.4 Step-by-step calculations

**Group A: 10 Pass, 0 Fail (pure)**

```
Entropy = −(1.0 · log₂(1.0) + 0)
        = −(1.0 · 0)
        = 0
```

**Group B: 8 Pass, 2 Fail**

```
Entropy = −(0.8 · log₂(0.8) + 0.2 · log₂(0.2))
        = −(0.8 · (−0.3219) + 0.2 · (−2.3219))
        = −(−0.2575 − 0.4644)
        = 0.7219
```

**Group C: 5 Pass, 5 Fail, our root node**

```
Entropy = −(0.5 · log₂(0.5) + 0.5 · log₂(0.5))
        = −(0.5 · (−1) + 0.5 · (−1))
        = −(−1)
        = 1
```

**Group D: 5 Pass, 1 Fail, our Node 2**

```
Entropy = −(5/6 · log₂(5/6) + 1/6 · log₂(1/6))
        = −(0.8333 · (−0.2630) + 0.1667 · (−2.5850))
        = −(−0.2192 − 0.4308)
        = 0.6500
```

### 6.5 Entropy for every mix of 10 students

| Pass | Fail | Entropy |
|---|---|---|
| 10 | 0 | 0.0000 |
| 9 | 1 | 0.4690 |
| 8 | 2 | 0.7219 |
| 7 | 3 | 0.8813 |
| 6 | 4 | 0.9710 |
| **5** | **5** | **1.0000** |
| 4 | 6 | 0.9710 |
| 3 | 7 | 0.8813 |
| 2 | 8 | 0.7219 |
| 1 | 9 | 0.4690 |
| 0 | 10 | 0.0000 |

---

## 7. Gini vs Entropy Side by Side

### 7.1 The same groups, both measures

| Pass | Fail | Gini | Entropy |
|---|---|---|---|
| 10 | 0 | 0.00 | 0.00 |
| 9 | 1 | 0.18 | 0.47 |
| 8 | 2 | 0.32 | 0.72 |
| 7 | 3 | 0.42 | 0.88 |
| 6 | 4 | 0.48 | 0.97 |
| 5 | 5 | 0.50 | 1.00 |

### 7.2 The shape of both curves

```
Impurity            ● Entropy   ○ Gini   ◉ both
1.0 ┤                    ●    ●    ●
    │               ●                   ●
0.8 ┤
    │          ●                             ●
0.6 ┤
    │     ●              ○    ○    ○              ●
0.4 ┤               ○                   ○
    │          ○                             ○
0.2 ┤     ○                                       ○
    │
0.0 ┤◉                                                 ◉
    └┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────► Pass out of 10
     0    1    2    3    4    5    6    7    8    9    10
```

Both curves:
- are **0 at the edges** (pure groups),
- **peak in the middle** (50/50 mix), and
- are **symmetrical**.

Entropy is simply on a bigger scale (0 to 1) than Gini (0 to 0.5) for two classes.

### 7.3 Comparison table

| | Gini Impurity | Entropy |
|---|---|---|
| Formula | `1 − Σ pᵢ²` | `−Σ pᵢ log₂ pᵢ` |
| Pure group | 0 | 0 |
| Maximum (2 classes) | 0.5 | 1.0 |
| Meaning | Chance two random picks differ | Average yes/no questions needed |
| Speed | Slightly faster (no logarithm) | Slightly slower |
| Reduction is called | Gini decrease / Gini gain | **Information Gain** |
| scikit-learn | `criterion="gini"` (default) | `criterion="entropy"` |
| Used by | CART algorithm (scikit-learn) | ID3, C4.5 algorithms |
| In practice | Usually gives the same tree as Entropy | Usually gives the same tree as Gini |

On our dataset, both criteria build **exactly the same tree** (compare Parts 2 and 3 of the program output).

---

## 8. Using Gini and Entropy to Choose a Split

Measuring one group is only half the story. To pick a question, the tree compares the impurity **before** the split with the impurity **after** it.

### 8.1 Weighted impurity

After a split there are two groups of different sizes, so each group's impurity is **weighted by its share of the students**:

```
Weighted impurity = (n_left / n) × impurity(left) + (n_right / n) × impurity(right)

Gain = impurity(parent) − weighted impurity(children)
```

**The tree picks the question with the largest gain.**

### 8.2 Candidate 1: `study_hours <= 4.5`

| Group | Students | Count | Gini | Entropy |
|---|---|---|---|---|
| Parent | all 10 | 5 Pass, 5 Fail | 0.5000 | 1.0000 |
| Left (≤ 4.5) | S1–S4 | 0 Pass, 4 Fail | 0.0000 | 0.0000 |
| Right (> 4.5) | S5–S10 | 5 Pass, 1 Fail | 0.2778 | 0.6500 |

**With Gini**
```
Weighted Gini = (4/10)(0) + (6/10)(0.2778) = 0.1667
Gini gain     = 0.5000 − 0.1667 = 0.3333
```

**With Entropy**
```
Weighted Entropy = (4/10)(0) + (6/10)(0.6500) = 0.3900
Information Gain = 1.0000 − 0.3900 = 0.6100
```

### 8.3 Candidate 2: `assignments <= 0.5` (No vs Yes)

| Group | Students | Count | Gini | Entropy |
|---|---|---|---|---|
| Left (No) | S1, S2, S4, S7, S9 | 1 Pass, 4 Fail | 0.3200 | 0.7219 |
| Right (Yes) | S3, S5, S6, S8, S10 | 4 Pass, 1 Fail | 0.3200 | 0.7219 |

**With Gini**
```
Weighted Gini = (5/10)(0.32) + (5/10)(0.32) = 0.3200
Gini gain     = 0.5000 − 0.3200 = 0.1800
```

**With Entropy**
```
Weighted Entropy = (5/10)(0.7219) + (5/10)(0.7219) = 0.7219
Information Gain = 1.0000 − 0.7219 = 0.2781
```

### 8.4 The decision

| Question | Gini gain | Information Gain | Winner |
|---|---|---|---|
| `study_hours <= 4.5` | **0.3333** | **0.6100** | ✅ |
| `assignments <= 0.5` | 0.1800 | 0.2781 | |

**Both measures agree:** `study_hours <= 4.5` separates the students better, so it becomes the **root question**. Its left side is pure, so it immediately becomes **leaf node 1**.

### 8.5 Why weighting matters

Without weighting, a split that cuts off **one** student into a pure group could look excellent even though the other 9 stay mixed. Weighting by size makes sure the **big** group's impurity counts more.

---

## 9. Every Node in Our Tree

Parts 2 and 3 of the program print every node. `Impurity` is scikit-learn's value; `Check` is our own formula. **They match exactly.**

### Gini tree

```text
Node  Type      Rule                   Samples   [Fail, Pass]  Impurity   Check
0     Decision  study_hours <= 4.5          10         [5, 5]    0.5000  0.5000
1     Leaf      -                            4         [4, 0]    0.0000  0.0000
2     Decision  assignments <= 0.5           6         [1, 5]    0.2778  0.2778
3     Decision  study_hours <= 6.0           2         [1, 1]    0.5000  0.5000
4     Leaf      -                            1         [1, 0]    0.0000  0.0000
5     Leaf      -                            1         [0, 1]    0.0000  0.0000
6     Leaf      -                            4         [0, 4]    0.0000  0.0000
```

### Entropy tree

```text
Node  Type      Rule                   Samples   [Fail, Pass]  Impurity   Check
0     Decision  study_hours <= 4.5          10         [5, 5]    1.0000  1.0000
1     Leaf      -                            4         [4, 0]    0.0000  0.0000
2     Decision  assignments <= 0.5           6         [1, 5]    0.6500  0.6500
3     Decision  study_hours <= 6.0           2         [1, 1]    1.0000  1.0000
4     Leaf      -                            1         [1, 0]    0.0000  0.0000
5     Leaf      -                            1         [0, 1]    0.0000  0.0000
6     Leaf      -                            4         [0, 4]    0.0000  0.0000
```

### What to notice

1. **Impurity falls as you go down the tree:** 0.5 → 0.2778 → 0 (Gini). Each question makes the groups cleaner.
2. **Every leaf here has impurity 0.** With no depth limit, the tree keeps splitting until every leaf is pure.
3. **Node 3 is back up to 0.5** because it holds just two students with different results (S9 Fail, S7 Pass). Impurity can rise in a *small* child as long as the *weighted* total falls.
4. **Same tree, different numbers:** Gini and Entropy give the same questions, but different impurity scales.

---

## 10. Impure Leaves and Probability

### 10.1 Stopping early creates impure leaves

Part 4 of the program limits the tree to **one question** (`max_depth=1`):

```text
Node  Type      Rule                   Samples   [Fail, Pass]  Impurity   Check
0     Decision  study_hours <= 4.5          10         [5, 5]    0.5000  0.5000
1     Leaf      -                            4         [4, 0]    0.0000  0.0000
2     Leaf      -                            6         [1, 5]    0.2778  0.2778
```

```
              [Node 0] study_hours <= 4.5 ?
                 /                  \
     [Node 1] LEAF                [Node 2] LEAF  ← impure (Gini = 0.2778)
     [4 Fail, 0 Pass]             [1 Fail, 5 Pass]
     → FAIL (100%)                → PASS (83.3%)
```

Node 2 is still mixed, but it **has to stop** because the depth limit has been reached. It becomes an **impure leaf**.

### 10.2 How a leaf turns into a probability

```
P(class) = number of training students of that class in the leaf
           ─────────────────────────────────────────────────────
                   total training students in the leaf
```

For leaf 2 `[1 Fail, 5 Pass]`:

```
P(Fail) = 1 / 6 = 0.167
P(Pass) = 5 / 6 = 0.833     → Prediction: PASS (the majority)
```

### 10.3 Same student, different trees

Part 5 of the program predicts for a new student with **5 hours, assignments = No**:

```text
Part 5 (Full tree): new student (5 h, No) lands in leaf node 4
  predict_proba [Fail, Pass]: [1. 0.]
  prediction: Fail

Part 5 (max_depth=1): new student (5 h, No) lands in leaf node 2
  predict_proba [Fail, Pass]: [0.167 0.833]
  prediction: Pass
```

| Tree | Leaf reached | Leaf contents | P(Pass) | Prediction |
|---|---|---|---|---|
| Full tree | Node 4 | [1 Fail, 0 Pass], **only S9** | 0.000 | Fail |
| `max_depth=1` | Node 2 | [1 Fail, 5 Pass] | 0.833 | Pass |

The full tree says "Fail, 100% sure" based on **one** similar student. The shallow tree says "Pass, 83% likely" based on **six**. Neither is automatically right, but this shows how **leaf size** controls how confident, and how reliable, a prediction is.

### 10.4 The link between leaf impurity and probability

| Leaf impurity | Leaf probabilities | Meaning |
|---|---|---|
| 0 (pure) | 0% / 100% | The model is completely sure |
| Low (e.g. Gini 0.18) | e.g. 90% / 10% | Fairly sure |
| High (Gini 0.5 / Entropy 1) | 50% / 50% | A coin flip |

---

## 11. More Than Two Classes

The formulas work for any number of classes; only the **maximum** changes.

| Number of classes (k) | Max Gini = 1 − 1/k | Max Entropy = log₂(k) |
|---|---|---|
| 2 (Pass/Fail) | 0.500 | 1.000 |
| 3 (A/B/C grades) | 0.667 | 1.585 |
| 4 | 0.750 | 2.000 |
| 10 | 0.900 | 3.322 |

**Example:** 3 grades, equally split (1/3 each)

```
Gini    = 1 − (1/3² + 1/3² + 1/3²) = 1 − 3/9 = 0.667
Entropy = −3 × (1/3 · log₂(1/3)) = log₂(3) = 1.585
```

So "Entropy is between 0 and 1" is only true for **two** classes.

---

## 12. Common Mistakes

| Mistake | Correct idea |
|---|---|
| "Gini 0.5 is good because it's in the middle." | 0.5 is the **worst** (most mixed) for two classes. **Lower is better.** |
| "Gini tells you which class wins." | It only measures **how mixed** a group is. 8P/2F and 2P/8F have the same Gini. |
| "Comparing children's impurity without weighting." | Always use the **weighted** average by group size. |
| "A pure leaf means a reliable prediction." | A pure leaf with **1 student** is likely overfitting. |
| "Entropy is always between 0 and 1." | Only for two classes; the maximum is log₂(k). |
| "Gini and Entropy give very different trees." | They usually agree; the choice rarely matters much. |
| "Forgetting `0 · log₂(0) = 0`." | An empty class adds nothing to Entropy. |
| "Mixing up the order in `value` / `predict_proba`." | The order is `model.classes_`, alphabetical here: `['Fail', 'Pass']`. |

---

## 13. Interview Questions

**Q1. What is a leaf node?**
A terminal node with no question and no children. It holds the training samples that reached it and gives the final prediction.

**Q2. When does a node become a leaf?**
When it is pure, or when a stopping rule applies: `max_depth`, `min_samples_split`, `min_samples_leaf`, `min_impurity_decrease`, `max_leaf_nodes`, or when no split is possible.

**Q3. How does a leaf produce a prediction and a probability?**
The prediction is the majority class in the leaf. The probability of each class is its count divided by the leaf's total samples.

**Q4. What is Gini impurity?**
`1 − Σ pᵢ²`: the probability that two randomly chosen samples from the node belong to different classes. 0 is pure; 0.5 is the maximum for two classes.

**Q5. What is Entropy?**
`−Σ pᵢ log₂ pᵢ`: a measure of uncertainty. 0 is pure; 1 is the maximum for two classes (log₂ k for k classes).

**Q6. What is Information Gain?**
Parent entropy minus the weighted entropy of the children. The tree chooses the split with the highest Information Gain.

**Q7. Why do we weight child impurities?**
So a large, mixed child counts more than a tiny, pure one. Otherwise splits that peel off a single sample would look too good.

**Q8. Gini or Entropy: which is better?**
Neither consistently. They usually produce near-identical trees. Gini is the scikit-learn default and slightly faster because it avoids logarithms.

**Q9. Can a leaf have non-zero impurity?**
Yes, when the tree is stopped early. Such leaves give probabilities between 0 and 1.

**Q10. Why can too many pure leaves be a problem?**
Pure leaves with very few samples usually mean the tree has memorised the training data (overfitting).

---

## 14. Cheat Sheet

```
LEAF NODE
  • No question, no children → gives the answer
  • Prediction  = majority class in the leaf
  • Probability = class count / total in the leaf
  • Created when the node is pure OR a stop rule is hit

GINI IMPURITY                         ENTROPY
  Gini = 1 − Σ pᵢ²                      Entropy = −Σ pᵢ log₂ pᵢ
  Pure = 0                              Pure = 0
  Max (2 classes) = 0.5                 Max (2 classes) = 1.0
  "Chance two random picks differ"      "Avg. yes/no questions needed"

CHOOSING A SPLIT
  Weighted = (nL/n)·I(left) + (nR/n)·I(right)
  Gain     = I(parent) − Weighted
  → Pick the question with the LARGEST gain
```

| Our dataset | Gini | Entropy |
|---|---|---|
| Root (5 Pass, 5 Fail) | 0.5000 | 1.0000 |
| Best split | `study_hours <= 4.5` | `study_hours <= 4.5` |
| Weighted after split | 0.1667 | 0.3900 |
| Gain | 0.3333 | 0.6100 |
| Left leaf (0 Pass, 4 Fail) | 0 | 0 |

**Gini and Entropy decide which question to ask. Leaf nodes are where the questions stop and the answer is given.**
