# Logistic Regression — a small teaching project

## The purpose of this project

Imagine a learning platform wants to estimate whether a learner is **Ready** or **Not ready** for an assessment. It has two pieces of information:

- how many hours the learner studies each day
- the learner's practice-test score

The output has only two possible classes: `0 = Not ready` and `1 = Ready`.

This is a **classification** problem. We choose Logistic Regression because it is a simple, explainable starting point for a two-class problem. It gives a probability estimate as well as a class prediction. It is useful when a roughly linear boundary between the two classes is a reasonable first assumption.

This is a teaching example with invented data. It must not be used to judge real learners.

## Project contents

```text
logistic_regression_classroom/
├── README.md
└── logistic_regression_demo.py
```

## Run the demo

```bash
python -m pip install numpy scikit-learn
python logistic_regression_demo.py
```

The program uses **8 training examples**, then asks you to enter one new example. It also offers a noise experiment.

## 1. Understand the data before the algorithm

| Example | Study hours/day | Practice score | Actual class |
|---:|---:|---:|---|
| 1 | 1.0 | 35 | Not ready (0) |
| 2 | 1.5 | 42 | Not ready (0) |
| 3 | 2.0 | 48 | Not ready (0) |
| 4 | 2.5 | 55 | Not ready (0) |
| 5 | 3.0 | 60 | Not ready (0) — deliberately borderline |
| 6 | 3.5 | 68 | Ready (1) |
| 7 | 4.0 | 72 | Ready (1) |
| 8 | 4.5 | 80 | Ready (1) |

`X` contains the input features. `y` contains the correct answers (labels). The model is not given a rule such as “score above 60 means ready.” It is given examples and their labels and must learn a relationship.

**Important:** eight rows are deliberately used to make the learning process visible. They are far too few to support a trustworthy real-world model or a meaningful train/test split.

## 2. How does a machine actually learn?

The computer does not understand what “ready” means. It performs numerical calculations using the examples.

### Step A — Start with inputs and known answers

For each example, the input is a pair:

```text
[study hours, practice score]
```

The label is either `0` or `1`. During training, the model can compare its current probability with that known label.

### Step B — Scale the inputs

Study hours are small numbers, while practice scores are larger numbers. `StandardScaler` transforms each feature using:

```text
scaled value = (value - feature mean) / feature standard deviation
```

This does not change the order of the examples or their labels. It puts the two input columns on comparable numerical scales, which helps the optimizer work sensibly.

### Step C — Calculate a score

Logistic Regression learns one coefficient for each feature and an intercept:

```text
z = intercept + (coefficient 1 × scaled study hours)
                 + (coefficient 2 × scaled practice score)
```

The coefficients describe how the inputs contribute to the score. The model learns these values from the examples; we do not manually set the correct values.

### Step D — Convert the score to a probability

The sigmoid function maps any score to a number between 0 and 1:

```text
probability = 1 / (1 + e^(-z))
```

- a large positive score gives a probability close to 1
- a large negative score gives a probability close to 0
- a score of 0 gives a probability of 0.5

The probability is the model's estimate for class 1 (`Ready`).

### Step E — Compare the probability with the actual label

If the actual label is `1`, a high predicted probability is desirable. If the actual label is `0`, a low predicted probability is desirable.

Logistic Regression uses **log loss** (also called binary cross-entropy) to measure how well the probabilities match the labels. Confident wrong predictions receive a larger penalty than uncertain predictions.

### Step F — Adjust the coefficients and repeat

The training algorithm adjusts the coefficients and intercept to reduce log loss. It repeats this optimization until it converges or reaches its iteration limit.

In this project, scikit-learn performs those numerical optimization steps inside:

```python
model.fit(X, y)
```

So `fit` means: use the input examples `X` and known answers `y` to learn the model parameters.

## 3. Read the code in execution order

