# Linear Regression: MAE and R² Teaching Practical

A beginner-friendly, hands-on Python project to teach **Mean Absolute Error (MAE)** and **R² Score (Coefficient of Determination)** using Linear Regression, a CSV dataset, interactive user input, and Matplotlib graphs.

## 1. Learning objectives

By completing this practical, students will be able to:

1. Understand how Linear Regression learns a relationship between an input feature and a target.
2. Load a CSV file using pandas.
3. Train a `LinearRegression` model using scikit-learn.
4. Predict a value from user-provided input.
5. Calculate and interpret MAE.
6. Calculate and interpret R².
7. Read a scatter plot, regression line, and residual-error graph.
8. Understand why MAE and R² measure different aspects of model performance.

## 2. Project structure

```text
Linear_Regression_MAE_R2_Demo/
├── data/
│   └── student_scores.csv
├── train.py
├── requirements.txt
└── README.md
```

## 3. What is the dataset?

The CSV contains example student study hours and exam scores.

| Feature | Meaning |
|---|---|
| `study_hours` | Number of hours studied |
| `exam_score` | Exam score out of 100; this is the target |

The values are illustrative teaching data, not a real student record. The model learns a simple relationship between study hours and exam score.

## 4. Install Python libraries

Open a terminal in the project folder.

### Windows

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Linux / Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 5. Run the practical

```bash
python train.py
```

The script will:

1. Read `data/student_scores.csv`.
2. Display the dataset.
3. Split the data into training and test sets.
4. Train a Linear Regression model using the training data.
5. Predict the test-set scores.
6. Calculate MAE and R² using the test-set predictions.
7. Display the regression graph and residual graph.
8. Ask you to enter study hours and predict an exam score.

## 6. Understand the train/test split

We do not evaluate a model only on the same rows used to train it. The script reserves part of the dataset for testing.

- **Training data:** examples the model uses to learn.
- **Testing data:** unseen examples used to estimate how well the model performs.

`test_size=0.25` means 25% of the rows are used for testing and 75% for training. `random_state=42` makes the split repeatable.

## 7. What is MAE?

**MAE = Mean Absolute Error.**

MAE tells us the average size of the prediction error, ignoring whether the prediction was too high or too low.

$$
\mathrm{MAE} = \frac{1}{n}\sum_{i=1}^{n}\left|y_i-\hat{y}_i\right|
$$

Where:

- \(n\) = number of evaluated examples
- \(y_i\) = actual target value for example \(i\)
- \(\hat{y}_i\) = predicted target value for example \(i\)
- \(\left|y_i-\hat{y}_i\right|\) = absolute prediction error for example \(i\)

### Example

Suppose actual scores are:

```text
Actual:    60, 70, 80
Predicted: 58, 74, 77
```

Absolute errors:

```text
|60 - 58| = 2
|70 - 74| = 4
|80 - 77| = 3
```

Therefore:

$$
\mathrm{MAE} = \frac{2+4+3}{3} = \frac{9}{3} = 3
$$

**Interpretation:** the predictions are off by 3 score points on average.

### Important points about MAE

- MAE is always zero or positive.
- MAE = 0 means predictions are exactly correct for the evaluated rows.
- Lower MAE is generally better when comparing models on the same target and test data.
- MAE uses the same unit as the target. Here, it is measured in exam-score points.
- MAE does not tell us whether errors are mostly above or below actual values.

## 8. What is R²?

**R² = R-squared = Coefficient of Determination.**

R² compares the model's squared prediction errors with the variation in the actual target values. On the evaluated dataset, its reference baseline predicts the mean of the actual target values in that dataset.

$$
R^2 = 1 - \frac{\mathrm{SS}_{\mathrm{res}}}{\mathrm{SS}_{\mathrm{tot}}}
$$

where

$$
\mathrm{SS}_{\mathrm{res}} = \sum_{i=1}^{n}(y_i-\hat{y}_i)^2
$$

and

$$
\mathrm{SS}_{\mathrm{tot}} = \sum_{i=1}^{n}(y_i-\bar{y})^2
$$

Therefore, the expanded formula is

$$
R^2 = 1 -
\frac{\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}
{\sum_{i=1}^{n}(y_i-\bar{y})^2}
$$

Where:

