# Multiple Linear Regression – Interactive Student Marks Prediction

This lecture project teaches **Multiple Linear Regression** through one small, practical Python application.

The program reads student examples from a CSV file, trains a model using multiple input columns, evaluates the model, asks you to enter details for a new student, and predicts the student's final marks.

## Project files

There are only three files:

```text
multiple_linear_regression_project/
├── student_marks.csv
├── predict.py
└── README.md
```

| File | Purpose |
|---|---|
| `student_marks.csv` | Stores the example student records used for learning |
| `predict.py` | Loads the CSV, trains/evaluates the model, accepts input, and predicts |
| `README.md` | Explains the concept, workflow, setup, and execution |

There is no notebook, database, web application, or separately saved model file. The model is trained again whenever you run `predict.py`.

---

# 1. What problem are we solving?

Imagine a teacher wants to estimate a student's final exam marks.

Can we estimate the final marks by looking at only one factor, such as study hours?

Probably not. A student's result may be related to several factors:

- How many hours the student studies.
- How regularly the student attends classes.
- What marks the student obtained previously.
- How many assignments the student completed.
- How many hours the student sleeps.

We will give the model examples of students for whom these details and final marks are already available. The model will learn a mathematical relationship from those examples.

After training, the program will ask you to enter details for a new student. It will use the learned relationship to estimate that student's final marks.

This is called **Multiple Linear Regression** because:
- We predict a numerical value: final marks.
- We use more than one input feature.
- The model learns a linear relationship between the inputs and the target.

## 2. Understand the CSV dataset

Open `student_marks.csv`.

It contains these columns:

| Column | Meaning | Role |
|---|---|---|
| `study_hours` | Study hours per day | Input feature |
| `attendance_percent` | Attendance percentage | Input feature |
| `previous_marks` | Previous exam marks | Input feature |
| `assignments_completed` | Number of assignments completed | Input feature |
| `sleep_hours` | Sleep hours per day | Input feature |
| `final_marks` | Final exam marks | Target |

Example rows:

| study_hours | attendance_percent | previous_marks | assignments_completed | sleep_hours | final_marks |
|---:|---:|---:|---:|---:|---:|
| 1 | 55 | 42 | 3 | 6.0 | 38 |
| 5 | 72 | 60 | 6 | 7.5 | 59 |
| 8 | 82 | 70 | 7 | 8.0 | 73 |
| 10 | 90 | 78 | 8 | 8.0 | 84 |

Each row represents one example student. In machine learning, one row is also called an **observation** or **record**.

The dataset is deliberately small and illustrative so that it is easy to explore in a classroom. It is not real student research data.

---

# 3. What is Regression?

Regression is a type of supervised machine learning used when we want to predict a numerical value.

Examples:

| Problem | What we predict |
|---|---|
| House price prediction | Price of a house |
| Student marks prediction | Exam marks |
| Salary prediction | Salary amount |
| Delivery time prediction | Time in minutes |
| Electricity consumption prediction | Units of electricity |

In this project, the value to predict is `final_marks`.

## 4. What does Linear mean?

Linear means the model represents the relationship using a straight-line equation in the one-input case.

For one input feature, the basic equation is:

```text
y = b0 + b1*x
```

Where:

- `y` is the predicted value.
- `x` is the input value.
- `b0` is the intercept.
- `b1` is the coefficient (slope).

For example, if we use only study hours, the model could learn how study hours relate to final marks.

But our student example has five input features. That takes us to Multiple Linear Regression.

# 5. What is Multiple Linear Regression?

**Simple Linear Regression** uses one input feature to predict a numerical target.

**Multiple Linear Regression** uses two or more input features to predict a numerical target.

For this project:

```text
Input 1: study_hours
Input 2: attendance_percent
Input 3: previous_marks
Input 4: assignments_completed
Input 5: sleep_hours
                  |
                  v
       Multiple Linear Regression
                  |
                  v
             final_marks
```

The model considers all five input features together when calculating its prediction.

## 6. Understand the Multiple Linear Regression equation

The general equation is:

```text
y = b0 + b1*x1 + b2*x2 + b3*x3 + ... + bn*xn
```

For our student marks project, it becomes:

```text
Predicted final marks =
    b0
  + b1 * study_hours
  + b2 * attendance_percent
  + b3 * previous_marks
  + b4 * assignments_completed
  + b5 * sleep_hours
```

Understand each term:

| Term | Meaning in this project |
|---|---|
| `y` | Predicted final marks |
| `b0` | Intercept learned by the model |
| `x1` | Study hours |
| `x2` | Attendance percentage |
| `x3` | Previous marks |
| `x4` | Assignments completed |
| `x5` | Sleep hours |
| `b1` to `b5` | Coefficients learned for each feature |

### What is a coefficient?

A coefficient is a number learned by the model for an input feature.

It indicates how the model's prediction changes when that feature increases by one unit, while the other input values are held constant.

For example, imagine a model has learned a study-hours coefficient of `2.5`.

