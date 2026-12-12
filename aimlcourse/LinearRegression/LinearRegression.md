# Scikit-learn – Lesson 3
# Linear Regression: Understand Every Term, How It Works and the Complete Flow

**Level:** Absolute Beginner  
**Prerequisite:** Lesson 1 – Scikit-learn Fundamentals and Lesson 17 – `train_test_split()`  
**Technology:** Python, Pandas, Scikit-learn, Matplotlib  
**Approach:** Start with a real-life example, understand the words, see the calculation, and then write the code slowly.

---

# 1. What Are We Learning Today?

In the previous lessons, we learned that:

- A dataset contains examples.
- Features are the information we give to a model.
- The target is the value we want to predict.
- `train_test_split()` divides data into training and testing groups.
- `model.fit()` trains a model.
- `model.predict()` makes a prediction.

Today, we will understand **Linear Regression**.

We will answer:

1. What is Linear Regression?
2. Why is it called regression?
3. What does linear mean?
4. What is a line of best fit?
5. What are slope, intercept and coefficient?
6. What are actual values, predicted values, errors and residuals?
7. How does the model decide which line is best?
8. What does `model.fit()` actually do?
9. What does `model.predict()` actually do?
10. How do we check whether the model is performing well?
11. What is the difference between simple and multiple Linear Regression?

By the end, you will train a model, inspect the values it learned, draw its line, test it, and make a new prediction.

---

# PART 1: Understand the Problem Before the Algorithm

## 2. Imagine You Are a Teacher

Suppose you are a teacher. You have records of students from previous examinations.

You notice that students who study for more hours often receive more marks.

Here is a small example:

| Student | Study Hours (X) | Final Marks (y) |
|---|---:|---:|
| A | 1 | 20 |
| B | 2 | 30 |
| C | 3 | 40 |
| D | 4 | 50 |
| E | 5 | 60 |

When study hours increase, marks also increase in this example.

Can we draw a line that represents this relationship?

Yes. Linear Regression helps us find a suitable straight line through the data.

## 3. What Are We Trying to Predict?

Imagine a new student studies for 6 hours.

We do not know the student's final marks yet.

We want the computer to estimate the marks using the pattern it learned from previous students.

```text
Input: Study hours = 6
Output: Predicted marks = ?
```

This is a **regression problem** because the answer we want is a number.

Other regression examples:

- Predicting a house price.
- Predicting monthly sales.
- Predicting delivery time.
- Predicting electricity consumption.
- Predicting student marks.

---

# PART 2: Understand the Words Used in Linear Regression

## 4. What Does Regression Mean?

Regression is a type of Machine Learning used to predict a numerical value.

| Input | Predicted Numerical Value |
|---|---|
| House size | House price |
| Study hours | Examination marks |
| Advertising cost | Sales |
| Distance | Delivery time |

The answer is a number, not a category such as Spam or Not Spam.

Remember:

- Predicting a number → Regression.
- Predicting a category → Classification.

## 5. What Does Linear Mean?

Linear means that we are trying to represent the relationship using a straight line.

A straight line is described by two important things:

1. **Slope** – how steep the line is.
2. **Intercept** – where the line crosses the vertical axis.

## 6. What Are Features and Target?

Look at our data:

| Study Hours | Final Marks |
|---:|---:|
| 1 | 20 |
| 2 | 30 |
| 3 | 40 |
| 4 | 50 |
| 5 | 60 |

**Feature (X):** Study hours. This is the information we give to the model.

**Target (y):** Final marks. This is the value we want the model to predict.

In Python:

```python
X = [[1], [2], [3], [4], [5]]
y = [20, 30, 40, 50, 60]
```

Why is `X` written with double square brackets?

Because Scikit-learn expects the input features in a two-dimensional structure:

- Outer list = rows or students.
- Inner list = features for each student.

Here, each student has one feature: study hours.

`y` contains one target value for each student.

## 7. What Is an Observation?

An observation is one example or one record in the dataset.

For example:

```text
Study Hours = 3
Final Marks = 40
```

This is one observation.

In a table, one row usually represents one observation.

## 8. What Is a Model?

A model is the result of a learning process. Think of it as a mathematical relationship learned from the examples we provide.

Before training, the model has not learned the relationship from our dataset.

After training, it has learned values that it can use to make predictions.