- \(y_i\) = actual target value for example \(i\)
- \(\hat{y}_i\) = predicted target value for example \(i\)
- \(\bar{y}\) = mean of the actual target values in the evaluated dataset
- \(\mathrm{SS}_{\mathrm{res}}\) = residual sum of squares (the model's squared errors)
- \(\mathrm{SS}_{\mathrm{tot}}\) = total sum of squares (variation around the actual target mean)

### How to interpret R²

| R² value | General interpretation |
|---:|---|
| 1.0 | Perfect predictions on the evaluated data |
| 0.8 | The model reduces squared error by 80% compared with predicting the test-set mean |
| 0.0 | Same squared error as predicting the test-set mean |
| Below 0 | Higher squared error than predicting the test-set mean |

R² is **not the percentage of predictions that are correct**. It can be negative on test data, and it does not prove that one variable causes another.

## 9. MAE vs R²

| MAE | R² |
|---|---|
| Measures average absolute prediction error | Measures performance relative to a mean baseline |
| Same unit as the target | Unitless |
| Lower is generally better | Higher is generally better |
| Easy to explain as average error | Useful for understanding explained variation |
| Does not square large errors | Uses squared errors |

**Teaching example:** A model can have a low MAE but a modest R² if the target values have very little variation. Always interpret metrics with the target scale and dataset context.

## 10. Understand the graphs

The script creates two Matplotlib figures.

### Graph 1: Actual data and regression line

- Dots show the observed dataset.
- The line shows the fitted Linear Regression relationship.
- The line represents the model's predicted score for each study-hours value.

### Graph 2: Residual errors

A residual is:

\[
Residual = Actual - Predicted
\]

- A residual above zero means the model predicted too low.
- A residual below zero means the model predicted too high.
- A residual near zero means the prediction was close.
- A visible pattern in residuals can indicate that a straight-line model is missing some structure.

The residual graph includes a horizontal zero line. It plots test-set residuals against predicted scores.

## 11. Try user-input predictions

After the metrics and graphs, the program asks:

```text
Enter study hours to predict an exam score:
```

Example:

```text
Enter study hours to predict an exam score: 6.5
```

The program uses the trained model's `predict()` method to estimate the score. The result is a model estimate, not a guaranteed exam result. The script warns if the entered value is outside the dataset's observed study-hours range because that is extrapolation.

## 12. Important code concepts

| Code | Purpose |
|---|---|
| `pd.read_csv()` | Loads CSV data |
| `train_test_split()` | Creates training and testing subsets |
| `LinearRegression()` | Creates the regression model |
| `model.fit(X_train, y_train)` | Learns from training data |
| `model.predict(X_test)` | Predicts test-set values |
| `mean_absolute_error()` | Calculates MAE |
| `r2_score()` | Calculates R² |
| `model.coef_` | Displays the learned slope |
| `model.intercept_` | Displays the learned intercept |
| `plt.scatter()` | Draws observed points |
| `plt.plot()` | Draws the regression line |

## 13. Classroom exercises

1. Run the program without changing anything. Record MAE and R².
2. Predict the exam score for 2, 5, and 8 study hours.
3. Add a few rows to the CSV and rerun the model. Do the metrics change?
4. Change `test_size=0.25` to `test_size=0.30`. Compare the metrics.
5. Change `random_state=42` to another number. Why can the test metrics change?
6. Compare a prediction inside the observed range with one outside it.
7. Explain why MAE is in score points but R² has no unit.

## 14. Instructor talking points

- The model learns a line; it does not memorize a rule that guarantees an outcome.
- MAE answers: **“On average, how far are our predictions from the actual values?”**
- R² answers: **“How much does this model improve over using the mean as a baseline, relative to the variation in the target?”**
- Evaluate both metrics on data not used for fitting.
- A high R² does not prove causation, fairness, or reliable performance on every future dataset.
- Metrics can vary with the train/test split, dataset size, outliers, and the target's variation.

## 15. Troubleshooting

### `ModuleNotFoundError: No module named 'sklearn'`

```bash
python -m pip install scikit-learn
```

### `ModuleNotFoundError: No module named 'matplotlib'`

```bash
python -m pip install matplotlib
```

### CSV file not found

Run `python train.py` from the project folder, and confirm that this file exists:

```text
data/student_scores.csv
```

### Graph window does not appear

Make sure Matplotlib installed correctly. In notebook or remote server environments, a graphical display may not be available. Run the practical in a local desktop Python environment or configure a supported plotting backend.

---
**End of practical.** Teach the intuition first, then the formulas, and finally connect each metric to the output printed by the Python program.
