# Logistic Regression – Complete Beginner-Friendly Python Practical

This practical teaches **Logistic Regression for binary classification** using a student placement example.

You will start with only **3 training records**, run the model, add more student records through terminal input, retrain the model, and see how the probability regions and decision boundary change on the graph.

The Python implementation is written from scratch using NumPy and Matplotlib. It does not use `scikit-learn`, so you can see the actual calculations.

---

## 1. What problem are we solving?

Imagine a college wants to predict whether a student will get placed.

We provide two input features:

| Feature | Meaning |
|---|---|
| `CGPA` | Student's CGPA |
| `IQ` | Student's IQ |

Our target/output is:

| Output | Meaning |
|---:|---|
| `1` | Placement |
| `0` | No placement |

This is a **binary classification** problem because there are only two possible classes.

A sample training record looks like this:

```text
CGPA = 8.0
IQ = 120
Placement = 1
```

The model learns from examples where the actual placement result is already known. After training, we can give it a new student's CGPA and IQ and ask it to estimate the probability of placement.

## 2. Why not Linear Regression?

Linear Regression predicts a continuous number, such as house price or salary.

But our target is a class: placement or no placement. We want an output that can be interpreted as a probability between 0 and 1.

Logistic Regression solves this classification problem by taking a linear score and passing it through the **Sigmoid function**.

## 3. The complete flow

```text
Training data (CGPA, IQ, Placement)
                 |
                 v
        Calculate linear score
          z = w0 + w1*x1 + w2*x2
                 |
                 v
          Apply Sigmoid
        p = 1 / (1 + e^(-z))
                 |
                 v
       Predicted probability
             0 to 1
                 |
                 v
       Apply threshold (0.5)
          /             \
       p >= 0.5         p < 0.5
          |                 |
          v                 v
     Placement (1)     No placement (0)
```

## 4. Understand the mathematics step by step

### Step 1 – Calculate a linear score

Logistic Regression begins with a linear equation:

\[
z = w_0 + w_1x_1 + w_2x_2
\]

Where:

- \(x_1\) = CGPA
- \(x_2\) = IQ
- \(w_0\) = bias/intercept
- \(w_1\) = CGPA weight
- \(w_2\) = IQ weight

The weights are learned from the training data.

The score `z` can be any real number: negative, zero, or positive. It is **not yet a probability**.

### Step 2 – Apply the Sigmoid function

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

The Sigmoid function converts the score into a value between 0 and 1.

| Linear score (z) | Approximate sigmoid probability |
|---:|---:|
| -5 | 0.007 |
| -2 | 0.119 |
| 0 | 0.500 |
| 2 | 0.881 |
| 5 | 0.993 |

Interpretation:

- Probability near `0` means the model favors class 0.
- Probability near `1` means the model favors class 1.
- Probability `0.5` is the usual decision boundary.

### Step 3 – Convert probability into a class

We use a threshold of `0.5` in this demo:

```python
if probability >= 0.5:
    prediction = 1
else:
    prediction = 0
```

Example:

```text
Probability = 0.82
Prediction  = 1 (Placement)

Probability = 0.23
Prediction  = 0 (No placement)
```

The threshold is a choice. In real applications, it can be changed depending on the cost of false positives and false negatives.

### Step 4 – How does the model learn its weights?

The model starts with initial weights and calculates probabilities for the training examples.

It then compares the predicted probabilities with the actual labels using **Binary Cross-Entropy Loss**:

\[
L=-\frac{1}{m}\sum_{i=1}^{m}
\left[
y_i\log(p_i)+(1-y_i)\log(1-p_i)
\right]
\]

Where:

- \(m\) = number of training examples
- \(y_i\) = actual label (0 or 1)
- \(p_i\) = predicted probability

The training process tries to reduce this loss.

For this model, the gradient for the weights is:

\[
\frac{\partial L}{\partial W}
=\frac{1}{m}X^T(P-Y)
\]

The update is:

\[
W_{\text{new}}=W_{\text{old}}-\alpha
\frac{\partial L}{\partial W}
\]