In Scikit-learn:

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
```

This creates a Linear Regression model. It does not train the model yet.

Training happens when we call:

```python
model.fit(X, y)
```

---

# PART 3: Understand the Straight Line

## 9. What Is a Line of Best Fit?

Imagine placing all student records on a graph:

- Study hours go along the horizontal axis.
- Marks go along the vertical axis.
- Each student becomes a point on the graph.

We try to draw a straight line that represents the overall pattern of these points.

This is called the **line of best fit**.

It does not necessarily pass through every point. Instead, it tries to stay as close as possible to all the observed points overall, according to the least-squares method.

We use this line to estimate marks for a study-hour value we have not seen before.

## 10. Understand the Two Axes

- X-axis: Study hours.
- Y-axis: Final marks.

```text
Final Marks
    |
100 |                         *
 90 |
 80 |                    *
 70 |
 60 |               *
 50 |
 40 |          *
 30 |
 20 |     *
    |
    +------------------------------ Study Hours
       1    2    3    4    5
```

Each `*` represents one student's actual result.

The line of best fit represents the pattern through these points.

## 11. What Is the Equation of a Straight Line?

You may have studied straight lines in mathematics.

A straight line can be represented using:

```text
y = mx + c
```

In Linear Regression, we commonly describe the prediction as:

```text
Predicted y = intercept + slope × x
```

The two important values are:

- **Intercept:** The predicted value of Y when X is zero.
- **Slope:** How much the predicted value changes when X increases by one unit.

In Scikit-learn, we inspect these learned values using:

- `model.intercept_`
- `model.coef_`

The underscore at the end is part of the actual Scikit-learn attribute name.

## 12. What Is the Slope?

Look at this example:

| Study Hours | Marks |
|---:|---:|
| 1 | 20 |
| 2 | 30 |
| 3 | 40 |
| 4 | 50 |
| 5 | 60 |

Every time study hours increase by 1, marks increase by 10 in this simple example.

Therefore, the slope is 10.

**Slope tells us how much the predicted marks change when study hours increase by one hour.**

- Positive slope: the line goes upward from left to right.
- Negative slope: the line goes downward from left to right.
- Zero slope: the line is horizontal.

A positive slope does not prove that studying causes higher marks. It describes the relationship learned from the data.

## 13. What Is the Intercept?

The intercept is the predicted value of Y when X is zero.

For our example:

```text
Marks = 10 × Study Hours + 10
```

If study hours are zero:

```text
Marks = 10 × 0 + 10
Marks = 10
```

So the intercept is 10.

In Scikit-learn:

```python
model.intercept_
```

Important: an intercept is a mathematical part of the fitted line. It does not always have a sensible real-world interpretation, especially when zero is outside the meaningful range of the data.

## 14. Understand a Prediction Using Slope and Intercept

For our example:

```text
Slope = 10
Intercept = 10
```

Suppose a student studies for 6 hours.

```text
Predicted Marks = 10 + (10 × 6)
Predicted Marks = 70
```

The model estimates 70 marks.

This is how a trained simple Linear Regression model makes a prediction.

---

# PART 4: Understand Actual Values, Predicted Values and Errors

## 15. What Is an Actual Value?

An actual value is the real answer recorded in our dataset.

For example:

```text
Actual marks = 60
```

This is what the student really received.

## 16. What Is a Predicted Value?

A predicted value is the answer estimated by the model.

For example:

```text
Predicted marks = 57
```

The model estimates 57 marks.

The actual value and predicted value do not always match.

## 17. What Is an Error?

Error is the difference between the actual value and the predicted value.

```text
Actual marks = 60
Predicted marks = 57

