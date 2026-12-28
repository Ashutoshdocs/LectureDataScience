# Lesson 3: Logistic Regression with scikit-learn

**Goal:** do the same job as Lesson 2 with **scikit-learn**, a popular machine-learning library.

It is still logistic regression. The difference is that the library does the training for you.

## Part A: the short version

```bash
python logistic_regression_basic.py
```

The important lines are:

```python
model = make_pipeline(StandardScaler(), LogisticRegression())

model.fit(X, y)                    # learn from the examples
model.predict(new_student)         # get the class: 0 or 1
model.predict_proba(new_student)   # get the probability of each class
```

| Lesson 2 (we wrote it) | Lesson 3 (scikit-learn) |
|---|---|
| Scale with mean and standard deviation | `StandardScaler()` |
| Sigmoid, loss, training loop | `model.fit(X, y)` |
| Our probability function | `model.predict_proba(X)` |
| Compare with 0.5 | `model.predict(X)` |

A **pipeline** joins steps together. Here it scales the data, then classifies it. New students are scaled the same way automatically.

`predict_proba` returns two numbers for each student: the probability of class 0, then of class 1. They add up to 1.

## Part B: the interactive version

```bash
python logistic_regression_interactive.py
```

This works like Lesson 2. Add students, watch the graph change, then type `n` to predict a new one.

![Probability map from scikit-learn, with softer colours than Lesson 2](../images/sklearn_result.png)

## Why is the answer different from Lesson 2?

Both lessons start with the same three students. Now ask both about CGPA `6.5`, IQ `105`:

| | Probability of placement |
|---|---:|
| Lesson 2 | 90.7% |
| Lesson 3 | 67.6% |

Neither one is a bug. scikit-learn uses **regularization** by default: it adds a penalty for large weights, which stops the model from being too confident. With only three students, being less confident is sensible.

The setting `C` controls this. A smaller `C` means a stronger penalty and a more cautious model.

## Experiments

**A.** In `logistic_regression_interactive.py`, set `C = 100`. Predict CGPA `6.5`, IQ `105`.

<details><summary>Answer</summary>

About 88.8%, much closer to Lesson 2, because the penalty is now weak.
</details>

**B.** Set `C = 0.01`. Look at the three training students.

<details><summary>Answer</summary>

All three get almost the same probability, about 0.66 to 0.67, so even the student who was not placed is predicted as placed. The penalty is so strong that the model barely uses CGPA and IQ. Too much caution is also bad. (The boundary may also disappear from the graph, because no point in it reaches 0.5.)
</details>

**C.** Set `C` back to `1.0`. Add CGPA `9`, IQ `130`, placed `0`, and compare with experiment B in Lesson 2.

<details><summary>Answer</summary>

This model also becomes unsure, with all probabilities between about 0.4 and 0.6.
</details>

## What a real project needs

We only checked the model on the students it learned from. That is like giving an exam with the same questions you practised. A real project would also:

- use much more data that represents the people it is about
- keep some data hidden, and test the model on it (`train_test_split`)
- measure more than accuracy, for example with precision and recall
- think about fairness before using a model to make decisions about people

## Check yourself

1. What does `fit` do?
2. What is the difference between `predict` and `predict_proba`?
3. Why does scikit-learn give a less confident answer than Lesson 2?

<details><summary>Answers</summary>

1. It learns the weights from the examples.
2. `predict` gives the class. `predict_proba` gives the probability of each class.
3. Because of regularization, which penalizes large weights.
</details>

## Where to go next

Try [scikit-learn's breast cancer dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html). It has 569 real examples with two classes, so you can practise `train_test_split` properly.

**Back:** [Lesson 2](../2_logistic_from_scratch/) | [Main page](../README.md)