Here, \(\alpha\) is the learning rate.

**In simple words:** calculate probabilities, measure the prediction error using loss, calculate how the weights should change, and update the weights. Repeat this process for many epochs.

### Step 5 – Why do we standardize CGPA and IQ?

CGPA may be between 0 and 10, while IQ may be around 70 to 150. Their scales are different.

The demo standardizes each feature:

\[
x_{\text{scaled}}=\frac{x-\text{mean}}{\text{standard deviation}}
\]

This helps gradient descent work with features on comparable scales.

The graph and terminal inputs still use the original CGPA and IQ values.

## 5. Logistic Regression vs Perceptron

The Perceptron Trick from the previous practical is useful for understanding how a linear decision boundary can move. Logistic Regression uses a different learning objective.

| Concept | Perceptron | Logistic Regression |
|---|---|---|
| Linear score | Weighted sum | Weighted sum |
| Output | Hard class | Probability |
| Function | Step function | Sigmoid |
| Learning approach | Perceptron update | Loss minimization, commonly gradient descent |
| Main objective | Correctly classify points | Minimize logistic loss |

Both use a linear score, but Logistic Regression gives a probability estimate and learns by minimizing a loss function.

---

## 6. Install Python dependencies

Use Python 3.9 or later.

```bash
python -m pip install numpy matplotlib
```

No `scikit-learn` installation is required.

## 7. Create the Python file

Create a file named:

```text
logistic_regression_demo.py
```

Copy the complete code below into it.

## 8. Complete Python code – run and enter your own data

**Important:** The program starts with only 3 records. It then asks whether you want to add another student. Enter the student's CGPA, IQ, and actual placement result. The model trains again and displays an updated graph.