In that hypothetical example, increasing study hours by one hour changes the model's predicted marks by 2.5 marks, assuming the other input values stay the same.

The actual coefficients are calculated from the CSV when you run the program. They are not fixed in this README.

A coefficient can be positive or negative. Its value depends on the dataset and the other features included in the model.

### What is the intercept?

The intercept is the model's starting value when all input features are zero.

It is represented by `b0` in the equation. The intercept is learned during training.

The zero-input situation may not be realistic for a student. The intercept is still part of the mathematical equation.

---

# 7. What are X and y?

In machine learning, we commonly separate the dataset into two parts.

### X – Input features

`X` contains the columns used to make the prediction.

For this project:

```python
X = data[
    [
        "study_hours",
        "attendance_percent",
        "previous_marks",
        "assignments_completed",
        "sleep_hours"
    ]
]
```

`X` has five columns.

### y – Target

`y` contains the answer that we want the model to learn to predict.

```python
y = data["final_marks"]
```

So remember:

```text
X = five input columns
y = final_marks
```

The model studies the relationship between `X` and `y`.

---

# 8. How does the model learn?

We provide the model with example records where both the input values and final marks are known.

The model tries to find coefficients and an intercept that produce predictions close to the known target values.

For every training record:

```text
Actual final marks
        |
        | compare
        v
Predicted final marks
        |
        v
Prediction error
```

The model uses a least-squares approach to find a suitable linear relationship. In simple terms, it chooses coefficients that minimise the sum of squared differences between actual and predicted target values on the training data.

The model does not memorise a rule such as "every extra study hour always gives exactly five marks." It calculates coefficients from the examples available to it.

## 9. Complete project workflow

```text
                       START
                         |
                         v
              Read student_marks.csv
                         |
                         v
                Load data using pandas
                         |
                         v
               Separate X and y columns
                         |
                         v
              Split data into two parts
                 /               \
                v                 v
          Training data       Testing data
                |                 |
                v                 |
        LinearRegression()        |
                |                 |
                v                 |
        model.fit(X_train,        |
                  y_train)        |
                |                 |
                v                 |
          Trained model            |
                |                 |
                v                 v
             Predict testing records
                         |
                         v
                 Evaluate the model
                  MAE / MSE / RMSE / R²
                         |
                         v
              Ask user for five values
                         |
                         v
               Build new input record
                         |
                         v
              model.predict(new_student)
                         |
                         v
              Display predicted marks
                         |
                         v
                        END
```

---

# 10. Install the required libraries

Open a terminal inside the project directory.

Install pandas and scikit-learn:

```bash
python -m pip install pandas scikit-learn
```

If your system uses `python3`:

```bash
python3 -m pip install pandas scikit-learn
```

What do these libraries do?

| Library | Why we use it |
|---|---|
| pandas | Reads the CSV file and works with table-like data |
| scikit-learn | Provides the Linear Regression model, data splitting, and evaluation metrics |

# 11. Run the Python program

Keep these three files in the same folder:

```text
student_marks.csv
predict.py
README.md
```

Run:

```bash
python predict.py
```

Or:

```bash
python3 predict.py
```

The program will begin by loading the CSV file.

# 12. Understand the Python implementation

## Step 1 – Import libraries

```python
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
```

- `Path` helps locate the CSV file beside the Python script.
- `pandas` reads the CSV.
- `LinearRegression` creates the regression model.
- `train_test_split` separates training and testing records.
- The metrics help us evaluate predictions.

## Step 2 – Load the CSV

```python
csv_path = Path(__file__).with_name("student_marks.csv")
data = pd.read_csv(csv_path)
```

`pd.read_csv()` reads the CSV into a pandas DataFrame.

A DataFrame is like a table containing rows and columns.

## Step 3 – Select features and target

```python
FEATURES = [
    "study_hours",
    "attendance_percent",
    "previous_marks",
    "assignments_completed",
    "sleep_hours"
]

X = data[FEATURES]
y = data["final_marks"]
```

We select five columns as input features and one column as the target.

Make sure `final_marks` is not included in `X`. It is the answer the model must learn to predict.