Error = Actual - Predicted
Error = 60 - 57
Error = 3
```

The model's prediction is 3 marks below the actual result.

## 18. What Is a Residual?

In Linear Regression, the difference between an observed actual value and its fitted predicted value is commonly called a **residual**.

```text
Residual = Actual Value - Predicted Value
```

Example:

| Actual Marks | Predicted Marks | Residual |
|---:|---:|---:|
| 20 | 22 | -2 |
| 30 | 29 | 1 |
| 40 | 42 | -2 |
| 50 | 49 | 1 |
| 60 | 58 | 2 |

A residual can be:

- Positive: Actual value is greater than predicted value.
- Negative: Actual value is less than predicted value.
- Zero: Actual value and predicted value are equal.

The vertical gap between a point and the fitted line represents its residual.

## 19. What Is Least Squares?

How does Linear Regression decide which straight line is the best one?

It considers the prediction errors for the training examples.

The basic least-squares method:

1. Draws a candidate line.
2. Calculates predicted values for the training examples.
3. Calculates the residual for each example.
4. Squares each residual.
5. Adds the squared residuals.
6. Finds the line that makes this total as small as possible.

Why square the residuals?

- Negative and positive residuals should not cancel each other out.
- Larger errors receive a stronger penalty.

The sum of squared residuals is often called **RSS (Residual Sum of Squares)**.

Ordinary least-squares Linear Regression finds coefficients that minimize this sum on the training data.

## 20. Understand the Least-Squares Idea Visually

Imagine three possible lines:

- Line A is too high.
- Line B is too low.
- Line C follows the overall pattern more closely.

The least-squares method compares the squared vertical gaps and chooses the line with the smallest total squared error.

It does not simply choose the line that passes through the most points. It chooses the line that minimizes the sum of squared residuals.

---

# PART 5: Understand the Complete Linear Regression Flow

## 21. How Does Linear Regression Work?

```text
             COLLECT DATA
                  |
                  v
          UNDERSTAND DATA
                  |
                  v
        SELECT FEATURES (X)
                  |
                  v
          SELECT TARGET (y)
                  |
                  v
          SPLIT THE DATA
                  |
          -----------------
          |               |
          v               v
      TRAINING         TESTING
          |               |
          v               |
     CREATE MODEL         |
          |               |
          v               |
      model.fit()         |
          |               |
          v               |
   LEARN COEFFICIENTS     |
     AND INTERCEPT        |
          |               |
          v               v
      TRAINED MODEL -> model.predict()
                          |
                          v
                  PREDICTED VALUES
                          |
                          v
                 COMPARE WITH ACTUAL
                          |
                          v
                   CHECK THE ERROR
```

Let's understand each step.

### Step 1: Collect Data

We need previous examples. For our project, we collect study hours and final marks.

### Step 2: Select Features and Target

```python
X = df[["study_hours"]]
y = df["final_marks"]
```

- X contains study hours.
- y contains final marks.

### Step 3: Split the Data

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

We keep some examples aside for testing.

### Step 4: Create the Model

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
```

We create a Linear Regression model.

### Step 5: Train the Model

```python
model.fit(X_train, y_train)
```

The model learns the coefficients and intercept from the training data.

### Step 6: Make Predictions

```python
predictions = model.predict(X_test)
```

The model predicts marks for the testing examples.

### Step 7: Evaluate the Model

We compare the predicted marks with the actual marks.

---

# PART 6: Your First Linear Regression Practical

## 22. Create the Learning Folder

Create:

```text
linear-regression-learning/
│
├── linear_regression.py
└── README.md
```

## 23. Install the Required Libraries

Activate your virtual environment if you created one.

Install:

```bash
pip install pandas scikit-learn matplotlib
```

| Library | Why We Need It |
|---|---|
| Pandas | Read and work with tabular data |
| Scikit-learn | Train and test the Linear Regression model |
| Matplotlib | Draw a graph of actual points and the fitted line |

## 24. Create Your First Linear Regression Program

Create `linear_regression.py`.

```python
from sklearn.linear_model import LinearRegression

# Step 1: Prepare the data
X = [[1], [2], [3], [4], [5]]
y = [20, 30, 40, 50, 60]

# Step 2: Create the model
model = LinearRegression()

# Step 3: Train the model
model.fit(X, y)

# Step 4: Display what the model learned
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Step 5: Make a prediction
prediction = model.predict([[6]])

print("Predicted Marks:", prediction[0])
```

Run:

```bash
python linear_regression.py
```

Expected output (approximately):

```text
Slope: 10.0
Intercept: 10.0
Predicted Marks: 70.0
```

Congratulations! You have trained a Linear Regression model and inspected the values it learned.

## 25. Understand Every Line of the Program

### Import LinearRegression

```python
from sklearn.linear_model import LinearRegression
```

We import the Linear Regression algorithm from Scikit-learn.

### Create the model

```python
model = LinearRegression()
```

We create the model object. At this point, it has not learned from our student data.

### Train the model

```python
model.fit(X, y)
```

The model examines the examples and learns the coefficients that best fit the training data according to ordinary least squares.

### Read the slope

```python
print(model.coef_[0])
```

`coef_` contains the learned coefficient for each input feature.

Because we have only one feature, we read the first coefficient using `[0]`.

In our example, the slope is approximately 10.

### Read the intercept

```python
print(model.intercept_)
```

This displays the learned intercept. In our example, it is approximately 10.

