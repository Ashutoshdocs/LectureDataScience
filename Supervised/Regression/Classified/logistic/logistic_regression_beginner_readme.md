# Logistic Regression: Predicting Whether a Student Will Pass

A beginner-friendly, line-by-line teaching guide.

## 1. What are we building?

Imagine a teacher wants to estimate whether a student will **PASS** or **FAIL** based on the number of hours the student studied.

We give the computer examples of students:

- How many hours did the student study?
- Did the student pass? `1` means PASS and `0` means FAIL.

The computer studies these examples and learns a pattern. Later, we can enter the study hours of a new student and ask the model for the estimated chance of passing.

This is a **binary classification** problem because there are only two possible classes:

| Value | Meaning |
|---|---|
| `0` | FAIL |
| `1` | PASS |

We use **Logistic Regression**. Despite having the word *Regression* in its name, it is commonly used for classification. It estimates a probability between 0 and 1, then uses a threshold (normally 0.5) to choose a class.

> Teaching analogy: Give the model examples like a teacher giving practice questions. The model looks for a relationship between study hours and pass/fail outcomes. Then it takes a test using examples it did not train on.

---

## 2. Install the required libraries

Run this in a terminal:

```bash
python -m pip install numpy matplotlib scikit-learn
```

What each library is for:

| Library | Simple explanation |
|---|---|
| NumPy | Stores and works with numerical data |
| Matplotlib | Draws the graph |
| scikit-learn | Provides the machine-learning model and evaluation tools |

Save the Python program as `logistic_regression_demo.py`.

---

## 3. Import the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
```

Let's understand each line.

### `import numpy as np`

NumPy helps us store and work with numbers efficiently.

We use it to store the study hours and pass/fail answers as arrays. `np` is simply a short nickname, so we can write `np.array()` instead of `numpy.array()`.

### `import matplotlib.pyplot as plt`

Matplotlib is used to draw charts and graphs.

`pyplot` gives us plotting functions. We call it `plt` to make the commands shorter.

### `from sklearn.linear_model import LogisticRegression`

This imports the Logistic Regression algorithm.

Think of this as bringing the learning method into our program. We will create a model from this class and train it using our student examples.

### `from sklearn.model_selection import train_test_split`

This imports a helper that divides our data into two groups:

- **Training data:** examples the model learns from.
- **Testing data:** examples kept aside to check how well the model learned.

### `from sklearn.metrics import accuracy_score, confusion_matrix`

These functions help us evaluate the model.

- `accuracy_score` calculates the proportion of correct predictions.
- `confusion_matrix` shows which pass/fail predictions were correct and which were incorrect.

---

## 4. STEP 1 — Create the student data

```python
hours = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0,
                  5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0])

passed = np.array([0, 0, 0, 0, 0, 0, 0, 1, 0, 0,
                   1, 0, 1, 1, 1, 1, 1, 1, 1, 1])