```python
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# LOGISTIC REGRESSION FROM SCRATCH
# Dataset: CGPA, IQ -> Placement (0 or 1)
# ============================================================

def sigmoid(z):
    """Convert any real-valued score into a probability between 0 and 1."""
    z = np.clip(z, -500, 500)  # Avoid numerical overflow
    return 1 / (1 + np.exp(-z))


def train_logistic_regression(X, y, learning_rate=0.1, epochs=5000):
    """
    Train logistic regression using gradient descent.

    X contains two columns: CGPA and IQ.
    y contains binary labels: 0 or 1.
    """
    # Standardize features so CGPA and IQ are on comparable scales.
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std[std == 0] = 1
    X_scaled = (X - mean) / std

    # Add a column of ones for the bias/intercept.
    X_bias = np.c_[np.ones(len(X_scaled)), X_scaled]

    # Start all weights at zero.
    weights = np.zeros(X_bias.shape[1])

    # Gradient descent: repeatedly reduce binary cross-entropy loss.
    for epoch in range(epochs):
        z = X_bias @ weights
        probabilities = sigmoid(z)

        # Average gradient across all training examples.
        gradient = (X_bias.T @ (probabilities - y)) / len(y)
        weights -= learning_rate * gradient

    return weights, mean, std


def predict_probability(cgpa, iq, weights, mean, std):
    """Return probability of placement for one student."""
    student = np.array([cgpa, iq], dtype=float)
    student_scaled = (student - mean) / std
    student_bias = np.r_[1.0, student_scaled]
    return float(sigmoid(student_bias @ weights))


def show_graph(X, y, weights, mean, std, title="Logistic Regression"):
    """Plot training points and the 0.5 probability decision boundary."""
    cgpa_values = np.linspace(
        max(0, X[:, 0].min() - 1),
        min(10, X[:, 0].max() + 1),
        200
    )
    iq_values = np.linspace(
        max(0, X[:, 1].min() - 15),
        X[:, 1].max() + 15,
        200
    )

    xx, yy = np.meshgrid(cgpa_values, iq_values)

    grid = np.c_[xx.ravel(), yy.ravel()]
    grid_scaled = (grid - mean) / std
    grid_bias = np.c_[np.ones(len(grid_scaled)), grid_scaled]
    probabilities = sigmoid(grid_bias @ weights).reshape(xx.shape)

    plt.figure(figsize=(9, 6))

    # Background shows the model's estimated placement probability.
    filled = plt.contourf(
        xx, yy, probabilities,
        levels=np.linspace(0, 1, 11),
        alpha=0.25
    )
    plt.colorbar(filled, label="Predicted placement probability")

    # Probability 0.5 is the classification boundary.
    plt.contour(
        xx, yy, probabilities,
        levels=[0.5],
        colors="red",
        linewidths=2
    )

    for label, color, marker, name in [
        (0, "blue", "x", "No placement (0)"),
        (1, "green", "o", "Placement (1)")
    ]:
        mask = y == label
        plt.scatter(
            X[mask, 0], X[mask, 1],
            c=color, marker=marker, s=120,
            label=name, edgecolors="black" if marker == "o" else None
        )

    plt.xlabel("CGPA")
    plt.ylabel("IQ")
    plt.title(title + "\nRed line = probability 0.5 decision boundary")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def print_training_results(X, y, weights, mean, std):
    print("\n========== TRAINING RESULTS ==========")
    print("Weights [bias, CGPA weight, IQ weight]:")
    print(np.round(weights, 4))

    print("\nActual vs predicted:")
    for features, actual in zip(X, y):
        probability = predict_probability(
            features[0], features[1], weights, mean, std
        )
        predicted = 1 if probability >= 0.5 else 0
        print(
            f"CGPA={features[0]:.1f}, IQ={features[1]:.1f} | "
            f"Actual={actual} | Probability={probability:.3f} | "
            f"Predicted={predicted}"
        )


def main():
    # --------------------------------------------------------
    # STARTER DATA: only three examples to begin with.
    # You will add more examples through the terminal below.
    # --------------------------------------------------------
    X = np.array([
        [8.0, 120.0],  # Placement
        [7.0, 110.0],  # Placement
        [5.0,  90.0]   # No placement
    ], dtype=float)

    y = np.array([1, 1, 0], dtype=float)

    print("=" * 60)
    print("LOGISTIC REGRESSION - STUDENT PLACEMENT DEMO")
    print("=" * 60)
    print("Features: CGPA and IQ")
    print("Target: 1 = Placement, 0 = No placement")
    print("\nStarter records:")
    for row, label in zip(X, y):
        print(f"CGPA={row[0]}, IQ={row[1]}, Placement={int(label)}")

    while True:
        # Both classes are required for a useful binary classifier.
        if len(np.unique(y)) < 2:
            print("\nPlease add at least one example from the other class.")
        else:
            weights, mean, std = train_logistic_regression(X, y)
            print_training_results(X, y, weights, mean, std)
            show_graph(X, y, weights, mean, std,
                       title=f"Training data: {len(X)} students")

        answer = input(
            "\nDo you want to add another training student? (y/n): "
        ).strip().lower()

        if answer not in ("y", "yes"):
            break

        try:
            cgpa = float(input("Enter student's CGPA (0 to 10): "))
            iq = float(input("Enter student's IQ: "))
            placement = int(input("Actual placement? Enter 1 or 0: "))

            if not 0 <= cgpa <= 10:
                print("CGPA must be between 0 and 10. Record not added.")
                continue
            if placement not in (0, 1):
                print("Placement must be 0 or 1. Record not added.")
                continue

            X = np.vstack([X, [cgpa, iq]])
            y = np.append(y, placement)
            print("Student added. The model will now train again.")

        except ValueError:
            print("Invalid input. Please enter numeric values.")

    # Final fit on all examples entered by the user.
    if len(np.unique(y)) < 2:
        print("\nCannot train: the dataset must contain both class 0 and class 1.")
        return

    weights, mean, std = train_logistic_regression(X, y)
    print_training_results(X, y, weights, mean, std)
    show_graph(X, y, weights, mean, std, title="Final trained model")

    print("\n========== TEST A NEW STUDENT ==========")
    try:
        new_cgpa = float(input("Enter new student's CGPA (0 to 10): "))
        new_iq = float(input("Enter new student's IQ: "))

        if not 0 <= new_cgpa <= 10:
            print("CGPA must be between 0 and 10.")
            return

        probability = predict_probability(
            new_cgpa, new_iq, weights, mean, std
        )

        print(f"\nProbability of placement: {probability:.2%}")

        if probability >= 0.5:
            print("Prediction: PLACEMENT (class 1)")
        else:
            print("Prediction: NO PLACEMENT (class 0)")

        print("\nRemember: this is a tiny teaching dataset, not a real hiring model.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()

```