### Make a prediction

```python
model.predict([[6]])
```

We provide a new study-hours value. The model uses the learned coefficient and intercept to estimate the marks.

---

# PART 7: Visualize the Line of Best Fit

## 26. Why Do We Need a Graph?

A graph helps us understand what the model has learned.

We can display:

- Actual student records as points.
- The fitted Linear Regression line.
- How the line represents the relationship between study hours and marks.

## 27. Draw the Graph Using Matplotlib

Update `linear_regression.py`:

```python
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

X = [[1], [2], [3], [4], [5]]
y = [20, 30, 40, 50, 60]

model = LinearRegression()
model.fit(X, y)

# Generate predictions for the original study-hour values
predictions = model.predict(X)

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Display actual observations
plt.scatter(X, y, label="Actual Student Marks")

# Display the fitted line
plt.plot(X, predictions, label="Line of Best Fit")

plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.title("Student Marks - Linear Regression")
plt.legend()
plt.show()
```

Run:

```bash
python linear_regression.py
```

You should see:

- Dots representing actual student records.
- A straight line representing the model's predictions.

The graph helps us see the relationship learned by the model.

---

# PART 8: Understand Training and Testing with Linear Regression

## 28. Why Should We Split the Data?

Suppose we have 100 student records.

We use:

- 80 records to train the model.
- 20 records to test the model.

We do this to check whether the model can predict values for examples that were not used during training.

We introduced `train_test_split()` in Lesson 17. Now we will combine it with Linear Regression.

## 29. Complete Training and Testing Example

Create:

```text
linear_regression_train_test.py
```

Code:

```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

X = [
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10]
]

y = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]

# Step 1: Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 2: Create model
model = LinearRegression()

# Step 3: Train model
model.fit(X_train, y_train)

# Step 4: Predict testing data
predictions = model.predict(X_test)

# Step 5: Display actual and predicted values
print("Actual Marks:", y_test)
print("Predicted Marks:", predictions)

# Step 6: Calculate average absolute error
error = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", error)
```

Run:

```bash
python linear_regression_train_test.py
```

## 30. Understand What Happens

The important line is:

```python
model.fit(X_train, y_train)
```

We train only with the training data.

Next:

```python
predictions = model.predict(X_test)
```

We ask the model to predict marks using testing inputs.

Finally:

```python
mean_absolute_error(y_test, predictions)
```

We compare the actual testing marks with the predicted marks.

This helps us understand the model's performance on the held-out examples.

---

# PART 9: Understand Model Evaluation Terms

## 31. What Is MAE (Mean Absolute Error)?

MAE tells us the average size of the prediction errors, without considering whether the prediction was too high or too low.

Example:

| Actual | Predicted | Absolute Error |
|---:|---:|---:|
| 80 | 75 | 5 |
| 60 | 65 | 5 |
| 90 | 85 | 5 |

The average error is 5 marks.

**MAE tells us how far the predictions are from the actual answers on average.**

Smaller MAE generally means smaller prediction errors.

In Python:

```python
from sklearn.metrics import mean_absolute_error

error = mean_absolute_error(y_test, predictions)

print(error)
```

## 32. What Is MSE (Mean Squared Error)?

MSE calculates the average of the squared prediction errors.

It gives larger errors a stronger penalty because the errors are squared.

In Python:

```python
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y_test, predictions)

print("MSE:", mse)
```

## 33. What Is RMSE (Root Mean Squared Error)?

RMSE is the square root of MSE.

It expresses the error in the same unit as the target.

If we are predicting marks, RMSE is measured in marks.

In Python:

```python
import numpy as np
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)

print("RMSE:", rmse)
```

## 34. What Is R-squared (R²)?

R-squared helps us understand how much of the variation in the target values is explained by the model on the evaluated dataset.

In simple words, it gives us an indication of how well the model represents the variation in actual marks.

In Python:

```python
from sklearn.metrics import r2_score

score = r2_score(y_test, predictions)

print("R2 Score:", score)
```

Important:

- An R² value of 1 means predictions match the evaluated actual values perfectly.
- An R² value of 0 means the model performs like predicting the average target value, according to the R² definition.
- R² can be negative when the model performs worse than that average-value baseline.

Do not judge a model using R² alone. Also examine the errors and the data.

---

# PART 10: Simple Linear Regression vs Multiple Linear Regression

## 35. What Is Simple Linear Regression?

So far, we have used only one feature:

```text
Study Hours
```

We predict:

```text
Final Marks
```

