# MAE and R²: Gradually Improve a Linear Regression Model

A practical, beginner-friendly teaching project with **exactly two files**:

- `mae_r2_demo.py` — the Python program
- `README.md` — the complete teaching guide

The demo uses Linear Regression and lets students improve predictions step by step. After every improvement, it recalculates **MAE** and **R²**, so students can see:

- MAE moving down towards **0**
- R² moving up towards **1**

The program also includes a perfect-prediction demonstration so students can see exactly why MAE = 0 and R² = 1 represent a perfect fit on the evaluated examples.

---

## 1. Learning objectives

By the end of this practical, students should be able to:

1. Explain actual values and predicted values.
2. Calculate an error for each prediction.
3. Calculate absolute error.
4. Calculate MAE manually and with scikit-learn.
5. Calculate R² manually and with scikit-learn.
6. Explain why MAE = 0 is ideal.
7. Explain why R² = 1 is ideal.
8. Observe how improving predictions changes MAE and R².
9. Understand that MAE and R² measure different things.

## 2. Project structure

```text
MAE_R2_Gradual_Improvement_Demo/
├── mae_r2_demo.py
└── README.md
```

## 3. Install the required libraries

Open a terminal in this project folder.

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy pandas scikit-learn
```

### Linux / Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas scikit-learn
```

Run the practical:

```bash
python mae_r2_demo.py
```

## 4. First understand the two columns

The program uses a small set of actual exam scores.

| Student | Actual score | Predicted score |
|---|---:|---:|
| A | 50 | 40 |
| B | 60 | 52 |
| C | 70 | 62 |
| D | 80 | 75 |
| E | 90 | 82 |

**Actual score** is the known answer.

**Predicted score** is what our model estimates.

The model is not perfect at the beginning. The practical lets you improve the predicted values and measure the change.

## 5. What is an error?

For every row:

$$
\\mathrm{Error} = \\mathrm{Actual} - \\mathrm{Predicted}
$$

Example:

```text
Actual score    = 50
Predicted score = 40

Error = 50 - 40
Error = 10
```

The model predicted 10 points too low.

If the prediction is too high:

```text
Actual score    = 60
Predicted score = 65

Error = 60 - 65
Error = -5
```

The negative sign tells us the prediction was 5 points too high.

## 6. What is absolute error?

For MAE, we remove the negative sign. This is called the absolute value.

$$
\\mathrm{Absolute\\ Error} = |\\mathrm{Actual} - \\mathrm{Predicted}|
$$

Examples:

```text
|50 - 40| = 10
|60 - 65| = 5
```

Absolute errors are never negative.

## 7. How to calculate MAE manually

**MAE means Mean Absolute Error.**

It is the average of all absolute prediction errors.

$$
\\boxed{\\mathrm{MAE} =
\\frac{1}{n}\\sum_{i=1}^{n}|y_i-\\hat{y}_i|}
$$

Where:

- \(n\) = number of examples
- \(y_i\) = actual value for row \(i\)
- \(\hat{y}_i\) = predicted value for row \(i\)
- \(|y_i-\hat{y}_i|\) = absolute error for row \(i\)

### Worked example

| Student | Actual | Predicted | Absolute error |
|---|---:|---:|---:|
| A | 50 | 40 | 10 |
| B | 60 | 52 | 8 |
| C | 70 | 62 | 8 |
| D | 80 | 75 | 5 |
| E | 90 | 82 | 8 |
| **Total** | | | **39** |

There are 5 examples.

$$
\\mathrm{MAE} = \\frac{10+8+8+5+8}{5}
$$

$$
\\mathrm{MAE} = \\frac{39}{5} = 7.8
$$

**Interpretation:** the predictions are 7.8 score points away from the actual scores on average.

### Why is MAE = 0 the best?

Imagine the model predicts every score exactly:

| Actual | Predicted | Absolute error |
|---:|---:|---:|
| 50 | 50 | 0 |
| 60 | 60 | 0 |
| 70 | 70 | 0 |
| 80 | 80 | 0 |
| 90 | 90 | 0 |

$$
\\mathrm{MAE} = \\frac{0+0+0+0+0}{5}=0
$$

There is no prediction error. Therefore, **MAE = 0 is perfect**.

- MAE cannot be negative.
- Lower MAE is better when comparing the same target and evaluation data.
- MAE is in the same unit as the target. Here, it is exam-score points.

## 8. How to calculate R² manually

**R² is called R-squared or the coefficient of determination.**

It compares the model's squared prediction errors with the variation in the actual values around their mean.

$$
\\boxed{R^2 = 1 - \\frac{SS_{res}}{SS_{tot}}}
$$

Residual sum of squares:

$$
SS_{res} = \\sum_{i=1}^{n}(y_i-\\hat{y}_i)^2
$$

Total sum of squares:

$$
SS_{tot} = \\sum_{i=1}^{n}(y_i-\\bar{y})^2
$$

Where:

- \(y_i\) = actual value
- \(\hat{y}_i\) = predicted value
- \(\bar{y}\) = mean of the actual values
- \(SS_{res}\) = sum of squared prediction errors
- \(SS_{tot}\) = total variation of actual values around their mean

### R² calculation using the first example

Actual values:

```text
50, 60, 70, 80, 90
```

Step 1: Calculate the actual mean.

$$
\\bar{y} = \\frac{50+60+70+80+90}{5}=70
$$

Step 2: Calculate the residual sum of squares using the initial predictions.

| Actual | Predicted | Actual - Predicted | Squared error |
|---:|---:|---:|---:|
| 50 | 40 | 10 | 100 |
| 60 | 52 | 8 | 64 |
| 70 | 62 | 8 | 64 |
| 80 | 75 | 5 | 25 |
| 90 | 82 | 8 | 64 |
| | | | **317** |

Therefore:

$$
SS_{res}=100+64+64+25+64=317
$$

Step 3: Calculate total sum of squares.

| Actual | Mean | Actual - Mean | Squared difference |
|---:|---:|---:|---:|
| 50 | 70 | -20 | 400 |
| 60 | 70 | -10 | 100 |
| 70 | 70 | 0 | 0 |
| 80 | 70 | 10 | 100 |
| 90 | 70 | 20 | 400 |
| | | | **1000** |

Therefore:

$$
SS_{tot}=400+100+0+100+400=1000
$$

Step 4: Calculate R².

$$
R^2=1-\\frac{317}{1000}
$$

$$
R^2=1-0.317=0.683
$$

**Interpretation:** this prediction set has an R² of 0.683. Its squared error is 31.7% lower than the error from predicting the actual mean for every row.

### Why is R² = 1 the best?

If every prediction is exactly equal to its actual value:

$$
SS_{res}=0
$$

Then:

$$
R^2=1-\\frac{0}{SS_{tot}}=1
$$

Therefore, **R² = 1 is a perfect fit** when the actual values have nonzero variation.

Important:

- R² = 1 means perfect predictions on the evaluated data.
- R² = 0 means the model has the same squared error as predicting the actual mean.
- R² below 0 means the model has more squared error than predicting the actual mean.
- R² is not the percentage of predictions that are correct.
- R² has no unit.

## 9. Why do we need both MAE and R²?

| Metric | What it tells us | Ideal value |
|---|---|---:|
| MAE | Average size of prediction errors | 0 |
| R² | Performance relative to the mean baseline | 1 |

MAE tells us the average error in score points.

R² tells us how much the model's squared error improves on the mean baseline.

Use both metrics together. A good model generally has a low MAE and a high R², but interpret them in the context of the target and evaluation dataset.

## 10. The gradual improvement demo

When you run the Python file, the program starts with intentionally imperfect predictions.

It then shows:

1. **Round 0 — Initial predictions:** calculate the starting MAE and R².
2. **Round 1 — Improve predictions:** the program suggests moving each prediction closer to its actual value. You can accept the suggested values or enter your own.
3. **Round 2 — Improve again:** calculate the metrics again.
4. **Round 3 — Improve again:** calculate the metrics again.
5. **Perfect prediction:** the program demonstrates exact predictions and displays MAE = 0 and R² = 1.

After each round, compare the metric values. As the predictions get closer to actual values, MAE should decrease and R² should generally increase.

### Important teaching clarification

The improvement rounds are a **controlled metric demonstration**. They edit the prediction values to teach how evaluation metrics react. They are not additional training of a real model.

The program also trains a real `LinearRegression` model and displays its predictions and metrics separately. A real model should be improved by changing its features, data quality, model design, or training process—not by secretly replacing test predictions with their known answers.

The perfect-prediction round is an illustration of the mathematical best case, not a claim that a real model will achieve perfect results on unseen data.

## 11. Classroom exercises

1. Calculate the first student's absolute error by hand.
2. Calculate the initial MAE without Python.
3. Calculate the mean of the actual scores.
4. Calculate \(SS_{res}\) and \(SS_{tot}\).
5. Calculate the initial R² manually.
6. Run the program and compare your manual calculations with Python.
7. In the improvement rounds, enter predictions that are closer to the actual values.
8. Observe whether MAE decreases and R² increases.
9. Explain why exact predictions give MAE = 0 and R² = 1.
10. Explain why a perfect score in this demonstration does not prove that a real model will generalize perfectly.

## 12. Key instructor summary

Ask students these questions:

- **MAE = 0:** What does this mean? Every prediction is exactly equal to its actual value.
- **R² = 1:** What does this mean? The model has zero residual sum of squares and perfectly matches the actual values on this evaluation set.
- **Which metric should be lower?** MAE.
- **Which metric should be higher?** R².
- **Can R² be negative?** Yes.
- **Can MAE be negative?** No.
- **Does R² = 0.8 mean 80% of predictions are correct?** No.

The key lesson:

> MAE measures the average size of the errors. R² measures the model's squared-error performance relative to the mean baseline. Perfect predictions produce MAE = 0 and R² = 1 when the actual target values have variation.

---
**End of practical.**
