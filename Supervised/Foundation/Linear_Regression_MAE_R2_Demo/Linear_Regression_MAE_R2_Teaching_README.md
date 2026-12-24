# Linear Regression, MAE and R² --- Beginner Teaching Guide

This practical teaches three connected ideas:

1.  **Linear Regression** learns a relationship from historical data.
2.  The trained model uses that relationship to predict a new value.
3.  **MAE and R²** evaluate how close the predictions are to actual
    values.

We will predict a student's exam score from the number of hours studied.

------------------------------------------------------------------------

## 1. Understand the dataset

    Study hours (X)   Actual exam score (Y)
  ----------------- -----------------------
                  1                      40
                  2                      50
                  3                      60
                  4                      70
                  5                      80

-   `X` is the input feature: study hours.
-   `Y` is the target: actual exam score.

Linear Regression learns a straight-line relationship between X and Y.

## 2. Understand the Linear Regression formula

The equation of a straight line is:

$$
\\hat{Y} = mX + c
$$

Where:

-   \\(X\\) = input value (study hours)
-   \\(\\hat{Y}\\) = predicted value (exam score)
-   \\(m\\) = slope
-   \\(c\\) = intercept

For this example, the points follow an exact straight line, so the
learned equation is:

$$
\\hat{Y} = 10X + 30
$$

This means every extra study hour increases the predicted score by 10
points, and the line predicts 30 points at zero study hours.

### Predict a score for 6 study hours

$$
\\hat{Y} = 10(6)+30 = 90
$$

The predicted score is **90**.

## 3. How did the model get the slope and intercept?

For this perfectly straight-line example, we can calculate the slope
using two points:

$$
m = \\frac{Y_2-Y_1}{X_2-X_1}
$$

Using the first and last rows:

$$
m = \\frac{80-40}{5-1}=\\frac{40}{4}=10
$$

Now calculate the intercept using the first row:

$$
Y=mX+c
$$

$$
40=10(1)+c
$$

$$
c=30
$$

Therefore:

$$
\\boxed{\\hat{Y}=10X+30}
$$

**Important:** This two-point calculation works because every row in
this example lies exactly on the same line. In real datasets, points are
usually not perfectly aligned. Linear Regression uses **Ordinary Least
Squares (OLS)** to find the line that minimizes the sum of squared
residuals across the training examples:

$$
SSE = \\sum_{i=1}^{n}(y_i-\\hat{y}_i)^2
$$

------------------------------------------------------------------------

## 4. Actual values and predicted values

-   **Actual value:** the known answer in the dataset.
-   **Predicted value:** the value estimated by the model.

To learn the metrics, use this example of imperfect predictions:

  Student     Actual   Predicted
  --------- -------- -----------
  A               40          42
  B               50          47
  C               60          65
  D               70          68
  E               80          76

These are illustrative predictions for the metric calculations. They are
not the predictions from the exact straight-line model in Sections 1--3.

------------------------------------------------------------------------

## 5. What is MAE?

**MAE means Mean Absolute Error.**

MAE tells us the average size of the prediction errors. It ignores
whether a prediction is too high or too low.

### Formula

$$
\\boxed{\\mathrm{MAE} =
\\frac{1}{n}\\sum_{i=1}^{n}|y_i-\\hat{y}_i|}
$$

Where:

-   \\(n\\) = number of examples
-   \\(y_i\\) = actual value for row \\(i\\)
-   \\(\\hat{y}\_i\\) = predicted value for row \\(i\\)
-   \\(\|y_i-\\hat{y}\_i\|\\) = absolute error for row \\(i\\)

### Step 1: Calculate the error

$$
\\mathrm{Error} = \\mathrm{Actual} - \\mathrm{Predicted}
$$

For Student A:

$$
40-42=-2
$$

The prediction was 2 points higher than the actual score.

### Step 2: Calculate absolute error

Absolute value removes the negative sign:

$$
\\mathrm{Absolute\\ Error}=|\\mathrm{Actual}-\\mathrm{Predicted}|
$$

For Student A:

$$
|40-42|=2
$$

### Step 3: Calculate all absolute errors

  Student       Actual   Predicted   Absolute error
  ----------- -------- ----------- ----------------
  A                 40          42                2
  B                 50          47                3
  C                 60          65                5
  D                 70          68                2
  E                 80          76                4
  **Total**                                  **16**

### Step 4: Calculate the average

There are five examples:

$$
\\mathrm{MAE}=\\frac{2+3+5+2+4}{5}
$$

$$
\\mathrm{MAE}=\\frac{16}{5}=3.2
$$

**Interpretation:** predictions are 3.2 exam-score points away from the
actual scores on average.

### Why is MAE = 0 the best?

If every prediction is exact:

    Actual   Predicted   Absolute error
  -------- ----------- ----------------
        40          40                0
        50          50                0
        60          60                0
        70          70                0
        80          80                0

$$
\\mathrm{MAE}=\\frac{0+0+0+0+0}{5}=0
$$

There is no prediction error. Therefore, **MAE = 0 is perfect**.

-   MAE cannot be negative.
-   Lower MAE is better when comparing models on the same target and
    evaluation data.
-   MAE uses the same unit as the target: here, exam-score points.

------------------------------------------------------------------------

## 6. What is R²?

**R² is called R-squared or the coefficient of determination.**

R² compares the model's squared prediction errors with the variation in
the actual values around their mean. It measures how the model performs
compared with a baseline that predicts the actual mean for every
evaluated example.

### Formula

$$
\\boxed{R^2=1-\\frac{SS_{res}}{SS_{tot}}}
$$

Residual sum of squares:

$$
SS_{res}=\\sum_{i=1}^{n}(y_i-\\hat{y}_i)^2
$$

Total sum of squares:

$$
SS_{tot}=\\sum_{i=1}^{n}(y_i-\\bar{y})^2
$$

Where:

-   \\(y_i\\) = actual value for row \\(i\\)
-   \\(\\hat{y}\_i\\) = predicted value for row \\(i\\)
-   \\(\\bar{y}\\) = mean of all actual values
-   \\(SS\_{res}\\) = sum of squared prediction errors
-   \\(SS\_{tot}\\) = sum of squared differences between actual values
    and their mean

### Step 1: Calculate the mean of actual values

Actual values:

``` text
40, 50, 60, 70, 80
```

$$
\\bar{y}=\\frac{40+50+60+70+80}{5}=60
$$

### Step 2: Calculate SSres

Subtract predicted from actual, then square each difference.

    Actual   Predicted   Actual − Predicted   Squared error
  -------- ----------- -------------------- ---------------
        40          42                   -2               4
        50          47                    3               9
        60          65                   -5              25
        70          68                    2               4
        80          76                    4              16
                                  **Total**          **58**

$$
SS_{res}=4+9+25+4+16=58
$$

### Step 3: Calculate SStot

Subtract the mean from each actual value, then square each difference.

    Actual   Mean   Actual − Mean   Squared difference
  -------- ------ --------------- --------------------
        40     60             -20                  400
        50     60             -10                  100
        60     60               0                    0
        70     60              10                  100
        80     60              20                  400
                        **Total**             **1000**

$$
SS_{tot}=400+100+0+100+400=1000
$$

### Step 4: Calculate R²

$$
R^2=1-\\frac{SS_{res}}{SS_{tot}}
$$

Substitute the values:

$$
R^2=1-\\frac{58}{1000}
$$

$$
R^2=1-0.058=0.942
$$

**Interpretation:** the model's squared error is 94.2% lower than the
squared error from predicting the actual mean for every example in this
evaluation set.

### Why is R² = 1 the best?

If every prediction is exact:

$$
SS_{res}=0
$$

Then:

$$
R^2=1-\\frac{0}{1000}=1
$$

**R² = 1 means perfect predictions on the evaluated data**, provided the
actual values have some variation.

    R² value General meaning
  ---------- -----------------------------------------------------
           1 Perfect predictions on the evaluated data
       0.942 Squared error is 94.2% lower than the mean baseline
           0 Same squared error as predicting the actual mean
     Below 0 Worse than predicting the actual mean