```

We have 20 student examples.

### The `hours` array

This contains the number of hours each student studied.

For example:

- Student 1 studied 0.5 hours.
- Student 2 studied 1 hour.
- Student 3 studied 1.5 hours.
- The last student studied 10 hours.

### The `passed` array

This contains the actual result for each student.

- `0` means the student failed.
- `1` means the student passed.

**Important: the values at matching positions belong to the same student.**

| Student | Hours studied | Actual result |
|---:|---:|---|
| 1 | 0.5 | FAIL (0) |
| 2 | 1.0 | FAIL (0) |
| 3 | 1.5 | FAIL (0) |
| 4 | 2.0 | FAIL (0) |
| 5 | 2.5 | FAIL (0) |
| 6 | 3.0 | FAIL (0) |
| 7 | 3.5 | FAIL (0) |
| 8 | 4.0 | PASS (1) |
| 9 | 4.5 | FAIL (0) |
| 10 | 5.0 | FAIL (0) |
| 11 | 5.5 | PASS (1) |
| 12 | 6.0 | FAIL (0) |
| 13 | 6.5 | PASS (1) |
| 14 | 7.0 | PASS (1) |
| 15 | 7.5 | PASS (1) |
| 16 | 8.0 | PASS (1) |
| 17 | 8.5 | PASS (1) |
| 18 | 9.0 | PASS (1) |
| 19 | 9.5 | PASS (1) |
| 20 | 10.0 | PASS (1) |

Notice that the data is not perfectly ordered. For example, one student passed after studying 4 hours, while another failed after studying 4.5 hours. This is useful for showing that real data can contain variation.

---

## 5. STEP 2 — Prepare the input and output

```python
X = hours.reshape(-1, 1)
y = passed
```

Machine-learning models expect data in a particular shape.

### What is `X`?

`X` represents the input information, also called the **feature**.

In our example, the feature is the number of hours studied.

We use capital `X` by common machine-learning convention for the input features.

### Why do we use `reshape(-1, 1)`?

Before reshaping, `hours` is a one-dimensional array:

```text
[0.5, 1.0, 1.5, 2.0, ...]
```

But scikit-learn expects the input to be a two-dimensional table:

```text
[[0.5],
 [1.0],
 [1.5],
 [2.0],
 ...]
