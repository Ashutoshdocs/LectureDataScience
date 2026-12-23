# Scikit-learn from Zero: Learn, Split, Predict, Save, Deploy

A complete beginner course in one file. You start with "What is Machine Learning?" and finish with your own model answering requests through a web API.

One example runs through the whole course: **predicting a student's marks from study hours.**

> Expected outputs were produced by running the code on Python 3.13 and scikit-learn 1.9.1. On another version, the last decimals may differ slightly.

---

## Learning path

Follow this order. Each part uses the one before it.

| Part | Topic | After this you can |
|---:|---|---|
| 1 | [What is Machine Learning?](#part-1-what-is-machine-learning) | Explain ML in simple words |
| 2 | [Setup](#part-2-setup) | Run Python with scikit-learn |
| 3 | [Understand data](#part-3-understand-data) | Tell features from target, `X` from `y` |
| 4 | [Your first model](#part-4-your-first-model) | Use `fit()` and `predict()` |
| 5 | [Train/test split](#part-5-traintest-split) | Test a model honestly |
| 6 | [Measure error with MAE](#part-6-measure-error-with-mae) | Say how wrong a model is |
| 7 | [**random_state in depth**](#part-7-random_state-in-depth) | Explain what changes when its value changes |
| 8 | [Types of ML and the toolbox](#part-8-types-of-ml-and-the-toolbox) | Choose the right kind of model |
| 9 | [Pandas, NumPy and data cleaning](#part-9-pandas-numpy-and-data-cleaning) | Prepare real data |
| 10 | [Complete project](#part-10-complete-project) | Train with 5 features from a CSV |
| 11 | [Save and load models](#part-11-save-and-load-models) | Reuse a model without retraining |
| 12 | [Model versioning](#part-12-model-versioning) | Keep old and new models safely |
| 13 | [Deploy with Flask](#part-13-deploy-with-flask) | Get predictions through an API |
| 14 | [Where to deploy](#part-14-where-to-deploy) | Know what Docker and Azure are for |
| 15 | [Common errors](#part-15-common-errors) | Fix the usual problems |
| 16 | [Assignments](#part-16-assignments) | Practise everything |
| 17 | [Quick revision](#part-17-quick-revision) | Revise before an interview or exam |

---

# Part 1: What is Machine Learning?

Imagine you run a school. You have records of previous students:

| Student | Study hours | Attendance | Final marks |
|---|---:|---:|---:|
| A | 2 | 50% | 35 |
| B | 4 | 65% | 50 |
| C | 6 | 80% | 70 |
| D | 8 | 90% | 88 |
| E | 10 | 95% | 95 |

A new student studies 7 hours. What marks might they get?

You would look at the old records, notice that more study usually goes with more marks, and guess something between 70 and 88. **Machine Learning is a computer doing the same thing: learning a pattern from examples, then using it on new cases.**

| Normal programming | Machine Learning |
|---|---|
| You write the rules | You give examples |
| Rules + data → answer | Data + answers → rules (the model) |

**Scikit-learn** is a Python library with ready-made ML tools. You install it as `scikit-learn` but import it as `sklearn`.

---

# Part 2: Setup

**1. Check Python**

```bash
python3 --version
```

On Windows, use `python --version`. If Python is missing, install it from https://www.python.org/downloads/.

**2. Create the project folders**

```bash
mkdir student-marks-prediction
cd student-marks-prediction
mkdir basics data models src
```

**3. Create a virtual environment**

This keeps each project's libraries separate, so two projects can use different versions.

```bash
python3 -m venv .venv
```

**4. Activate it** (repeat this every time you open a new terminal)

| System | Command |
|---|---|
| Linux / macOS | `source .venv/bin/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Windows Git Bash | `source .venv/Scripts/activate` |

**5. Install the libraries**

Create `requirements.txt`:

```text
scikit-learn
pandas
numpy
joblib
flask
```

```bash
pip install -r requirements.txt
```

**6. Check that it works**

```bash
python -c "import sklearn; print(sklearn.__version__)"
```

A version number means you are ready.

> **Important:** run every command in this course from the `student-marks-prediction` folder. Otherwise paths such as `models/...` will not be found.

---

# Part 3: Understand data

| Name | Age | Study hours | Marks |
|---|---:|---:|---:|
| Rahul | 20 | 3 | 45 |
| Amit | 21 | 5 | 60 |
| Priya | 20 | 7 | 78 |
| Neha | 22 | 9 | 90 |

| Word | Meaning | Here |
|---|---|---|
| Row | One example | Rahul's full record |
| Column | One type of information | Study hours |
| **Feature** | Information given to the model | Age, study hours |
| **Target** | What we want to predict | Marks |

In code, features are called `X` and the target is called `y`:

```python
X = [[20, 3], [21, 5], [20, 7], [22, 9]]   # one inner list per student
y = [45, 60, 78, 90]                       # one answer per student
```

**Why does `X` have double brackets?** It is a table with rows and columns. Even with one feature, each student is still a row: `[[3], [5], [7]]`.

**Why does `y` have single brackets?** There is only one answer per student.

---

# Part 4: Your first model

Create `basics/first_model.py`:

```python
from sklearn.linear_model import LinearRegression

X = [[2], [4], [6], [8], [10]]     # study hours
y = [20, 40, 60, 80, 100]          # marks

model = LinearRegression()         # 1. create an empty model
model.fit(X, y)                    # 2. teach it with examples
prediction = model.predict([[5]])  # 3. ask about a new student

print("Predicted Marks:", prediction)
```

```bash
python basics/first_model.py
```

```text
Predicted Marks: [50.]
```

The model never saw 5 hours, but it answered 50. It learned the pattern.

### Why is `X` a 2D list?

Look at the code again. `X` has double brackets, but `y` has single brackets:

```python
X = [[2], [4], [6], [8], [10]]     # 2D: a table
y = [20, 40, 60, 80, 100]          # 1D: a simple list
```

**Scikit-learn always reads `X` as a table: rows are students, columns are features.** A table has two directions, so it needs a 2D list.

```text
             study_hours
Student 1        2          ←  [2]
Student 2        4          ←  [4]
Student 3        6          ←  [6]
Student 4        8          ←  [8]
Student 5       10          ←  [10]

5 rows, 1 column → shape (5, 1)
```

- The **outer** brackets hold all the students.
- Each **inner** bracket is one student's features.

**But there is only one feature. Why not write `[2, 4, 6, 8, 10]`?**

Because that list is unclear. It could mean either of these:

| Possible meaning | Correct 2D form | Shape |
|---|---|---|
| 5 students, 1 feature each | `[[2], [4], [6], [8], [10]]` | (5, 1) |
| 1 student, 5 features | `[[2, 4, 6, 8, 10]]` | (1, 5) |

Scikit-learn does not guess. The inner brackets tell it exactly what you mean.

**The same form works when you add features.** Each inner list just gets longer:

```python
X = [[2], [4], [6]]                # study hours
X = [[2, 50], [4, 65], [6, 80]]    # study hours, attendance
```

**Why is `y` 1D?** Each student has only one answer, so a simple list is enough. The first answer belongs to the first row of `X`, the second to the second row, and so on.

**Why `predict([[5]])` and not `predict([5])`?** `predict()` needs the same table form as `fit()`. `[[5]]` means "one student, with one feature: 5 hours". For three students, write `[[5], [7], [9]]`.

### See it yourself

Create `basics/why_2d.py`:

```python
import numpy as np
from sklearn.linear_model import LinearRegression

X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

print("Shape of X:", np.array(X).shape)    # (students, features)
print("Shape of y:", np.array(y).shape)    # (students,)

model = LinearRegression().fit(X, y)
print("One student:   ", model.predict([[5]]))
print("Three students:", model.predict([[5], [7], [9]]))

try:
    model.predict([5])                     # wrong: 1D
except ValueError as error:
    print("Error:", str(error).splitlines()[0])

# If your data is a 1D list, turn it into one column
hours = np.array([2, 4, 6, 8, 10])
print("After reshape: ", hours.reshape(-1, 1).shape)
```

```bash
python basics/why_2d.py
```

```text
Shape of X: (5, 1)
Shape of y: (5,)
One student:    [50.]
Three students: [50. 70. 90.]
Error: Expected 2D array, got 1D array instead:
After reshape:  (5, 1)
```

In `reshape(-1, 1)`, the `1` means one column and the `-1` means "work out the number of rows for me".

> **Remember:** `X` is a table, so use `[[ ]]`. `y` is a list of answers, so use `[ ]`.

### What did it learn?

Linear regression finds the best straight line through the data:

```text
marks = slope × study_hours + intercept
```

- **Slope:** how many marks each extra hour adds.
- **Intercept:** the predicted marks at zero hours.

Here the slope is 10 and the intercept is 0, so 5 hours gives 10 × 5 + 0 = 50.

**A trained linear regression model is really just these learned numbers.** Remember this. It explains what changes in Part 7 and what gets saved in Part 11.

---

# Part 5: Train/test split

### Why split the data?

If a teacher gives students the exact exam questions in advance, high marks prove nothing. In the same way, testing a model on data it learned from gives a misleading score.

So we divide the data:

- **Training data** teaches the model.
- **Testing data** is hidden, then used to check it.

```text
             10 students
                  |
          train_test_split()
          |                |
     8 for training   2 for testing
          |                |
     model.fit()           |
          |                |
     trained model → model.predict(X_test)
                           |
                  compare with y_test
```

### Code

Create `basics/split_demo.py`:

```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11]]
y = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,      # 20% for testing
    random_state=42     # same split every time (see Part 7)
)

print("Training inputs: ", X_train)
print("Training answers:", y_train)
print("Testing inputs:  ", X_test)
print("Testing answers: ", y_test)

model = LinearRegression()
model.fit(X_train, y_train)
print("Predicted:       ", model.predict(X_test))
```

```bash
python basics/split_demo.py
```

```text
Training inputs:  [[7], [2], [9], [4], [11], [6], [5], [8]]
Training answers: [70, 20, 90, 40, 110, 60, 50, 80]
Testing inputs:   [[10], [3]]
Testing answers:  [100, 30]
Predicted:        [100.  30.]
```

The rows were **shuffled** before splitting, but each student's hours stayed with the right marks.

### The four outputs

| Variable | Contains | Used in |
|---|---|---|
| `X_train` | Hours for learning | `fit()` |
| `y_train` | Marks for learning | `fit()` |
| `X_test` | Hours kept hidden | `predict()` |
| `y_test` | True marks for the hidden students | Checking |

The order is always `X_train, X_test, y_train, y_test`. Mixing it up is a very common mistake.

### test_size

| Value | Testing | Training | With 10 students |
|---:|---:|---:|---|
| 0.1 | 10% | 90% | 1 test, 9 train |
| 0.2 | 20% | 80% | 2 test, 8 train |
| 0.3 | 30% | 70% | 3 test, 7 train |

---

# Part 6: Measure error with MAE

**Mean Absolute Error (MAE)** is the average size of the mistakes, ignoring plus or minus.

| Student | Actual | Predicted | Mistake |
|---|---:|---:|---:|
| 1 | 80 | 75 | 5 |
| 2 | 60 | 65 | 5 |

MAE = (5 + 5) / 2 = **5 marks**. Lower is better, and 0 is perfect.

```python
from sklearn.metrics import mean_absolute_error

print(mean_absolute_error([80, 60], [75, 65]))   # 5.0
```

In Part 5, the MAE is practically 0 because every mark is exactly 10 × hours. Real students are not that neat, so Part 7 uses more realistic marks.

---

# Part 7: random_state in depth

This is the part most beginners find confusing, so we go slowly.

## 7.1 What is it?

Before splitting, `train_test_split()` shuffles the rows. `random_state` chooses **which shuffle** you get.

Think of a huge book of shuffled class lists. `random_state=42` means "open page 42". Page 42 always shows the same order. Page 10 shows a different one.

| You write | What happens |
|---|---|
| `random_state=42` every time | Same split on every run |
| `random_state=10` instead of 42 | Usually a different split, but the same one each time you use 10 |
| No `random_state` | Usually a different split on every run |

**The number has no size or quality.** 100 is not "more random" than 7, and 42 is not a magic number. It is only a label.

## 7.2 What changes when the value changes?

It is a chain reaction:

```text
random_state changes
      ↓
different students go into training and testing
      ↓
the model learns from different examples
      ↓
slope and intercept change
      ↓
predictions change
      ↓
MAE changes
```

| Changes | Does not change |
|---|---|
| Which students are in train and test | The original dataset |
| Slope and intercept | The algorithm |
| Predictions | The number of train and test rows |
| MAE | The real relationship between hours and marks |

## 7.3 The dataset

| Student | A | B | C | D | E | F | G | H |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Study hours | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| Marks | 40 | 45 | 52 | 62 | 68 | 75 | 85 | 92 |

With `test_size=0.25`, 6 students train the model and 2 test it.

## 7.4 Run the experiment

This is a shorter version of `random_state_demo.py`. It gives the same numbers.

Create `basics/random_state_short.py`:

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

X = [[2], [3], [4], [5], [6], [7], [8], [9]]
y = [40, 45, 52, 62, 68, 75, 85, 92]
names = ["A", "B", "C", "D", "E", "F", "G", "H"]

print("state  test    slope  intercept   MAE   marks at 6.5h")

for state in [10, 20, 42, 100, 7, 42]:     # 42 is here twice on purpose
    X_train, X_test, y_train, y_test, n_train, n_test = train_test_split(
        X, y, names, test_size=0.25, random_state=state
    )
    model = LinearRegression().fit(X_train, y_train)
    mae = mean_absolute_error(y_test, model.predict(X_test))
    new_student = model.predict([[6.5]])[0]

    print(f"{state:<6} {','.join(sorted(n_test)):<6} {model.coef_[0]:6.2f} "
          f"{model.intercept_:9.2f} {mae:7.2f} {new_student:12.2f}")
```

```bash
python basics/random_state_short.py
```

```text
state  test    slope  intercept   MAE   marks at 6.5h
10     C,D      7.56     23.41    1.22        72.54
20     F,H      7.64     23.00    0.86        72.68
42     B,F      7.59     23.49    1.44        72.82
100    B,E      7.54     23.68    1.11        72.69
7      C,F      7.60     23.53    1.83        72.93
42     B,F      7.59     23.49    1.44        72.82
```

## 7.5 Read the result

1. **Different value, different test students.** State 10 tests C and D. State 20 tests F and H.
2. **The model changes a little.** The slope moves between 7.54 and 7.64.
3. **The MAE changes a lot.** It goes from 0.86 to 1.83, more than double.
4. **The predictions hardly move.** For 6.5 hours, every model says about 72.5 to 72.9.
5. **Both runs of 42 are identical.** That is reproducibility.

Points 3 and 4 together are the main lesson. The models are nearly the same. The **score** moved mostly because the **exam questions** changed: some test students sit close to the line, others sit further away.

## 7.6 Check one MAE by hand

For `random_state=42`, the test students are B and F, and the line is `marks = 7.59 × hours + 23.49`.

| Student | Calculation | Predicted | Actual | Mistake |
|---|---|---:|---:|---:|
| B (3 h) | 7.59 × 3 + 23.49 | 46.26 | 45 | 1.26 |
| F (7 h) | 7.59 × 7 + 23.49 | 76.62 | 75 | 1.62 |

MAE = (1.26 + 1.62) / 2 = **1.44**, the same as the program.

## 7.7 How far can luck go?

There are only 28 ways to choose 2 test students out of 8. So we can try them all.

Create `basics/all_splits.py`:

```python
from itertools import combinations

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

X = [[2], [3], [4], [5], [6], [7], [8], [9]]
y = [40, 45, 52, 62, 68, 75, 85, 92]
names = "ABCDEFGH"

results = []
for test in combinations(range(8), 2):
    train = [i for i in range(8) if i not in test]
    model = LinearRegression().fit([X[i] for i in train], [y[i] for i in train])
    predictions = model.predict([X[i] for i in test])
    mae = mean_absolute_error([y[i] for i in test], predictions)
    results.append((mae, names[test[0]] + names[test[1]]))

results.sort()
print("Possible splits:", len(results))
print(f"Luckiest:   {results[0][1]}  MAE {results[0][0]:.2f}")
print(f"Unluckiest: {results[-1][1]}  MAE {results[-1][0]:.2f}")
print(f"Average MAE: {sum(r[0] for r in results) / len(results):.2f}")
```

```bash
python basics/all_splits.py
```

```text
Possible splits: 28
Luckiest:   EH  MAE 0.66
Unluckiest: AD  MAE 2.62
Average MAE: 1.47
```

Same data, same algorithm, yet the score can be anywhere from **0.66 to 2.62** depending only on the split.

This also shows that two different `random_state` values can sometimes give the **same** test students: there are many possible values but only 28 groups.

## 7.8 Does more data help?

Yes. Here we create artificial students, try 50 `random_state` values for each dataset size, and compare the lowest and highest MAE.

Create `basics/size_effect.py`:

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

print("students  lowest  highest   gap")

for n in [8, 80, 800, 8000]:
    rng = np.random.default_rng(0)
    X = rng.uniform(2, 9, (n, 1))
    y = 24 + 7.5 * X[:, 0] + rng.normal(0, 3, n)   # a line plus random noise

    scores = []
    for state in range(50):
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=state
        )
        model = LinearRegression().fit(X_train, y_train)
        scores.append(mean_absolute_error(y_test, model.predict(X_test)))

    low, high = min(scores), max(scores)
    print(f"{n:<9} {low:6.2f} {high:8.2f} {high - low:6.2f}")
```

```bash
python basics/size_effect.py
```

```text
students  lowest  highest   gap
8           0.78     4.13   3.35
80          1.67     3.35   1.68
800         2.08     2.56   0.48
8000        2.30     2.46   0.16
```

**With little data, `random_state` moves the score a lot. With plenty of data, it barely matters.**

## 7.9 The wrong way to use it

> "State 20 gave the lowest MAE, so I will use `random_state=20`."

**This is a mistake.** You did not find a better model. You found an easier exam. New students will not be easier to predict because of it.

The right way:

- Choose any integer **before** looking at results, and keep it.
- When comparing two algorithms, use the **same** `random_state` for both so they take the same exam.
- For a more trustworthy score, use cross-validation.

## 7.10 The better way: cross-validation

Cross-validation splits the data into several groups (folds). Each fold takes one turn as the test set, so **every student is tested once**. Then you average the scores.

Create `basics/cross_validation.py`:

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score

X = np.array([[2], [3], [4], [5], [6], [7], [8], [9]])
y = np.array([40, 45, 52, 62, 68, 75, 85, 92])

folds = KFold(n_splits=4, shuffle=True, random_state=42)
scores = -cross_val_score(
    LinearRegression(), X, y, cv=folds, scoring="neg_mean_absolute_error"
)

print("MAE of each fold:", scores.round(2))
print("Average MAE:", scores.mean().round(2))
```

```bash
python basics/cross_validation.py
```

```text
MAE of each fold: [1.44 1.5  1.47 1.47]
Average MAE: 1.47
```

The average, 1.47, matches the average of all 28 splits in 7.7, a much fairer summary than a lucky 0.66 or an unlucky 2.62.

(Scikit-learn returns the MAE as a negative number because its scoring tools treat "higher" as "better". The minus sign turns it back.)

## 7.11 random_state inside a model

Some algorithms use randomness while **learning**, so they have their own `random_state`.

| Tool | What `random_state` controls |
|---|---|
| `train_test_split` | Which rows go to train and test |
| `KFold(shuffle=True)` | Which rows go into each fold |
| `RandomForestRegressor` | Random choices made while building the trees |
| `KMeans` | Starting positions of the clusters |
| `LinearRegression` | Nothing. It has no `random_state` |

Create `basics/model_random_state.py`:

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

X = [[2], [3], [4], [5], [6], [7], [8], [9]]
y = [40, 45, 52, 62, 68, 75, 85, 92]

# The split is fixed. Only the model's own random_state changes.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

for state in [1, 2, 3, 1]:
    model = RandomForestRegressor(n_estimators=10, random_state=state)
    model.fit(X_train, y_train)
    print(f"model random_state={state} -> {model.predict([[6.5]])[0]:.1f} marks")
```

```bash
python basics/model_random_state.py
```

```text
model random_state=1 -> 66.2 marks
model random_state=2 -> 67.3 marks
model random_state=3 -> 68.0 marks
model random_state=1 -> 66.2 marks
```

The training data was identical, but the predictions still changed. For full reproducibility with such models, set `random_state` in **both** places.

## 7.12 Summary

- `random_state` picks the shuffle. It is a label, not a setting to tune.
- Same value, same data, same code and same library versions → same result.
- A different value can change the split, the learned numbers, the predictions and the score.
- A lower MAE from another value means an easier test, not a better model.
- The effect is large on small data and small on large data.

---

# Part 8: Types of ML and the toolbox

| Type | Question it answers | Examples | Algorithms |
|---|---|---|---|
| **Regression** | How much? | Marks, house price, temperature | Linear Regression, Decision Tree Regressor, Random Forest Regressor |
| **Classification** | Which category? | Spam or not, stay or leave | Logistic Regression, Decision Tree, Random Forest, K-Nearest Neighbors, SVM, Naive Bayes |
| **Clustering** | Which items are similar? | Customer groups | K-Means, DBSCAN, Hierarchical |

Regression and classification learn from known answers (**supervised**). Clustering has no answers to learn from (**unsupervised**).

> Despite its name, **Logistic Regression is for classification.**

### How each type is measured

| Regression | Meaning |
|---|---|
| MAE | Average size of the mistakes |
| MSE | Average squared mistake, so big mistakes count more |
| RMSE | Square root of MSE, back in the original unit |
| R² | How much better than always guessing the average; 1 is perfect |

| Classification | Meaning (spam example) |
|---|---|
| Accuracy | Share of all emails labelled correctly |
| Precision | Of emails marked spam, how many really were? |
| Recall | Of all real spam, how much was caught? |
| F1 score | One number that balances precision and recall |
| Confusion matrix | Table of correct and wrong predictions per class |

### Useful scikit-learn tools

Do not memorise these. Come back when you need one.

| Tool | Purpose |
|---|---|
| `train_test_split` | Divide data into train and test |
| `cross_val_score` | Score a model over several splits |
| `StandardScaler` | Put features on a similar scale |
| `SimpleImputer` | Fill missing values |
| `OneHotEncoder` | Turn feature categories into number columns |
| `LabelEncoder` | Turn **target** categories into numbers (not for features) |
| `GridSearchCV` | Try different model settings |
| `Pipeline` | Join preparation and model into one object |

---

# Part 9: Pandas, NumPy and data cleaning

**Pandas** works with tables. **NumPy** works with numbers.

Create `basics/pandas_numpy.py`:

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "study_hours": [2, 4, 6, 8],
    "attendance": [50, 60, 80, 90],
    "marks": [30, 45, 75, 90],
})

print(df.head())       # first rows
print(df.shape)        # (rows, columns)
print(df.describe())   # count, mean, min, max and more
df.info()              # column types and missing values

marks = np.array([50, 60, 70, 80, 90])
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
```

```bash
python basics/pandas_numpy.py
```

`df.tail()` shows the last rows and `df.columns` shows the column names.

### Real data is messy

Check for missing values, duplicate records, impossible values (attendance of 150%), text columns, and features on very different scales.

Create `basics/cleaning.py`:

```python
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

# Fill a missing value with the average: (4 + 6 + 8) / 3 = 6
hours = [[4], [6], [np.nan], [8]]
print(SimpleImputer(strategy="mean").fit_transform(hours))

# Turn text into number columns
df = pd.DataFrame({"gender": ["Male", "Female", "Male"]})
encoder = OneHotEncoder(sparse_output=False)
print(encoder.fit_transform(df))
print(encoder.get_feature_names_out())
```

```bash
python basics/cleaning.py
```

```text
[[4.]
 [6.]
 [6.]
 [8.]]
[[0. 1.]
 [1. 0.]
 [0. 1.]]
['gender_Female' 'gender_Male']
```

> **Golden rule:** split first, then call `fit` for cleaning tools on the **training data only**. If the test data helps compute the average, it is no longer truly hidden. This mistake is called **data leakage**. A `Pipeline` helps you avoid it.

---

# Part 10: Complete project

Now the model uses five features instead of one.

Create `data/students.csv`:

```csv
study_hours,attendance_percent,previous_marks,assignments_completed,sleep_hours,final_marks
2,50,35,3,5,40
3,55,40,4,6,45
4,60,45,5,6,52
5,65,55,6,7,62
6,70,60,7,7,68
7,75,65,8,8,75
8,80,75,9,8,85
9,90,85,10,8,92
```

Create `src/train.py`:

```python
import pickle

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

FEATURES = [
    "study_hours", "attendance_percent", "previous_marks",
    "assignments_completed", "sleep_hours",
]

df = pd.read_csv("data/students.csv")
X = df[FEATURES]
y = df["final_marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

error = mean_absolute_error(y_test, model.predict(X_test))
print(f"Mean Absolute Error: {error:.2f}")

with open("models/student_model.pkl", "wb") as file:
    pickle.dump(model, file)
print("Model saved successfully!")
```

Create `src/predict.py`:

```python
import pickle

import pandas as pd

with open("models/student_model.pkl", "rb") as file:
    model = pickle.load(file)

student = pd.DataFrame([{
    "study_hours": 7,
    "attendance_percent": 85,
    "previous_marks": 75,
    "assignments_completed": 9,
    "sleep_hours": 8,
}])

print(f"Predicted Final Marks: {model.predict(student)[0]:.2f}")
```

```bash
python src/train.py
python src/predict.py
```

```text
Mean Absolute Error: 0.83
Model saved successfully!
Predicted Final Marks: 78.25
```

**Do not trust this 0.83 too much.** The model learned 5 features from only 6 students and was tested on 2. Part 7 showed how much luck affects such a score. This dataset is for learning the steps, not for real predictions.

---

# Part 11: Save and load models

### Why save?

When a Python program ends, everything in its memory is gone, including the trained model. If training takes 30 minutes, you do not want to repeat it for every prediction.

| Teacher | Machine Learning |
|---|---|
| Studies old results | `model.fit()` |
| Writes the knowledge in a notebook | Save the model |
| Opens the notebook tomorrow | Load the model |
| Estimates a new student's marks | `model.predict()` |

```text
TRAINING (sometimes)              PREDICTION (many times)
data → fit() → save file    →     load file → predict() → marks
```

These can be two separate programs, as `train.py` and `predict.py` already are. The prediction program **does not need the training data**.

### Pickle

`pickle` comes with Python. You used it in Part 10:

```python
with open("models/student_model.pkl", "wb") as file:   # w = write, b = binary
    pickle.dump(model, file)

with open("models/student_model.pkl", "rb") as file:   # r = read, b = binary
    model = pickle.load(file)
```

It is binary because the file holds object data, not readable text.

### Joblib

Joblib is shorter to write and handles large number arrays well. Installing scikit-learn installs it too.

Create `basics/joblib_demo.py`:

```python
import joblib
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit([[2], [4], [6], [8], [10]], [20, 40, 60, 80, 100])
joblib.dump(model, "models/simple_model.joblib")

loaded = joblib.load("models/simple_model.joblib")   # no fit() needed
print(f"Predicted Marks: {loaded.predict([[7]])[0]:.1f}")
```

```bash
python basics/joblib_demo.py
```

```text
Predicted Marks: 70.0
```

| | Pickle | Joblib |
|---|---|---|
| Installation | Built into Python | External package |
| Usage | You open the file yourself | Give it a file name |
| Good for | General Python objects | Models with large arrays |

### Two safety rules

1. **Only load model files you trust.** Loading a pickle or joblib file can run harmful code hidden inside it.
2. **Load with the same scikit-learn version used for saving.** Other versions may warn, fail or behave differently. Run `pip freeze > requirements-lock.txt` to record exact versions.

---

# Part 12: Model versioning

You train a new model and overwrite the old file. Then the new one turns out worse, and the old one is gone. **Versioning means keeping every version, so you can go back (roll back).**

A bank might update its fraud model and suddenly get far too many false alerts. With versions, it can return to the previous model while it investigates.

Here version 1 learns from students A to E, and version 2 from all eight.

Create `src/train_versions.py`:

```python
import json
import shutil
from datetime import date

import joblib
import sklearn
from sklearn.linear_model import LinearRegression

hours = [[2], [3], [4], [5], [6], [7], [8], [9]]
marks = [40, 45, 52, 62, 68, 75, 85, 92]

for version, rows in [("v1", 5), ("v2", 8)]:
    model = LinearRegression().fit(hours[:rows], marks[:rows])
    joblib.dump(model, f"models/student_model_{version}.joblib")

    details = {
        "version": version,
        "trained_on": str(date.today()),
        "algorithm": "LinearRegression",
        "training_rows": rows,
        "sklearn_version": sklearn.__version__,
    }
    with open(f"models/student_model_{version}.json", "w") as file:
        json.dump(details, file, indent=2)

    print(f"{version}: trained on {rows} students, "
          f"predicts {model.predict([[7]])[0]:.2f} for 7 hours")

# Choose the version the application will use
shutil.copy("models/student_model_v2.joblib", "models/current_model.joblib")
print("current_model is now v2")
```

```bash
python src/train_versions.py
```

```text
v1: trained on 5 students, predicts 75.30 for 7 hours
v2: trained on 8 students, predicts 76.29 for 7 hours
current_model is now v2
```

To roll back, copy `student_model_v1.joblib` over `current_model.joblib` and restart the application.

**Compare versions fairly.** If v1 has an MAE of 8, v2 has 5 and v3 has 3, then v3 looks best, but only if all three were tested on the **same** data that **none** of them trained on. Otherwise you are comparing different exams, as in Part 7.

It is also useful to record the dataset version, Python version and evaluation results. Larger teams use tools such as MLflow, Azure Machine Learning or Weights & Biases.

---

# Part 13: Deploy with Flask

A school principal will not open a terminal and run Python. **Deployment means making the model available to other people and programs.**

An **API** is a way for two programs to talk. Think of a restaurant: you give the waiter an order, the kitchen prepares it, and the waiter brings the food. You never enter the kitchen.

```text
Website → sends study hours → Flask API → model.predict()
Website ← receives marks    ← Flask API ←
```

Create `src/app.py`:

```python
import joblib
from flask import Flask, jsonify, request

app = Flask(__name__)
model = joblib.load("models/current_model.joblib")   # load once, at startup


@app.route("/")
def home():
    return "Student Marks Prediction API is Running!"


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    hours = data.get("study_hours") if isinstance(data, dict) else None

    # Check the input before using it
    if isinstance(hours, bool) or not isinstance(hours, (int, float)):
        return jsonify({"error": "study_hours must be a number"}), 400
    if not 0 <= hours <= 12:
        return jsonify({"error": "study_hours must be between 0 and 12"}), 400

    marks = float(model.predict([[hours]])[0])
    marks = max(0.0, min(100.0, marks))              # keep marks within 0-100

    return jsonify({"study_hours": hours, "predicted_marks": round(marks, 2)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
```

Run `src/train_versions.py` first so that `current_model.joblib` exists. Then start the API:

```bash
python src/app.py
```

Open http://127.0.0.1:5000 in a browser. You should see `Student Marks Prediction API is Running!`

### Ask for a prediction

Keep the app running and open a **second** terminal.

Linux, macOS or Git Bash:

```bash
curl -X POST http://127.0.0.1:5000/predict -H "Content-Type: application/json" -d '{"study_hours": 7}'
```

Windows PowerShell:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/predict -ContentType "application/json" -Body '{"study_hours": 7}'
```

The API returns:

```json
{"predicted_marks":76.29,"study_hours":7}
```

Press `Ctrl + C` in the first terminal to stop the app.

### Why check the input?

- Without a check, a request that forgets `study_hours` crashes with a 500 error.
- The simple Part 4 model would predict **200 marks** for 20 hours. It continues its straight line forever and does not know that marks stop at 100. Be careful with inputs outside the range the model learned from.

> This is a demo on your own computer. A real service also needs security, login where appropriate, monitoring, and a production web server instead of Flask's built-in one.

---

# Part 14: Where to deploy

| Option | In simple words |
|---|---|
| Local Python program | Predictions on your own computer |
| Flask / FastAPI | Other programs can ask for predictions |
| Docker | Packs the app and its libraries so it runs the same elsewhere |
| Azure VM | A rented computer that you manage |
| Azure App Service | Hosts your web app while Azure manages the servers |
| Azure Machine Learning | Manages training, models, deployment and monitoring |

**Docker** solves "it works on my laptop but not on yours":

```text
Model + app + libraries → Docker image → container → users call the API
```

**A possible Azure path:**

```text
Train → save model → upload app and model → App Service or VM → users call the API
```

---

# Part 15: Common errors

| Error | Usual cause | Fix |
|---|---|---|
| `No module named 'sklearn'` | Environment not active, or library missing | Activate `.venv`, then `pip install scikit-learn` |
| `Expected 2D array, got 1D array instead` | Wrote `predict([5])` | Write `predict([[5]])` |
| `Found input variables with inconsistent numbers of samples` | `X` and `y` have different lengths | Give one answer per row |
| `This LinearRegression instance is not fitted yet` | `predict()` before `fit()` | Call `fit()` or load a trained model |
| `FileNotFoundError: models/...` | Wrong folder, or model not trained yet | Go to the project folder and train first |
| `X has 1 features, but LinearRegression is expecting 5 features` | Input does not match training | Send the same features, in the same order |
| `InconsistentVersionWarning` | Saved with another scikit-learn version | Install the original version or retrain |
| Results change on every run | No `random_state` | Set a fixed integer |

---

# Part 16: Assignments

1. **First model.** Train on the Part 4 data and predict marks for 9 hours. Calculate the answer by hand first.
2. **Split.** Change `test_size` in `split_demo.py` to 0.3. How many students are now in each group?
3. **random_state.** Add the values 1, 2 and 3 to `random_state_short.py`. Record the test students and MAE for each. Do any two values pick the same students?
4. **No random_state.** Remove `random_state` from `split_demo.py` and run it three times. What do you notice?
5. **Calculate by hand.** Using the 7.6 method, check the MAE for `random_state=20`. Use slope 7.642857 and intercept 23.
6. **Save and load.** Train and save a model in one file. Load it in another and predict for 5 hours without calling `fit()`.
7. **Versioning.** Switch `current_model` back to v1, restart the API, and check that the prediction for 7 hours changes.
8. **Deployment.** Send the API 20 hours, then the text `"seven"`, then `{}`. Explain each response.

<details>
<summary>Answers</summary>

1. 90 marks (10 × 9 + 0).
2. 3 for testing and 7 for training.
3. Compare your lists of test students. A match is possible because only 28 pairs exist.
4. The groups usually change on each run.
5. F: 7.642857 × 7 + 23 = 76.50, mistake 1.50. H: 7.642857 × 9 + 23 = 91.79, mistake 0.21. MAE = (1.50 + 0.21) / 2 ≈ 0.86.
6. 50 marks with the Part 4 data.
7. It changes from 76.29 to 75.3.
8. All three return error 400: the first is outside 0 to 12, the second is not a number, and the third has no `study_hours`.

</details>

---

# Part 17: Quick revision

| Question | Answer |
|---|---|
| What are `X` and `y`? | Features (input) and target (answer) |
| What does `fit()` do? | Learns from examples |
| What does `predict()` do? | Answers for new data |
| Why split the data? | To test on data the model has not seen |
| What is MAE? | The average size of the mistakes |
| What does `random_state` do? | Fixes the shuffle so results can be repeated |
| Does `random_state=42` make a better model? | No, it is only a label |
| Why can the MAE change with `random_state`? | Different students are used to train and test |
| How do I get a more reliable score? | Cross-validation and more data |
| Why save a model? | To reuse it without retraining |
| Why version models? | To compare them and roll back |
| What is deployment? | Making the model available to users and programs |

### The whole course in one picture

```text
Collect data → Clean → Choose X and y → Split (random_state)
   → fit() → predict() → Check MAE → Save → Version → Deploy
```

### Final folder structure

```text
student-marks-prediction/
├── basics/              practice files from Parts 4 to 11
├── data/
│   └── students.csv
├── models/              saved models and their details
├── src/
│   ├── train.py
│   ├── predict.py
│   ├── train_versions.py
│   └── app.py
├── requirements.txt
└── README.md
```

**What to learn next:** pipelines, decision trees and random forests, classification metrics, then MLflow and Docker.