## 9. Run the practical

```bash
python logistic_regression_demo.py
```

The program will:

1. Start with three sample students.
2. Train Logistic Regression.
3. Print the weights and predictions.
4. Display a probability graph and decision boundary.
5. Ask whether you want to add another student.
6. If you enter `y`, request CGPA, IQ, and actual placement (0 or 1).
7. Add that record and train again.
8. Continue until you enter `n`.
9. Ask for a new student's CGPA and IQ.
10. Display the predicted placement probability and final class.

## 10. Example terminal interaction

```text
Do you want to add another training student? (y/n): y
Enter student's CGPA (0 to 10): 9
Enter student's IQ: 130
Actual placement? Enter 1 or 0: 1

Student added. The model will now train again.
```

Then the model retrains using all four records and opens an updated graph.

At the end:

```text
========== TEST A NEW STUDENT ==========
Enter new student's CGPA (0 to 10): 6.5
Enter new student's IQ: 105

Probability of placement: ...
Prediction: ...
```

The probability is calculated by the trained model; it is not hardcoded.

## 11. What should you observe in the graph?

The graph shows:

- Green circles: actual placement students (`1`).
- Blue crosses: actual no-placement students (`0`).
- Background shading: model's predicted placement probability.
- Red line: the `0.5` probability decision boundary.

When you add a new labeled student and retrain, the weights and probability regions may change. The graph helps you observe how new training information affects the learned boundary.

## 12. Classroom experiments

### Experiment A – Add a positive example

Try adding:

```text
CGPA = 9
IQ = 130
Placement = 1
```

Observe the updated boundary.

### Experiment B – Add a negative example

Try adding:

```text
CGPA = 4
IQ = 80
Placement = 0
```

Observe the probability regions again.

### Experiment C – Add a surprising example

Try adding:

```text
CGPA = 9
IQ = 130
Placement = 0
```

This conflicts with the earlier high-CGPA/high-IQ placement examples. Discuss why the model may adjust its weights and why real-world data can contain exceptions.

### Experiment D – Change the classification threshold

Find this line in the code:

```python
predicted = 1 if probability >= 0.5 else 0
```

Try changing `0.5` to `0.7`.

Discuss how the predicted classes change even though the learned probabilities remain the same.

## 13. Important teaching points

- Logistic Regression is used for classification, despite the word "Regression" in its name.
- The linear equation calculates a score, not a probability.
- Sigmoid converts the score into a probability.
- A threshold converts the probability into a class.
- Binary Cross-Entropy measures how well predicted probabilities match actual labels.
- Gradient Descent updates weights to reduce the loss.
- More representative training examples can help the model learn a better boundary.
- Three examples are enough to demonstrate the code flow, but not enough to build a reliable real-world placement model.

## 14. Limitations of this teaching demo

- This is a tiny illustrative dataset, not a real placement dataset.
- It uses two features and binary labels.
- It uses a fixed learning rate and a fixed number of training epochs.
- It does not include train/test splitting, validation, regularization, or production model evaluation.
- The probability is the model's estimate based on the supplied examples, not a guarantee of placement.
- A straight decision boundary may not represent a complex non-linear dataset well.

**Final takeaway:** Perceptron helps us understand the movement of a linear boundary. Logistic Regression takes the linear score, converts it to a probability using Sigmoid, and learns weights by minimizing Binary Cross-Entropy Loss.