```

The `-1` means: **Python, work out how many rows are needed.**

The `1` means: **put one feature in each row.**

So, `reshape(-1, 1)` converts 20 values into 20 rows and 1 column.

You can check the shape:

```python
print(X.shape)
```

Expected output:

```text
(20, 1)
```

That means 20 student records and 1 input feature.

### What is `y`?

`y` is the answer we want the model to learn to predict.

```python
y = passed
```

We simply assign the pass/fail array to `y`.

In machine learning, the target or answer is often named `y`.

**Remember:**

- `X` = question/input = hours studied.
- `y` = correct answer/target = pass or fail.

---

## 6. STEP 3 — Split the data into training and testing groups

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

Imagine there are 20 students. We want the model to learn from some students and then test it using students it has not seen during training.

### `train_test_split(X, y, ...)`

This function divides both the input data (`X`) and the answers (`y`) together.

It is important that each student's study hours stay matched with that student's result.

### `test_size=0.25`

This means 25% of the data is kept for testing.

With 20 students:

- 75% = 15 students for training.
- 25% = 5 students for testing.

The model learns from the 15 training students. The 5 test students are held back for evaluation.

### `random_state=42`

The split involves randomness.

Using `random_state=42` makes the random split repeatable. If you run the program again with the same data and settings, you get the same split.

The number `42` is not a special machine-learning value. It is simply a chosen seed.

### `stratify=y`

This asks the function to preserve approximately the same pass/fail proportions in the training and testing groups as in the original data.

Why is this useful?

Suppose most students in the original data passed. We do not want the random test group to accidentally contain only passing students. Stratification helps make the groups more representative.

### Understand the four results

| Variable | Meaning |
|---|---|
| `X_train` | Study hours for the training students |
| `X_test` | Study hours for the test students |
| `y_train` | Actual pass/fail answers for training students |
| `y_test` | Actual pass/fail answers for test students |

---

## 7. STEP 4 — Create and train the model

```python
model = LogisticRegression()
model.fit(X_train, y_train)
```

### `model = LogisticRegression()`

This creates a Logistic Regression model.

At this point, we have created the learning machine, but it has not learned from our student data yet.

Think of it as opening a blank notebook before teaching begins.

### `model.fit(X_train, y_train)`

This is the training step.

The word `fit` means learn from the supplied examples.

We give it:

- `X_train`: the study hours.
- `y_train`: the actual pass/fail results.

The algorithm tries to find a relationship between study hours and the probability of passing.

It learns two important values:

- **Weight (coefficient):** controls how strongly the input affects the prediction.
- **Bias (intercept):** shifts the model's curve.

The model uses these values to calculate a probability.

### What equation does Logistic Regression use?

First, it calculates a score:

\[
z = wx + b
\]

Where:

- \(x\) = hours studied.
- \(w\) = learned weight.
- \(b\) = learned bias.

Then it converts that score into a probability using the sigmoid function:

\[
P(\text{PASS}) = \frac{1}{1 + e^{-z}}
\]

The sigmoid function turns any real-valued score into a number between 0 and 1.

For example:

- Probability 0.90 means an estimated 90% chance of passing.
- Probability 0.30 means an estimated 30% chance of passing.

The model is learning a smooth S-shaped probability curve.

---

## 8. STEP 5 — Test the model

```python
predictions = model.predict(X_test)
```

The model now predicts the results for the test students.

These are students whose examples were not used in the model's training.

`predict()` returns a class:

- `0` = FAIL.
- `1` = PASS.

It normally uses a probability threshold of 0.5. If the estimated probability of passing is at least 50%, it predicts PASS; otherwise it predicts FAIL.

### Print the test inputs and results

```python
print("Hours studied :", X_test.ravel())
print("Real answers  :", y_test)
print("Model guesses :", predictions)
```

- `X_test.ravel()` changes the test input from a two-dimensional column into a one-dimensional array for easier printing.
- `y_test` shows the real answers.
- `predictions` shows the model's guesses.

For example, the output might look like this (your exact values depend on the split and model):

```text
Hours studied : [ ... ]
Real answers  : [ ... ]
Model guesses : [ ... ]
```

Compare the real answers with the model guesses. Matching values are correct predictions; different values are mistakes.

### Calculate accuracy

```python
print("Accuracy      :", accuracy_score(y_test, predictions))
```

Accuracy measures how many predictions were correct.

\[
\text{Accuracy} =
\frac{\text{Number of correct predictions}}
{\text{Total predictions}}
\]

For example, if the model correctly predicts 4 out of 5 students:

\[
\text{Accuracy} = \frac{4}{5} = 0.80 = 80\%
\]

Accuracy is useful, but it does not tell us which type of mistake the model made. That is why we also print the confusion matrix.

### Confusion matrix

```python
print("Confusion matrix:")
print(confusion_matrix(y_test, predictions))
```

A confusion matrix compares actual results with predicted results.

For this binary example, scikit-learn arranges it like this:

| | Predicted FAIL (0) | Predicted PASS (1) |
|---|---:|---:|
| **Actual FAIL (0)** | True Negative (TN) | False Positive (FP) |
| **Actual PASS (1)** | False Negative (FN) | True Positive (TP) |

- **True Negative:** a student really failed and the model predicted FAIL.
- **False Positive:** a student really failed, but the model predicted PASS.
- **False Negative:** a student really passed, but the model predicted FAIL.
- **True Positive:** a student really passed and the model predicted PASS.

The matrix printed by scikit-learn follows this layout:

```text
[[TN  FP]
 [FN  TP]]
