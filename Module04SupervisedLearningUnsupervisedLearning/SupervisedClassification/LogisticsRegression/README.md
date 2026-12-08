# Logistic Regression: Student Pass/Fail Predictor

A beginner-friendly project that explains how **Logistic Regression** works. It uses a small dataset to predict whether a student will **Pass** or **Fail** from the number of hours they studied, and also reports **how likely** that outcome is.

> **One-line definition:** Logistic Regression predicts the probability that a data point belongs to a class by passing a weighted sum of its features through the sigmoid function, then picks the class using a threshold (usually 0.5).

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Prerequisites](#3-prerequisites)
4. [Setup](#4-setup)
5. [Execution](#5-execution)
   - [5.1 Program 1: The model learns b0 and b1](#51-program-1-the-model-learns-b0-and-b1-no-values-given)
   - [5.2 Program 2: You give b0, b1 and x yourself](#52-program-2-you-give-b0-b1-and-x-yourself)
   - [5.3 Bonus: Your own b0 and b1 inside scikit-learn](#53-bonus-put-your-own-b0-and-b1-inside-a-scikit-learn-model)
   - [5.4 What about fit_intercept=False?](#54-what-about-fit_interceptfalse)
6. [Execution Flow (Step by Step)](#6-execution-flow-step-by-step)
7. [Worked Example: The Math by Hand](#7-worked-example-the-math-by-hand)
8. [Code Walkthrough](#8-code-walkthrough)
9. [Key Concepts](#9-key-concepts)
10. [Evaluating the Model](#10-evaluating-the-model)
11. [Experiments to Try](#11-experiments-to-try)
12. [Troubleshooting](#12-troubleshooting)
13. [Interview Questions](#13-interview-questions)
14. [Next Steps](#14-next-steps)

---

## 1. Project Overview

| Item | Details |
|---|---|
| Algorithm | Logistic Regression |
| Learning type | Supervised (learns from labeled data) |
| Task | Binary classification (Pass / Fail) |
| Input feature | `study_hours` |
| Output label | `result` |
| Output type | A probability (0 to 1), turned into a class |
| Library | scikit-learn (`LogisticRegression`) |
| Default threshold | 0.5 |

### The intuition

A teacher has watched hundreds of students. Asked about a new student who studied 5.5 hours, they don't just say "Pass". They say, "**about a 70% chance** of passing." Then they make a call: above 50% means Pass.

Logistic Regression does the same thing:
1. Compute a **score** from the input (more study hours → higher score).
2. Squash the score into a **probability** between 0 and 1.
3. Compare it with a **threshold** to decide the class.

### Don't let the name fool you

Despite the word *regression*, Logistic Regression is a **classification** algorithm. The name comes from the fact that, internally, it fits a linear (regression-style) equation, and then converts that equation's output into a probability with the *logistic* (sigmoid) function.

---

## 2. Project Structure

```
logistic-regression-student-predictor/
├── README.md                  # This documentation
├── requirements.txt           # Python dependencies
├── program1_model_learns.py   # Program 1: model learns b0 and b1 from data
├── program2_manual_values.py  # Program 2: you give b0, b1 and x yourself
└── program3_sklearn_manual.py # Bonus: your own b0 and b1 inside a scikit-learn model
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
mkdir logistic-regression-student-predictor
cd logistic-regression-student-predictor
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

The equation behind every Logistic Regression prediction has three values:

```
z = b0 + b1 × x
```

| Symbol | Name | Meaning | Who sets it? |
|---|---|---|---|
| `b0` | Intercept | The starting value of the equation | The model learns it (Program 1), **or** you set it (Program 2) |
| `b1` | Coefficient | How strongly study hours affect the prediction | The model learns it (Program 1), **or** you set it (Program 2) |
| `x` | Input feature | The new student's study hours | Always you (it is the data you give) |

This section has **two programs**, so you can see both sides:

| Program | File | Who controls b0 and b1? | Uses training data? |
|---|---|---|---|
| **Program 1:** Model learns the values | `program1_model_learns.py` | The algorithm (`model.fit`) | Yes |
| **Program 2:** You give the values | `program2_manual_values.py` | You | No |

> **Teaching tip:** run Program 2 first. Let students change b0, b1 and x by hand and watch the probability move. Then run Program 1 to show that `model.fit()` finds b0 and b1 automatically from historical data. That is exactly **what Machine Learning is learning**.

---

### 5.1 Program 1: The model learns b0 and b1 (no values given)

Here you give **only the data**. `model.fit()` finds b0 and b1 using **Maximum Likelihood Estimation**: it picks the values that make the real Pass/Fail results most likely.

#### Create `program1_model_learns.py`

```python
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
```

> **Why is the data a bit messy?** Student D studied 4 hours and passed, while Student E studied 5 hours and failed. Real data is rarely perfectly clean. Logistic Regression handles this overlap by giving **probabilities** instead of hard rules.

#### Run it

```bash
python program1_model_learns.py
```

#### Expected output

```text
Coefficient (b1)       : 0.8678
Intercept (b0)         : -3.9054
Mathematical score (z) : 0.8677
Sigmoid by hand        : 0.7043

Classes                : ['Fail' 'Pass']
Fail probability       : 0.2957
Pass probability       : 0.7043

Final prediction       : Pass
```

#### What the output tells you

1. **The model learned** `b0 = −3.9054` and `b1 = 0.8678`. You never typed these numbers.
2. **The sigmoid by hand matches `predict_proba` exactly** (0.7043). This proves `predict_proba` is just `1 / (1 + e^(−z))`.
3. **`predict_proba` returns two numbers**, in the order of `model.classes_`:

   | Class | Probability |
   |---|---|
   | Fail | 0.2957 (29.57%) |
   | Pass | 0.7043 (70.43%) |

4. **`predict` applies the 0.5 threshold:** 0.7043 ≥ 0.5 → **Pass**.

> **Logistic Regression does not count Pass and Fail students.** It calculates a score (z) and converts that score into a probability between 0 and 1.

> **Important:** the 70.4% is the model's *estimate*, not a guarantee. With only eight training examples, treat it as illustrative rather than a reliable real-world probability.

---

### 5.2 Program 2: You give b0, b1 and x yourself

Here there is **no training data and no `fit()`**. You type in b0, b1 and x, and the program does exactly what the model does internally.

#### Create `program2_manual_values.py`

```python
import math

# You choose all three values yourself (no training data, no fit)
b0 = -3.0      # Intercept
b1 = 0.8       # Coefficient
x = 5.5        # Study hours of the new student

threshold = 0.5

# Step 1: Mathematical score
z = b0 + b1 * x

# Step 2: Sigmoid converts the score into a probability
pass_probability = 1 / (1 + math.exp(-z))
fail_probability = 1 - pass_probability

# Step 3: Threshold converts the probability into a class
prediction = "Pass" if pass_probability >= threshold else "Fail"

print("Intercept (b0)         :", b0)
print("Coefficient (b1)       :", b1)
print("Study hours (x)        :", x)
print("Mathematical score (z) :", round(z, 4))
print("Pass probability       :", round(pass_probability, 4))
print("Fail probability       :", round(fail_probability, 4))
print("Final prediction       :", prediction)
```

#### Run it

```bash
python program2_manual_values.py
```

#### Expected output

```text
Intercept (b0)         : -3.0
Coefficient (b1)       : 0.8
Study hours (x)        : 5.5
Mathematical score (z) : 1.4
Pass probability       : 0.8022
Fail probability       : 0.1978
Final prediction       : Pass
```

#### The calculation by hand

```
z = b0 + b1 × x = −3.0 + 0.8 × 5.5 = −3.0 + 4.4 = 1.4
P = 1 / (1 + e^(−1.4)) = 1 / (1 + 0.2466) = 0.8022
0.8022 ≥ 0.5  →  PASS
```

#### Try changing the values

Edit `b0`, `b1` or `x` in the program and run it again. Each row below changes **one** value from the starting point (b0 = −3, b1 = 0.8, x = 5.5):

| Change | b0 | b1 | x | z | P(Pass) | Prediction |
|---|---|---|---|---|---|---|
| Starting point | −3 | 0.8 | 5.5 | 1.40 | 0.802 | Pass |
| **Lower b0** | −5 | 0.8 | 5.5 | −0.60 | 0.354 | Fail |
| **Higher b0** | −1 | 0.8 | 5.5 | 3.40 | 0.968 | Pass |
| **Smaller b1** | −3 | 0.3 | 5.5 | −1.35 | 0.206 | Fail |
| **Larger b1** | −3 | 1.5 | 5.5 | 5.25 | 0.995 | Pass |
| **Negative b1** | −3 | −0.8 | 5.5 | −7.40 | 0.001 | Fail |
| **Fewer hours** | −3 | 0.8 | 2 | −1.40 | 0.198 | Fail |
| **Exactly at boundary** | −3 | 0.8 | 3.75 | 0.00 | 0.500 | Pass (≥ 0.5) |
| **More hours** | −3 | 0.8 | 8 | 3.40 | 0.968 | Pass |
| Model's learned values | −3.9054 | 0.8678 | 5.5 | 0.87 | 0.704 | Pass |

#### What each value controls

| Value | Effect when you change it |
|---|---|
| **b0 (Intercept)** | Shifts the S-curve **left or right**. A lower b0 means a student needs more hours before the probability crosses 0.5. The boundary is at `x = −b0 / b1`. |
| **b1 (Coefficient)** | Controls **how steep** the S-curve is (how strongly study hours matter) and its **direction**. Positive b1: more hours → higher P(Pass). Negative b1: more hours → lower P(Pass). |
| **x (Study hours)** | Changes **which student** is being evaluated. The curve stays the same; you just read a different point on it. |

---

### 5.3 Bonus: Put your own b0 and b1 inside a scikit-learn model

You can also give a scikit-learn model your own values **without calling `fit()`**, and then use `predict_proba` and `predict` as usual. This is useful for showing that the model is nothing more than b0, b1 and the sigmoid.

Create `program3_sklearn_manual.py`:

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Create a model WITHOUT calling fit(), then plug in your own b0 and b1
model = LogisticRegression()
model.classes_ = np.array(["Fail", "Pass"])
model.coef_ = np.array([[0.8]])        # b1
model.intercept_ = np.array([-3.0])    # b0
model.n_features_in_ = 1
model.feature_names_in_ = np.array(["study_hours"], dtype=object)

new_student = pd.DataFrame({"study_hours": [5.5]})

print("Probabilities [Fail, Pass]:", model.predict_proba(new_student)[0].round(4))
print("Final prediction          :", model.predict(new_student)[0])
```

Output (identical to Program 2):

```text
Probabilities [Fail, Pass]: [0.1978 0.8022]
Final prediction          : Pass
```

> This sets scikit-learn's internal attributes by hand. It is fine for teaching and experiments, but in real projects always let `fit()` learn the values.

### 5.4 What about `fit_intercept=False`?

scikit-learn has one built-in option that affects b0:

```python
model = LogisticRegression(fit_intercept=False)
model.fit(X, y)
```

This **forces b0 to 0**. It does **not** let you choose any other value. On our data:

| Setting | b0 | b1 | P(Pass) at 5.5 h | P(Pass) at 1 h |
|---|---|---|---|---|
| `LogisticRegression()` | −3.9054 | 0.8678 | 0.704 | 0.046 |
| `LogisticRegression(fit_intercept=False)` | 0 | 0.1441 | 0.688 | **0.536** |

Without an intercept, the curve is forced through 50% at 0 hours, so the model wrongly predicts that a student who studied only 1 hour is more likely to pass. This shows why b0 matters.

### 5.5 Summary: who controls what

| Approach | Who controls b0 and b1? | Program |
|---|---|---|
| Normal Logistic Regression | The Machine Learning algorithm (`fit`) | Program 1 |
| Manual mathematical experiment | You | Program 2 |
| Manual values inside scikit-learn | You | Program 3 (bonus) |
| `fit_intercept=False` | The algorithm learns b1; b0 is forced to 0 | Section 5.4 |

> **Key idea:** the sigmoid converts a mathematical score into a probability, and the threshold converts that probability into a class label.

---

## 6. Execution Flow (Step by Step)

### High-level flow

```
┌───────────────────────────────┐
│ 1. Historical data            │  Students with known results
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 2. Split X and y              │  X = study_hours, y = result
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 3. Create model               │  LogisticRegression()
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 4. fit(X, y)                  │  Learns intercept b0 and coefficient b1
│                               │  by minimizing log loss
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 5. New data point             │  New student: study_hours = 5.5
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 6. Linear score               │  z = b0 + b1·x = 0.868
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 7. Sigmoid                    │  p = 1 / (1 + e^(−z)) = 0.704
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 8. Apply threshold            │  0.704 ≥ 0.5 ?
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│ 9. Final prediction           │  PASS
└───────────────────────────────┘
```

### Mermaid diagram (renders on GitHub)

```mermaid
flowchart TD
    A[Historical training data] --> B[Separate X features and y labels]
    B --> C["Create LogisticRegression()"]
    C --> D["model.fit(X, y): learn b0 and b1 by minimizing log loss"]
    D --> E[New student: study_hours = 5.5]
    E --> F["Linear score: z = b0 + b1·x"]
    F --> G["Sigmoid: p = 1 / (1 + e^-z)"]
    G --> H{"p ≥ 0.5 ?"}
    H -->|Yes, p = 0.704| I[Prediction: PASS]
    H -->|No| J[Prediction: FAIL]
```

### What happens in each phase

| Phase | Code | What happens inside |
|---|---|---|
| Data preparation | `pd.DataFrame(data)` | Builds a table of 8 students and their results |
| Feature/label split | `X = df[["study_hours"]]`, `y = df["result"]` | `X` is a 2D table of inputs; `y` is a 1D list of answers |
| Model creation | `LogisticRegression()` | Sets up the model with default settings; nothing is learned yet |
| Training | `model.fit(X, y)` | Searches for the `b0` and `b1` that make the predicted probabilities match the real results as closely as possible |
| Probability | `model.predict_proba(new_student)` | Computes `z = b0 + b1·x`, then `sigmoid(z)` |
| Prediction | `model.predict(new_student)` | Returns the class whose probability is higher (the same as a 0.5 threshold for two classes) |

### KNN vs Logistic Regression: where the work happens

| | KNN | Logistic Regression |
|---|---|---|
| During `fit()` | Just stores the data (lazy learner) | Learns an equation (`b0` and `b1`) (eager learner) |
| During `predict()` | Compares with every stored point | Plugs the input into the equation, which is very fast |
| Needs training data at prediction time? | Yes | No, only `b0` and `b1` |

---

## 7. Worked Example: The Math by Hand

### Training data

| Student | Study hours | Result |
|---|---|---|
| A | 1 | Fail |
| B | 2 | Fail |
| C | 3 | Fail |
| D | 4 | Pass |
| E | 5 | Fail |
| F | 6 | Pass |
| G | 7 | Pass |
| H | 8 | Pass |

**New student:** study hours = **5.5**, result = **?**

### Step 1: The learned equation

After training, the model has learned:

```
b1 (coefficient) = 0.8678
b0 (intercept)   = −3.9054
```

### Step 2: Compute the linear score (z)

```
z = b0 + b1 × x
  = −3.9054 + 0.8678 × 5.5
  = −3.9054 + 4.7729
  = 0.8675
```

`z` can be any number from −∞ to +∞. It is **not** a probability yet.

### Step 3: Convert the score to a probability with the sigmoid

```
p = 1 / (1 + e^(−z))
  = 1 / (1 + e^(−0.8675))
  = 1 / (1 + 0.420)
  = 1 / 1.420
  = 0.704
```

### Step 4: Apply the threshold

```
p = 0.704  ≥  0.5   →   PASS
```

**Prediction: PASS (70.4% probability)**

> **Why 0.8675 here but 0.8677 in Program 1?** This hand calculation uses b0 and b1 rounded to 4 decimal places. Program 1 uses the full-precision values. The tiny difference does not change the probability (≈ 0.704) or the prediction.

### The full probability table

The same steps, applied to every number of study hours:

| Study hours | z = −3.9054 + 0.8678·x | P(Pass) | Prediction |
|---|---|---|---|
| 1 | −3.038 | 0.046 | Fail |
| 2 | −2.170 | 0.103 | Fail |
| 3 | −1.302 | 0.214 | Fail |
| 4 | −0.434 | 0.393 | Fail |
| **4.5** | **0.000** | **0.500** | **Decision boundary** |
| 5 | 0.434 | 0.607 | Pass |
| **5.5** | **0.868** | **0.704** | **Pass** (our new student) |
| 6 | 1.302 | 0.786 | Pass |
| 7 | 2.169 | 0.897 | Pass |
| 8 | 3.037 | 0.954 | Pass |

Notice how the probability rises smoothly in an **S-shape**: slowly at first, quickly around 4.5 hours, then levelling off near 1.

```
P(Pass)
 1.0 ┤                                    ●──●
     │                               ●
 0.75┤                          ●
     │                     ●
 0.5 ┼ ─ ─ ─ ─ ─ ─ ─ ─ ─ ◆ ─ ─ ─ ─ ─ ─ ─ ─ ─   threshold
     │               ●
 0.25┤          ●
     │     ●
 0.0 ┤●──●
     └──┬───┬───┬───┬───┬───┬───┬───┬──► study hours
        1   2   3   4  4.5  5   6   7   8
```

---

## 8. Code Walkthrough

| Python code | Meaning |
|---|---|
| `import pandas as pd` | Library for working with tables (DataFrames) |
| `from sklearn.linear_model import LogisticRegression` | Imports the Logistic Regression classifier |
| `pd.DataFrame(data)` | Turns the dictionary into a table |
| `X = df[["study_hours"]]` | Input features. Double brackets keep it 2D, which scikit-learn requires |
| `y = df["result"]` | Target labels to predict |
| `LogisticRegression()` | Creates the model with default settings |
| `model.fit(X, y)` | Learns the intercept `b0` and coefficient `b1` |
| `model.predict(new_student)` | Returns the predicted class (`"Pass"` or `"Fail"`) |
| `model.predict_proba(new_student)` | Returns the probability of **each** class, e.g. `[[0.296, 0.704]]` |
| `model.classes_` | The order of classes in `predict_proba` (sorted alphabetically: `['Fail', 'Pass']`) |
| `probability[0][1]` | First student, second class, i.e. P(Pass) |
| `model.coef_` | Learned coefficients (b1), one per feature |
| `model.intercept_` | Learned intercept (b0) |

### Useful `LogisticRegression` parameters

| Parameter | Default | Description |
|---|---|---|
| `C` | `1.0` | Inverse of regularization strength. **Smaller C = stronger regularization** (simpler model) |
| `penalty` | `"l2"` | Type of regularization: `"l2"`, `"l1"`, `"elasticnet"`, or `None` |
| `solver` | `"lbfgs"` | Optimization algorithm. `"liblinear"` and `"saga"` support `"l1"` |
| `max_iter` | `100` | Maximum training iterations. Increase it if you see a convergence warning |
| `class_weight` | `None` | Set to `"balanced"` when one class is much rarer than the other |
| `random_state` | `None` | Seed for solvers that use randomness, for reproducible results |

---

## 9. Key Concepts

### 9.1 Why not just use Linear Regression?

Linear Regression draws a straight line. For a Pass/Fail problem, that line:
- produces values **below 0 and above 1**, which cannot be probabilities, and
- is pulled around by extreme points.

Logistic Regression keeps the straight-line score but **bends it into an S-curve** that always stays between 0 and 1.

| | Linear Regression | Logistic Regression |
|---|---|---|
| Predicts | A continuous number | A probability → a class |
| Output range | −∞ to +∞ | 0 to 1 |
| Shape | Straight line | S-curve (sigmoid) |
| Loss function | Mean Squared Error | Log Loss (Binary Cross-Entropy) |
| Example | House price | Spam or Not Spam |

### 9.2 The sigmoid function

```
σ(z) = 1 / (1 + e^(−z))
```

| z | σ(z) | Meaning |
|---|---|---|
| Large negative (e.g. −5) | ≈ 0.007 | Almost certainly class 0 (Fail) |
| −1 | 0.269 | Leaning class 0 |
| 0 | **0.5** | Completely unsure |
| +1 | 0.731 | Leaning class 1 |
| Large positive (e.g. +5) | ≈ 0.993 | Almost certainly class 1 (Pass) |

### 9.3 The decision boundary

The model is exactly 50/50 when `z = 0`:

```
b0 + b1·x = 0   →   x = −b0 / b1 = 3.9054 / 0.8678 ≈ 4.5 hours
```

- Fewer than 4.5 hours → Fail
- More than 4.5 hours → Pass

With two features, the boundary is a **straight line**; with three, it is a **plane**. Logistic Regression always draws a *linear* boundary.

### 9.4 Interpreting the weight: odds and log-odds

Logistic Regression is linear in the **log-odds**:

```
log( p / (1 − p) ) = b0 + b1·x
```

- **Odds** = p / (1 − p). For p = 0.704, odds ≈ 2.38, meaning "2.38 to 1 in favour of passing".
- **Odds ratio** = e^b1 = e^0.8678 ≈ **2.38**.

**Plain-English reading:** each extra hour of study **multiplies the odds of passing by about 2.38**.

| Sign of weight | Meaning |
|---|---|
| Positive `b1` | Feature increases the chance of class 1 |
| Negative `b1` | Feature decreases the chance of class 1 |
| `b1` near 0 | Feature has little effect |

This interpretability is one of the main reasons Logistic Regression is popular in healthcare, finance and other fields where decisions must be explained.

### 9.5 How training works: log loss and gradient descent

Training searches for the `b0` and `b1` that minimize (this is Maximum Likelihood Estimation, written as a loss) **Log Loss** (Binary Cross-Entropy):

```
Loss = −(1/n) Σ [ y·log(p) + (1 − y)·log(1 − p) ]
```

| Actual | Predicted p | Loss for this point |
|---|---|---|
| Pass (1) | 0.95 | Small (confident and correct) |
| Pass (1) | 0.50 | Medium (unsure) |
| Pass (1) | 0.05 | **Very large** (confident and wrong) |

Log loss punishes **confident wrong answers** heavily. An optimizer (such as gradient descent or `lbfgs`) repeatedly nudges `b0` and `b1` in the direction that lowers the loss until it stops improving.

```
Start with b0, b1  →  predict p  →  compute loss  →  adjust b0, b1  →  repeat until converged
```

### 9.6 Regularization (the `C` parameter)

Regularization stops weights from becoming too large, which reduces overfitting.

| `C` value | Regularization | Learned `b1` (this dataset) | Effect |
|---|---|---|---|
| 0.01 | Very strong | 0.063 | Curve almost flat; every student is close to 50% |
| 1.0 (default) | Moderate | 0.868 | Balanced |
| 100 | Very weak | 1.273 | Steeper curve; more confident predictions |

### 9.7 Changing the threshold

The 0.5 threshold is only a default. You can move it to match the cost of mistakes:

```python
p_pass = model.predict_proba(new_student)[0][1]   # 0.704

threshold = 0.75
print("Pass" if p_pass >= threshold else "Fail")   # Fail
```

| Situation | Threshold | Why |
|---|---|---|
| Cancer screening (missing a case is costly) | Lower (e.g. 0.3) | Catch more positive cases |
| Spam filter (losing a real email is costly) | Higher (e.g. 0.8) | Only flag when very sure |

### 9.8 Multi-class Logistic Regression

Logistic Regression also handles more than two classes, using the **softmax** function (multinomial) automatically:

```python
df3 = pd.DataFrame({
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 9],
    "grade": ["C", "C", "C", "B", "B", "B", "A", "A", "A"]
})
mc = LogisticRegression().fit(df3[["study_hours"]], df3["grade"])

student = pd.DataFrame({"study_hours": [5]})
print(mc.classes_)                       # ['A' 'B' 'C']
print(mc.predict(student)[0])            # B
print(mc.predict_proba(student)[0].round(3))   # [0.147 0.706 0.147]
```

### 9.9 Advantages and limitations

| Advantages | Limitations |
|---|---|
| Fast to train and predict | Only draws linear decision boundaries |
| Outputs real probabilities | Struggles with complex, non-linear patterns |
| Easy to interpret (odds ratios) | Sensitive to outliers and highly correlated features |
| Works well with many features | Benefits from feature scaling |
| Low risk of overfitting with regularization | Needs feature engineering for curved boundaries |

---

## 10. Evaluating the Model

Accuracy alone can hide problems, so classification models are usually checked with several metrics.

```python
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

y_pred = model.predict(X)

print("Accuracy:", accuracy_score(y, y_pred))
print(confusion_matrix(y, y_pred, labels=["Fail", "Pass"]))
print(classification_report(y, y_pred))
```

Output on the training data:

```text
Accuracy: 0.75
[[3 1]
 [1 3]]
              precision    recall  f1-score   support

        Fail       0.75      0.75      0.75         4
        Pass       0.75      0.75      0.75         4

    accuracy                           0.75         8
```

### Reading the confusion matrix

|  | Predicted Fail | Predicted Pass |
|---|---|---|
| **Actually Fail** | 3 (True Negatives) | 1 (False Positive: Student E) |
| **Actually Pass** | 1 (False Negative: Student D) | 3 (True Positives) |

The model gets 6 of 8 right. The two mistakes are the "messy" students D and E, who sit on the wrong side of the 4.5-hour boundary.

| Metric | Formula | Question it answers |
|---|---|---|
| Accuracy | (TP + TN) / total | How often is the model right overall? |
| Precision | TP / (TP + FP) | When it predicts Pass, how often is it right? |
| Recall | TP / (TP + FN) | Of all real passes, how many did it find? |
| F1-score | 2·P·R / (P + R) | A balance of precision and recall |
| ROC-AUC | Area under the ROC curve | How well does it rank positives above negatives across all thresholds? |

> These numbers are on the **training data**, so they are optimistic. Always evaluate on a separate test set (see [Next Steps](#14-next-steps)).

---

## 11. Experiments to Try

### Experiment 1: Predict for several students

```python
for hours in [2, 4, 4.5, 5, 7]:
    student = pd.DataFrame({"study_hours": [hours]})
    p = model.predict_proba(student)[0][1]
    print(f"{hours} hours → P(Pass) = {p:.3f} → {model.predict(student)[0]}")
```

### Experiment 2: Change the regularization strength

```python
for C in [0.01, 1, 100]:
    m = LogisticRegression(C=C).fit(X, y)
    print(f"C = {C}: b1 = {m.coef_[0][0]:.3f}, "
          f"P(Pass | 5.5h) = {m.predict_proba(new_student)[0][1]:.3f}")
```

### Experiment 3: Change the threshold

Try thresholds of 0.3, 0.5 and 0.75 and see which students change from Pass to Fail.

### Experiment 4: Add a second feature (with scaling)

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df2 = pd.DataFrame({
    "study_hours":    [1, 2, 3, 4, 5, 6, 7, 8],
    "attendance_pct": [40, 50, 55, 70, 60, 80, 85, 95],
    "result": ["Fail", "Fail", "Fail", "Pass", "Fail", "Pass", "Pass", "Pass"]
})
X2 = df2[["study_hours", "attendance_pct"]]
y2 = df2["result"]

pipe = make_pipeline(StandardScaler(), LogisticRegression()).fit(X2, y2)

student = pd.DataFrame({"study_hours": [5], "attendance_pct": [75]})
print(pipe.predict(student)[0])                  # Pass
print(pipe.predict_proba(student)[0].round(3))   # [0.341 0.659]
```

> Scaling puts both features on a similar range so regularization treats them fairly and the solver converges faster.

### Experiment 5: Plot the S-curve

```bash
pip install matplotlib
```

```python
import numpy as np
import matplotlib.pyplot as plt

hours = np.linspace(0, 9, 200)
probs = model.predict_proba(pd.DataFrame({"study_hours": hours}))[:, 1]

plt.plot(hours, probs, label="P(Pass)")
plt.scatter(df["study_hours"], (df["result"] == "Pass").astype(int),
            color="red", label="Actual results")
plt.axhline(0.5, linestyle="--", color="gray", label="Threshold")
plt.xlabel("Study hours")
plt.ylabel("Probability of passing")
plt.legend()
plt.show()
```

---

## 12. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'sklearn'` | scikit-learn not installed, or the venv is not active | Activate the venv, then `pip install scikit-learn` |
| `ModuleNotFoundError: No module named 'pandas'` | pandas not installed | `pip install pandas` |
| `'python' is not recognized...` | Python not on PATH | Use `python3` or `py`, or reinstall Python with "Add to PATH" checked |
| `ValueError: Expected 2D array, got 1D array` | Used `df["study_hours"]` instead of `df[["study_hours"]]` | Use double brackets for `X` |
| `ConvergenceWarning: lbfgs failed to converge` | Features not scaled, or too few iterations | Use `StandardScaler`, or set `max_iter=1000` |
| `ValueError: This solver needs samples of at least 2 classes` | `y` contains only one class | Make sure the data has both Pass and Fail |
| `UserWarning: X does not have valid feature names` | Predicting with a plain list such as `[[5.5]]` | Predict with a DataFrame that has the same column names as `X` |
| Not sure which column of `predict_proba` is Pass | Classes are sorted alphabetically | Check `model.classes_` |
| `venv\Scripts\activate` blocked on PowerShell | Script execution policy | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

---

## 13. Interview Questions

**Q1. What is Logistic Regression?**
A supervised classification algorithm that models the probability of a class by applying the sigmoid function to a linear combination of the features.

**Q2. Why is it called "regression" if it does classification?**
Because it fits a linear equation internally (regression on the log-odds). The sigmoid then turns that output into a probability, and a threshold turns the probability into a class.

**Q3. What is the sigmoid function, and why is it used?**
`σ(z) = 1 / (1 + e^(−z))`. It maps any real number to the range 0–1, so the output can be read as a probability.

**Q4. Which loss function does Logistic Regression use?**
Log Loss (Binary Cross-Entropy). Mean Squared Error is not used because, combined with the sigmoid, it gives a non-convex loss that is hard to optimize.

**Q5. What is the decision boundary?**
The set of points where the predicted probability is exactly 0.5 (where `z = 0`). For Logistic Regression it is always linear: a point, line, plane or hyperplane.

**Q6. How do you interpret a coefficient?**
`e^b1` is the odds ratio: a one-unit increase in the feature multiplies the odds of the positive class by `e^b1`, holding other features constant.

**Q7. Can Logistic Regression handle more than two classes?**
Yes, with multinomial (softmax) regression or with one-vs-rest. scikit-learn handles this automatically.

**Q8. What is regularization in Logistic Regression?**
A penalty on large weights that reduces overfitting. L2 (Ridge) shrinks weights; L1 (Lasso) can shrink some to exactly zero, acting as feature selection. In scikit-learn, smaller `C` means stronger regularization.

**Q9. Is feature scaling required?**
Not strictly, but it is recommended. It helps the solver converge and makes regularization treat all features fairly.

**Q10. Can we control b0 and b1?**
Normally the algorithm learns them during `fit()` using Maximum Likelihood Estimation. You can set them yourself in a manual calculation (or by assigning `coef_` and `intercept_`) for experiments. `fit_intercept=False` only forces b0 to 0; scikit-learn has no setting for choosing an arbitrary b0 or b1.

**Q11. How do you handle imbalanced classes?**
Use `class_weight="balanced"`, adjust the threshold, resample the data, and judge the model with precision, recall, F1 or ROC-AUC rather than accuracy alone.

---

## 14. Next Steps

1. **Train-test split:** evaluate on data the model has not seen.
2. **Feature scaling:** use `StandardScaler` in a pipeline.
3. **Tune `C`:** use `GridSearchCV` with cross-validation.
4. **ROC curve and AUC:** compare models across all thresholds.
5. **Real dataset:** load a CSV with `pd.read_csv()` and apply the full workflow.

```python
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

# df = pd.read_csv("students.csv")
# X = df.drop(columns="result"); y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
grid = GridSearchCV(pipe, {"logisticregression__C": [0.01, 0.1, 1, 10, 100]}, cv=5)
grid.fit(X_train, y_train)

print("Best C:", grid.best_params_)
print(classification_report(y_test, grid.predict(X_test)))
print("ROC-AUC:", roc_auc_score(y_test, grid.predict_proba(X_test)[:, 1]))
```

> This snippet needs a larger dataset (dozens of rows or more). The 8-row example is too small for a 5-fold cross-validation.

---

## Summary

```
Historical data → Training → Learn b0 and b1 (Maximum Likelihood) → New data point
      → z = b0 + b1·x → p = sigmoid(z) → p ≥ threshold? → Prediction
```

| Step | For our new student (5.5 hours) |
|---|---|
| Linear score | z = −3.9054 + 0.8678 × 5.5 = 0.868 |
| Sigmoid | p = 0.704 |
| Threshold | 0.704 ≥ 0.5 |
| Prediction | **PASS** |

**Logistic Regression = "Draw a straight line, bend it into an S-curve, and read off the probability."**