### Imports

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
```

- `numpy`: stores the input table and labels as arrays.
- `LogisticRegression`: the classification algorithm.
- `StandardScaler`: scales feature columns.
- `make_pipeline`: connects preprocessing and model training into one workflow.

### The input table and labels

```python
X = np.array([...])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1])
```

`X` has 8 rows and 2 columns. Each row is one example. `y` has 8 labels: one answer for each row. The order matters: `y[0]` is the answer for `X[0]`.

### Build the pipeline

```python
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(C=1.0, max_iter=1000, random_state=42)
)
```

The pipeline means:

1. learn scaling information from the training data and scale the features
2. pass the scaled features into Logistic Regression

`C` controls regularization strength inversely: **smaller `C` means stronger regularization**. Regularization discourages very large coefficients and can help reduce overfitting. `max_iter` is the maximum number of optimization iterations allowed.

### Train

```python
model.fit(X, y)
```

The pipeline first fits the scaler, transforms `X`, and then fits Logistic Regression using the transformed values and `y`.

### Predict a new example

```python
new_example = np.array([[2.8, 58]])
probabilities = model.predict_proba(new_example)
predicted_class = model.predict(new_example)
```

The input has double brackets because scikit-learn expects a 2D table: rows are examples and columns are features.

`predict_proba` returns probabilities in class order. Here, column 0 is `P(Not ready)` and column 1 is `P(Ready)`. The two probabilities add up to 1.

`predict` returns the selected class. With the default binary decision threshold, it chooses class 1 when its probability is at least 0.5; otherwise it chooses class 0.

## 4. What is a decision boundary?

The decision boundary is where the model is exactly at the class decision threshold. With a default threshold of 0.5, this corresponds to a score of `z = 0`. With two input features, the boundary is a straight line in the scaled feature space.

The model does not draw a line by randomly guessing. Its learned coefficients and intercept define the line. Changing the training examples or regularization can change those values and therefore move the boundary.

## 5. How does Logistic Regression handle noise?

**Noise** is unwanted variation or imperfect information in the training data. In this small example, the noise experiment deliberately changes one training label while leaving its two feature values unchanged.

There are several kinds of noise:

- **Label noise:** the recorded answer is wrong. Example: a learner is labelled `Ready` when the correct label should be `Not ready`.
- **Measurement noise:** an input is recorded inaccurately. Example: the practice score is entered as 80 instead of 60.
- **Natural overlap:** two examples with similar inputs can genuinely have different outcomes because important factors are missing.

### What happens in the experiment?

The program trains one model on the original labels. It then flips one label, trains another model, and compares probabilities for two fixed examples.

You should observe that the predictions can change. The model has no built-in knowledge that the changed label is a mistake. It treats the label as training information and tries to fit it along with the other examples.

### Does regularization remove noise?

No. Regularization is not a noise detector. It discourages overly large coefficients, which can make a model less sensitive to some patterns in a tiny dataset. But it cannot identify a wrong label or repair an incorrect measurement.

Better ways to manage noisy data include checking data collection, correcting known errors, investigating unusual examples, using representative samples, and evaluating on separate data. Do not delete an unusual example just because it disagrees with the model; it may be a valid case.

## 6. Experiments for learners

Run the program again for each experiment.

1. **Change the new learner input.** Try `[1.5, 42]`, then `[4.0, 72]`. Compare the probabilities.
2. **Try a borderline input.** Try `[2.8, 58]`. Is the probability close to 0.5 or far from it?
3. **Run the noise experiment.** Observe how changing one label affects the two probabilities.
4. **Change `C`.** Try `C=0.1`, then `C=10`. Smaller `C` applies stronger regularization; larger `C` applies weaker regularization. Compare the learned coefficients and probabilities.
5. **Change a feature value.** Change one practice score in `X`, then rerun. Remember that changing the data changes what the model can learn.

Before each run, write down what you expect. Then compare your expectation with the output.

## 7. What this project does not prove

- It does not prove that study hours or practice scores cause readiness.
- It does not produce a reliable real-world assessment model.
- It does not show trustworthy accuracy on unseen data; eight examples are too few for that.
- A probability such as 90% is not a guarantee that the prediction is correct.

A real project needs substantially more representative examples, a held-out test set, suitable metrics such as precision and recall, checks for class imbalance and bias, and ongoing monitoring.

## Quick recap

| Term | Simple meaning |
|---|---|
| Feature | An input used to make a prediction |
| Label | The known answer for a training example |
| `fit()` | Learn parameters from examples and labels |
| Coefficient | Learned weight for an input feature |
| Intercept | Learned starting value of the score |
| `z` | Weighted score before sigmoid |
| Sigmoid | Converts the score into a probability |
| Log loss | Measures how wrong the predicted probabilities are |
| Regularization | Discourages excessively large coefficients |
| Noise | Imperfect, incorrect, or naturally variable data |
| `predict_proba()` | Returns probabilities for each class |
| `predict()` | Returns the predicted class |
| Pipeline | Runs scaling and classification as one workflow |

## Check your understanding

1. Why is this a classification problem rather than a normal numerical prediction problem?
2. What does `X` contain? What does `y` contain?
3. Why do we scale study hours and practice scores?
4. Does `fit()` predict a new learner, or learn from the training examples?
5. What is the difference between `predict()` and `predict_proba()`?
6. Why can one incorrect label affect the learned boundary?
7. Does regularization automatically find and remove noisy rows?
8. Why are eight examples not enough to claim the model is accurate?

### Suggested answers

1. The target is one of two classes: Ready or Not ready.
2. `X` contains feature values; `y` contains the known class labels.
3. Their numerical ranges differ; scaling puts them on comparable scales.
4. `fit()` learns model parameters from the training data.
5. `predict()` returns a class; `predict_proba()` returns class probabilities.
6. The model uses every supplied label as evidence while optimizing its parameters.
7. No. Regularization limits coefficient size; it is not a data-cleaning mechanism.
8. The sample is tiny and cannot represent the variety of real cases or support a meaningful independent evaluation.