```

This helps us understand the model's mistakes, not just its overall accuracy.

---

## 9. STEP 6 — See what the model learned

```python
w = model.coef_[0][0]
b = model.intercept_[0]
```

After training, the model stores the learned weight and bias.

### `model.coef_`

This contains the learned coefficient (weight) for each input feature.

We have only one feature: hours studied.

- `[0]` selects the first feature's coefficient.
- `[0]` selects the first value from that coefficient array.

### `model.intercept_`

This contains the learned bias (intercept).

We select `[0]` because the model has one intercept value for this binary classification setup.

### Print the values

```python
print(f"Weight = {w:.2f}, Bias = {b:.2f}")
```

The `f` before the string allows us to insert variables into the text.

`:.2f` means display the number with two digits after the decimal point.

For example:

```text
Weight = 0.85, Bias = -4.20
```

Those numbers are only an illustration; your program prints the values learned from its training split.

### Calculate the 50-50 point

```python
print(f"50-50 point = {-b / w:.2f} hours")
```

At the 50% probability point, the sigmoid input \(z\) is zero.

We know:

\[
z = wx + b
\]

Set \(z=0\):

\[
0 = wx + b
\]

Rearrange:

\[
x = \frac{-b}{w}
\]

That is why the code uses:

```python
-b / w
```

This is the number of study hours where the model estimates a 50% chance of passing. With the default 0.5 decision threshold, it is also the model's decision boundary.

---

## 10. STEP 7 — Draw the S-curve

```python
line = np.linspace(0, 11, 200).reshape(-1, 1)
```

We want to draw a smooth curve from 0 to 11 study hours.

### `np.linspace(0, 11, 200)`

This creates 200 evenly spaced values between 0 and 11.

Why 200 values? More points help the plotted curve look smooth.

### `.reshape(-1, 1)`

Just like earlier, this converts the values into a two-dimensional, one-feature input table. The model expects that shape.

### Draw the original student examples

```python
plt.scatter(hours, passed, label="Students")
```

`scatter()` draws individual points.

- Horizontal axis: hours studied.
- Vertical axis: actual result (0 or 1).
- Each dot represents one student.

### Draw the predicted probability curve

```python
plt.plot(line, model.predict_proba(line)[:, 1],
         color="red", label="Chance of passing")
```

This is the key Logistic Regression graph.

- `model.predict_proba(line)` calculates probabilities for both classes for every input value.
- `[:, 1]` selects the probability of class `1`, which means PASS.
- `plt.plot()` draws the probabilities as a continuous line.

For every study-hour value, the model estimates the chance of passing. The red line shows how that estimated chance changes as study hours increase.

### Draw the 50% reference line

```python
plt.axhline(0.5, color="gray", linestyle="--", label="50% line")
```

`axhline()` draws a horizontal line.

- `0.5` means 50% probability.
- `linestyle="--"` makes it dashed.

Where the red curve crosses this line is the 50-50 point.

### Add labels and legend

```python
plt.xlabel("Hours studied")
plt.ylabel("Chance of passing")
plt.legend()
```

These lines:

- Name the horizontal axis.
- Name the vertical axis.
- Display the legend so we can identify the dots and red curve.

### Save the graph

```python
plt.savefig("logistic_curve.png")
print("Picture saved as logistic_curve.png")
```

`savefig()` saves the graph as an image in the current working directory.

The file name will be `logistic_curve.png`.

---

## 11. STEP 8 — Make it interactive: predict a new student's result

```python
while True:
    text = input("\nHours studied (or q to quit): ")
```

`while True` starts a loop that keeps running until we explicitly stop it.

`input()` asks the person running the program to enter the number of hours studied.

### Allow the user to quit

```python
if text.strip().lower() == "q":
    break
```

- `strip()` removes extra spaces at the beginning and end.
- `lower()` converts the text to lowercase.
- If the user enters `q`, `break` exits the loop.

This means the user can enter either `q` or `Q`.

### Convert the input to a number

```python
try:
    value = float(text)
except ValueError:
    print("Please type a number, like 5 or 6.5")
    continue