This is called **Simple Linear Regression** because there is one input feature.

```python
X = [[1], [2], [3], [4], [5]]
y = [20, 30, 40, 50, 60]
```

One feature is used to predict one numerical target.

## 36. What Is Multiple Linear Regression?

Now imagine we have more information about each student:

- Study hours.
- Attendance percentage.
- Previous marks.
- Assignments completed.
- Sleep hours.

We want to predict final marks using all five features.

This is called **Multiple Linear Regression**.

| Study Hours | Attendance | Previous Marks | Assignments | Sleep Hours | Final Marks |
|---:|---:|---:|---:|---:|---:|
| 2 | 50 | 35 | 3 | 5 | 40 |
| 4 | 60 | 45 | 5 | 6 | 52 |
| 6 | 70 | 60 | 7 | 7 | 68 |
| 8 | 80 | 75 | 9 | 8 | 85 |
| 10 | 90 | 88 | 10 | 8 | 96 |

Now the model has multiple inputs.

It learns one coefficient for each feature, along with an intercept.

## 37. Understand Coefficients in Multiple Linear Regression

Suppose the model learns these example coefficients:

| Feature | Example Coefficient |
|---|---:|
| Study Hours | 3.5 |
| Attendance | 0.2 |
| Previous Marks | 0.4 |
| Assignments | 1.1 |
| Sleep Hours | 0.5 |

These are illustrative numbers, not results from the dataset above.

A coefficient describes how the prediction changes when that feature increases by one unit, while the other features are held constant.

For example:

If the study-hours coefficient is 3.5, increasing study hours by one hour changes the model's predicted marks by 3.5, assuming all other features stay the same.

This is how multiple Linear Regression uses multiple pieces of information.

## 38. Multiple Linear Regression Practical

Create:

```text
multiple_linear_regression.py
```

Code:

```python
import pandas as pd
from sklearn.linear_model import LinearRegression

# Step 1: Create data
data = {
    "study_hours": [2, 4, 6, 8, 10, 3, 5, 7, 9, 6],
    "attendance": [50, 60, 70, 80, 90, 55, 65, 75, 85, 72],
    "previous_marks": [35, 45, 60, 75, 88, 40, 52, 65, 80, 62],
    "assignments": [3, 5, 7, 9, 10, 4, 6, 8, 10, 7],
    "sleep_hours": [5, 6, 7, 8, 8, 6, 7, 8, 8, 7],
    "final_marks": [40, 52, 68, 85, 96, 45, 58, 75, 90, 70]
}

df = pd.DataFrame(data)

# Step 2: Separate features and target
X = df[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "assignments",
        "sleep_hours"
    ]
]

y = df["final_marks"]

# Step 3: Create model
model = LinearRegression()

# Step 4: Train model
model.fit(X, y)

# Step 5: Display learned coefficients
print("Intercept:", model.intercept_)
print("Coefficients:")

for feature, coefficient in zip(X.columns, model.coef_):
    print(feature, ":", coefficient)

# Step 6: Predict for a new student
new_student = pd.DataFrame(
    [[7, 80, 70, 8, 7]],
    columns=X.columns
)

prediction = model.predict(new_student)

print("Predicted Final Marks:", prediction[0])
```

Run:

```bash
python multiple_linear_regression.py
```

Notice:

- `X` now has five columns.
- `y` still has one target column.
- The model learns five coefficients.
- The model makes one numerical prediction for the new student.

This is the difference between simple and multiple Linear Regression.

---

# PART 11: Important Linear Regression Terms – Quick Revision

| Term | Beginner-Friendly Meaning |
|---|---|
| Regression | Predicting a numerical value |
| Linear | Representing the relationship using a straight line |
| Feature | Information given to the model |
| Target | Value we want to predict |
| Observation | One example or row |
| Model | Learned mathematical relationship |
| Line of best fit | Line that minimizes the total squared residuals |
| Slope | Change in prediction for a one-unit increase in X |
| Intercept | Predicted Y when all input features are zero |
| Coefficient | Learned value describing a feature's contribution |
| Actual value | Real recorded answer |
| Predicted value | Model's estimated answer |
| Error | Difference between actual and predicted |
| Residual | Actual value minus fitted predicted value |
| Least Squares | Method that minimizes the sum of squared residuals |
| Simple Linear Regression | Regression with one input feature |
| Multiple Linear Regression | Regression with multiple input features |
| MAE | Average absolute prediction error |
| MSE | Average squared prediction error |
| RMSE | Square root of MSE |
| R² | Measure of explained variation |