R² is **not** the percentage of predictions that are correct. It can be
negative, and it does not prove that one variable causes another.

------------------------------------------------------------------------

## 7. MAE vs R²

  -----------------------------------------------------------------------
  MAE                                 R²
  ----------------------------------- -----------------------------------
  Measures average absolute           Compares squared prediction error
  prediction error                    with the mean baseline

  Lower is better                     Higher is better

  Best value = 0                      Best value = 1

  Has the target's unit               Has no unit

  Cannot be negative                  Can be negative
  -----------------------------------------------------------------------

Remember:

-   **MAE = 0:** no prediction error.
-   **R² = 1:** perfect predictions on the evaluated data.

Use both metrics together. MAE explains average error in the target's
units; R² describes performance relative to the mean baseline.

------------------------------------------------------------------------

## 8. Python demonstration using Linear Regression

Install scikit-learn:

``` bash
python -m pip install scikit-learn
```

Create a file named `linear_regression_metrics.py`:

``` python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Historical data
X = [[1], [2], [3], [4], [5]]
y = [40, 50, 60, 70, 80]

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Show what the model learned
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Predict scores
predicted = model.predict(X)

# Display actual and predicted values
print("Actual:", y)
print("Predicted:", predicted)

# Calculate evaluation metrics
mae = mean_absolute_error(y, predicted)
r2 = r2_score(y, predicted)

print("MAE:", mae)
print("R2:", r2)

# Predict for a new student who studies 6 hours
new_prediction = model.predict([[6]])
print("Prediction for 6 study hours:", new_prediction[0])
```

Expected output (rounded):

``` text
Slope: 10.0
Intercept: 30.0
Actual: [40, 50, 60, 70, 80]
Predicted: [40. 50. 60. 70. 80.]
MAE: 0.0
R2: 1.0
Prediction for 6 study hours: 90.0
```

### Why are MAE = 0 and R² = 1 here?

All five training examples follow the exact straight line:

$$
Y=10X+30
$$

Linear Regression learns that line, so its predictions match the
training values exactly.

**Teaching note:** these metrics are calculated on the same examples
used to train the model. This demonstrates the calculations, but does
not tell us how well the model will perform on unseen students. For a
real project, split the data into training and test sets, train on the
training set, and calculate MAE and R² on the test set.

------------------------------------------------------------------------

## 9. What if the historical data is not perfectly linear?

Consider another dataset:

    Study hours   Actual score
  ------------- --------------
              1             42
              2             49
              3             63
              4             68
              5             82

These points do not all lie on one exact straight line.

Linear Regression uses **Ordinary Least Squares (OLS)** to find the line
that minimizes the sum of squared residuals:

$$
SSE=\\sum_{i=1}^{n}(y_i-\\hat{y}_i)^2
$$

We provide historical examples, and the algorithm learns the slope and
intercept that best fit the training data according to this objective.

------------------------------------------------------------------------

## 10. Final classroom recap

Ask students:

1.  **What is Linear Regression?** It learns a straight-line
    relationship to predict a numerical value.
2.  **What is slope?** The change in predicted output for a one-unit
    increase in the input.
3.  **What is intercept?** The predicted output when the input is zero.
4.  **What is MAE?** The average absolute difference between actual and
    predicted values.
5.  **Why is MAE = 0 best?** Every prediction is exact.
6.  **What is R²?** A comparison of model squared error against the
    mean-prediction baseline.
7.  **Why is R² = 1 best?** The model has zero residual error on the
    evaluated data.
8.  **Can R² be negative?** Yes. The model can perform worse than
    predicting the actual mean.
9.  **Do MAE and R² train the model?** No. They evaluate its
    predictions.

### The most important lesson

**Linear Regression learns the relationship. Prediction uses the learned
relationship. MAE and R² evaluate how good those predictions are.**

-   Historical data → train the model.
-   Trained model → make predictions.
-   Actual values + predictions → calculate MAE and R².