```

`input()` always gives us text, even when someone types `5`.

But our model needs a number, so we use `float()` to convert the text into a decimal number.

The `try` and `except` block handles invalid input safely.

For example, if someone types `hello`, Python cannot convert it to a number. `except ValueError` catches that error and prints a helpful message.

`continue` skips the rest of the current loop iteration and asks for input again.

### Calculate the chance of passing

```python
chance = model.predict_proba([[value]])[0][1]
```

This asks the trained model for the probability of passing for the new student's study hours.

Why `[[value]]` instead of `[value]`?

The model expects a two-dimensional input:

```text
[[5.0]]
```

That means one student and one feature.

`predict_proba()` returns two probabilities:

```text
[probability of FAIL, probability of PASS]
```

- `[0]` selects the first (and only) student's probabilities.
- `[1]` selects the probability of PASS.

So `chance` stores a value between 0 and 1.

### Convert the probability into PASS or FAIL

```python
result = "PASS" if chance >= 0.5 else "FAIL"
```

This is a short form of an if/else statement.

- If the chance is 0.5 or more, predict PASS.
- If the chance is below 0.5, predict FAIL.

The 0.5 threshold is a default choice, not a universal rule. In a real application, the threshold should be selected based on the cost of different mistakes.

### Display the answer

```python
print(f"Chance of passing: {chance:.0%} -> {result}")
```

`:.0%` formats the probability as a percentage with no decimal places.

For example, if `chance` is `0.823`, it displays `82%`.

The output might look like:

```text
Hours studied (or q to quit): 7
Chance of passing: 85% -> PASS
```

This is only an example of the output format. The actual probability depends on the trained model.

---

## 12. Complete program

The following is the complete program in one place. Copy it into `logistic_regression_demo.py`.

```python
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
plt.plot(line, model.predict_proba(line)[:, 1],
         color="red", label="Chance of passing")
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
```

Run it:

```bash
python logistic_regression_demo.py
```

---

## 13. How the complete process works

Here is the whole machine-learning workflow in simple language:

```text
20 students' examples
        |
        v
Prepare the input (X) and answer (y)
        |
        v
Split into training data and test data
        |
        +----------------------+
        |                      |
        v                      v
   Training data           Test data
        |                      |
        v                      |
Train Logistic Regression     |
        |                      |
        v                      |
Learn weight and bias         |
        |                      |
        v                      |
Predict test students <-------+
        |
        v
Compare predictions with actual answers
        |
        v
Calculate accuracy and confusion matrix
        |
        v
Draw the probability S-curve
        |
        v
Enter new study hours and get a prediction
```

## 14. Important points to explain to students

1. **This is classification:** the final category is PASS or FAIL.
2. **The model estimates probability:** it does not directly learn a guaranteed pass/fail rule.
3. **The sigmoid function creates the S-curve:** its output is between 0 and 1.
4. **Training and testing are different:** test examples are held back so we can evaluate the model on examples it did not train on.
5. **Accuracy is not the whole story:** the confusion matrix helps us understand the kinds of errors.
6. **The 50% threshold is a choice:** changing it can change the predicted class.
7. **More data usually helps:** 20 examples are enough for a classroom demonstration, but not enough to build a reliable real-world student prediction system.

### A teaching caution about this dataset

The data is deliberately small and contains some irregular results. A student who studied fewer hours can pass, while a student who studied more hours can fail. That makes the example useful for demonstrating probability rather than a perfect rule.

The printed accuracy is based on only five test students, so one changed prediction moves the accuracy by 20 percentage points. Do not present this accuracy as proof that the model will work reliably for real students.

Also, this example uses only study hours. Real exam results may depend on many other factors, such as prior knowledge, attendance, preparation quality, and exam difficulty. The model demonstrates a machine-learning technique; it should not be used to make consequential decisions about students.

---

## 15. Quick classroom questions

**Q1. Why is `passed` stored as 0 and 1?**

Because the model needs numeric class labels. We use 0 for FAIL and 1 for PASS.

**Q2. Why do we reshape the input?**

Because scikit-learn expects input features in a two-dimensional table: rows are students and columns are features.

**Q3. Why do we split the data?**

To train on one group and evaluate on a separate group that the model did not see during training.

**Q4. What does `fit()` do?**

It trains the model by learning the relationship between the input study hours and the actual pass/fail labels.

**Q5. What does `predict_proba()` do?**

It returns the estimated probability for each class. We select the probability of class 1 (PASS).

**Q6. Why do we use 0.5?**

It is the default decision threshold in this demonstration. A probability of at least 50% is classified as PASS.

**Q7. Why is the graph S-shaped?**

Because Logistic Regression applies the sigmoid function to its linear score. The sigmoid converts the score into a probability between 0 and 1.

**Q8. Is Logistic Regression the same as Linear Regression?**

No. Linear Regression predicts a continuous numeric value, while Logistic Regression estimates class probabilities and is commonly used for classification.