---

# PART 12: Important Things to Understand

## 39. Does Linear Regression Always Give Perfect Predictions?

No.

Real-world data is not always perfectly arranged around a straight line.

For example:

- Some students study for many hours but receive fewer marks.
- Some students study less but receive higher marks.
- Attendance may not always increase marks.
- Other factors may affect examination results.

Linear Regression tries to find a suitable straight-line relationship. It does not guarantee perfect predictions.

## 40. What If the Relationship Is Not a Straight Line?

Linear Regression is useful when a linear relationship is a reasonable representation of the data.

If the relationship is strongly curved or more complicated, another model or a different feature representation may be more suitable.

We will study other regression algorithms in later lessons.

## 41. Does a Positive Coefficient Mean One Feature Causes the Target to Increase?

No.

A coefficient describes a relationship learned by the model.

It does not prove that changing that feature will cause the target to change.

For example, a positive relationship between study hours and marks does not by itself prove that study hours alone cause higher marks.

---

# PART 13: Practical Assignments

Complete these exercises yourself.

## Assignment 1: Understand the Slope

Use this data:

```python
X = [[1], [2], [3], [4], [5]]
y = [10, 20, 30, 40, 50]
```

Questions:

1. Train a Linear Regression model.
2. Display its slope.
3. Display its intercept.
4. Predict marks for 6 study hours.
5. Explain what the slope means.

## Assignment 2: Change the Dataset

Use:

```python
X = [[1], [2], [3], [4], [5]]
y = [15, 25, 35, 45, 55]
```

Questions:

1. Train the model.
2. Display slope and intercept.
3. Predict marks for 7 study hours.
4. Compare the result with Assignment 1.

## Assignment 3: Visualize Linear Regression

1. Create a dataset.
2. Train the model.
3. Draw actual observations using `plt.scatter()`.
4. Draw the fitted line using `plt.plot()`.
5. Label the X-axis and Y-axis.
6. Explain what the dots and line represent.

## Assignment 4: Train and Test

1. Create at least 20 student records.
2. Separate X and y.
3. Use `train_test_split()`.
4. Train the Linear Regression model.
5. Predict using X_test.
6. Compare predictions with y_test.
7. Calculate MAE and R².

## Assignment 5: Multiple Linear Regression

Use these features:

- Study hours.
- Attendance.
- Previous marks.
- Assignments completed.
- Sleep hours.

Predict final marks.

Questions:

1. How many features are there?
2. How many coefficients does the model learn?
3. What is the intercept?
4. What happens when you change one feature?
5. How does multiple Linear Regression differ from simple Linear Regression?

---

# PART 14: Interview Questions

1. What is Linear Regression?
2. Why is Linear Regression called regression?
3. What does linear mean?
4. What is the difference between regression and classification?
5. What are features and targets?
6. What is a line of best fit?
7. What is slope?
8. What is intercept?
9. What is a coefficient?
10. What is a residual?
11. What is the least-squares method?
12. How does Linear Regression learn?
13. What does `model.fit()` do?
14. What does `model.predict()` do?
15. What is the difference between actual and predicted values?
16. What is MAE?
17. What is MSE?
18. What is RMSE?
19. What is R-squared?
20. What is the difference between simple and multiple Linear Regression?
21. Can Linear Regression make incorrect predictions?
22. Does correlation prove causation?

---

# PART 15: Final Understanding

Let's summarize the complete journey.

| Step | What Happens |
|---|---|
| 1 | Collect previous examples |
| 2 | Identify input features and target |
| 3 | Create a Linear Regression model |
| 4 | Train the model using `fit()` |
| 5 | Learn coefficients and intercept |
| 6 | Use the learned relationship to predict |
| 7 | Compare predictions with actual values |
| 8 | Evaluate prediction errors |
| 9 | Use the model to estimate new values |

Remember:

- Linear Regression predicts numerical values.
- The model learns a relationship from examples.
- Slope describes the change in prediction for a one-unit increase in a feature.
- Intercept is the predicted value when all features are zero.
- Least squares chooses coefficients that minimize the sum of squared residuals.
- `fit()` trains the model.
- `predict()` makes predictions.
- MAE, MSE, RMSE and R² help us evaluate performance.

**Do not memorize the code without understanding the idea. First understand the student example, then understand the line, then understand slope and intercept, and finally write the Python program.**

**End of Lesson 3.**