## Step 4 – Split the dataset

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)
```

Why do we split the data?

We want to check whether the model can make predictions for examples it did not use during training.

- `X_train`: Input features used for training.
- `y_train`: Correct target values used for training.
- `X_test`: Input features held aside for testing.
- `y_test`: Correct target values used to evaluate the test predictions.

`test_size=0.20` means 20% of the records are held aside for testing. The remaining 80% are used for training.

`random_state=42` makes the random split repeatable.

## Step 5 – Create the model

```python
model = LinearRegression()
```

This creates a Linear Regression model object.

At this point, it has not learned the coefficients from our dataset yet.

## Step 6 – Train the model using fit()

```python
model.fit(X_train, y_train)
```

This is the training step.

The model receives:
- Five input features from `X_train`.
- The known final marks from `y_train`.

It learns the coefficients and intercept that best fit the training examples under the least-squares objective.

## Step 7 – Make predictions for the test data

```python
test_predictions = model.predict(X_test)
```

The model uses the input columns in `X_test` to estimate final marks.

We compare these estimates with `y_test`, the actual marks for those held-out records.

## Step 8 – Evaluate the model

```python
mae = mean_absolute_error(y_test, test_predictions)
mse = mean_squared_error(y_test, test_predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, test_predictions)
```

Understand these measurements:

| Metric | Meaning | General interpretation |
|---|---|---|
| MAE | Mean Absolute Error | Average absolute error in marks; lower is generally better |
| MSE | Mean Squared Error | Average squared error; larger mistakes have more influence |
| RMSE | Root Mean Squared Error | Error expressed back in marks; lower is generally better |
| R² | R-squared | Measures how well predictions explain variation in the target |

R² is not a percentage accuracy score. It can be negative when a model performs worse on the test data than a simple baseline that predicts the test target mean.

These metrics are only estimates of performance on this small held-out sample.

## Step 9 – View learned coefficients

```python
for feature, coefficient in zip(FEATURES, model.coef_):
    print(feature, coefficient)

print("Intercept:", model.intercept_)
```

- `model.coef_` contains the coefficient for each feature.
- `model.intercept_` contains the intercept.

The coefficient order matches the feature order used when training.

Use the coefficients to discuss how the model represents each input. Do not interpret them as proof that changing one factor causes a student's marks to change.

## Step 10 – Ask the user for new input

The program asks:

```text
Study hours per day:
Attendance percentage (0-100):
Previous marks (0-100):
Assignments completed:
Sleep hours per day:
```

Try these example values:

```text
Study hours per day: 6
Attendance percentage (0-100): 80
Previous marks (0-100): 65
Assignments completed: 7
Sleep hours per day: 7
```

The program creates a new one-row DataFrame:

```python
new_student = pd.DataFrame([values], columns=FEATURES)
```

Why use a DataFrame?

The new input must have the same feature names and column order that the model received during training.

## Step 11 – Predict using predict()

```python
predicted_marks = model.predict(new_student)[0]
```

`predict()` applies the learned equation to the new student's five values.

The program displays the calculated estimate:

```text
========== PREDICTION RESULT ==========
Estimated final marks: calculated value / 100
=======================================
```

The exact result is calculated when you run the program. It is not a fixed value written into the Python file.

---

# 13. What is the difference between Simple and Multiple Linear Regression?

| Simple Linear Regression | Multiple Linear Regression |
|---|---|
| Uses one input feature | Uses two or more input features |
| One coefficient for the input feature | One coefficient for each input feature |
| Example: study hours → final marks | Example: five student details → final marks |
| Basic equation: `y = b0 + b1*x` | Equation contains multiple input terms |

Both are used to predict numerical values.

# 14. Important terms recap

| Term | Meaning |
|---|---|
| Regression | Predicting a numerical value |
| Multiple Linear Regression | Regression using multiple input features |
| Dataset | Collection of example records |
| Observation | One row in the dataset |
| Feature | An input column |
| Target | The value the model must predict |
| X | Input feature columns |
| y | Target column |
| Coefficient | Learned number associated with an input feature |
| Intercept | Learned starting value in the equation |
| Training | Learning from example data |
| Testing | Checking predictions on held-out data |
| `fit()` | Trains the model |
| `predict()` | Predicts for new input |
| MAE | Average absolute prediction error |
| MSE | Average squared prediction error |
| RMSE | Square root of MSE |
| R² | Measure of fit against target variation |

# 15. Practice assignments

1. Run the program with the example values.
2. Keep all inputs the same and increase only study hours.
3. Keep all inputs the same and change attendance.
4. Change previous marks and compare the prediction.
5. Add five new example records to the CSV and retrain the model.
6. Remove one feature from `FEATURES` and observe how the model changes. Remember to keep the feature selection and prediction input consistent.
7. Compare the MAE and R² values after changing the dataset.

# 16. Important limitations

- The dataset is small and illustrative. It is only for learning the workflow.
- Real student performance depends on many factors not represented here.
- Correlation does not prove causation. A learned coefficient does not prove that changing a feature will cause a particular change in marks.
- Linear Regression assumes a linear relationship in the form used by the model. Real-world relationships may be more complicated.
- Ordinary Linear Regression does not automatically restrict predictions to the range 0–100.
- A small test set can produce unstable evaluation results. A real application needs more representative data and careful validation.

---

## Final learning summary

You have built a Multiple Linear Regression project using only a CSV file and a Python script.

```text
CSV file
   |
   v
Load data using pandas
   |
   v
Select multiple features (X)
and target (y)
   |
   v
Split training and testing data
   |
   v
Create LinearRegression()
   |
   v
Train using fit()
   |
   v
Evaluate the model
   |
   v
Ask user for new values
   |
   v
Predict using predict()
   |
   v
Display estimated final marks
```

**The key difference from Simple Linear Regression:** instead of learning from one input feature, the model learns from multiple input features together to estimate one numerical target.
