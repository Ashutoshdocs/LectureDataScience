# Logistic Regression – Beginner-Friendly Python Practical

This practical teaches **Logistic Regression for binary classification** using a student placement example.

You will:

1. Start with only **3 training records**.
2. Train a Logistic Regression model.
3. Understand the linear score, sigmoid function, probability, and decision threshold.
4. Add more student records through the terminal.
5. Retrain the model and observe how the graph changes.
6. Implement Logistic Regression from scratch with NumPy.
7. Repeat the practical using Scikit-learn.

The practical has two implementations:

- **Part 1:** NumPy + Matplotlib — understand how Logistic Regression learns.
- **Part 2:** Scikit-learn — use the ready-made machine-learning implementation.

---

# Part 1 – Logistic Regression from scratch

## 1. What problem are we solving?

Imagine a college wants to predict whether a student will get placed.

We use two input features:

| Feature | Meaning |
|---|---|
| `CGPA` | Student's CGPA |
| `IQ` | Student's IQ |

The target/output is:

| Output | Meaning |
|---:|---|
| `1` | Placement |
| `0` | No placement |

This is a **binary classification** problem because there are two possible classes.

Example training record:

```text
CGPA = 8.0
IQ = 120
Placement = 1
```

The model learns from examples where the actual placement result is known. After training, we can provide a new student's CGPA and IQ and ask the model to estimate the probability of placement.

## 2. Why not Linear Regression?

Linear Regression predicts a continuous value, such as house price or salary.

Here, our target is a class: placement or no placement. We want an output that can be interpreted as a probability between 0 and 1.

Logistic Regression takes a linear score and passes it through the **Sigmoid function** to produce a probability.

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
        Predicted probability (0 to 1)
                 |
                 v
         Apply threshold (0.5)
             /          \
        p >= 0.5       p < 0.5
           |              |
           v              v
      Placement (1)  No placement (0)
```

## 4. Understand the mathematics step by step

### Step 1 – Calculate a linear score

Logistic Regression starts with a linear equation:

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

| Linear score (`z`) | Approximate sigmoid probability |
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

This practical uses a threshold of `0.5`:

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

It compares the predicted probabilities with the actual labels using **Binary Cross-Entropy Loss**:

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

The weight update is:

\[
W_{\text{new}}=W_{\text{old}}-\alpha
\frac{\partial L}{\partial W}
\]

Here, \(\alpha\) is the learning rate.

**In simple words:** calculate probabilities, measure the prediction error using loss, calculate how the weights should change, and update the weights. Repeat this process over many iterations.

### Step 5 – Why do we standardize CGPA and IQ?

CGPA may be between 0 and 10, while IQ may be around 70 to 150. Their numeric scales are different.

The practical standardizes each feature:

\[
x_{\text{scaled}}=
\frac{x-\text{mean}}{\text{standard deviation}}
\]

This puts the features on comparable scales and helps gradient descent optimize the weights.

The graph and terminal inputs still use the original CGPA and IQ values.

## 5. Logistic Regression vs Perceptron

The Perceptron Trick is useful for understanding how a linear decision boundary can move. Logistic Regression uses a different learning objective.

| Concept | Perceptron | Logistic Regression |
|---|---|---|
| Linear score | Weighted sum | Weighted sum |
| Output | Hard class | Probability |
| Function | Step function | Sigmoid |
| Learning approach | Perceptron update | Loss minimization, commonly gradient descent |
| Main objective | Correctly classify points | Minimize logistic loss |

Both use a linear score, but Logistic Regression gives a probability estimate and learns by minimizing a loss function.

## 6. Install Python dependencies

Use Python 3.9 or later.

```bash
python -m pip install numpy matplotlib
```

No `scikit-learn` installation is required for Part 1.

## 7. Create the Python file

Create a file named:

```text
logistic_regression_demo.py
```

Copy the complete code below into it.

## 8. Complete Python code – Logistic Regression from scratch

The program starts with only 3 records. It then asks whether you want to add another student. Enter the student's CGPA, IQ, and actual placement result. The model trains again and displays an updated graph.

```python
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# LOGISTIC REGRESSION FROM SCRATCH
# Dataset: CGPA, IQ -> Placement (0 or 1)
# ============================================================

def sigmoid(z):
    """Convert a score into a probability between 0 and 1."""
    z = np.clip(z, -500, 500)  # Avoid numerical overflow
    return 1 / (1 + np.exp(-z))


def train_logistic_regression(X, y, learning_rate=0.1, epochs=5000):
    """
    Train logistic regression using gradient descent.

    X contains two columns: CGPA and IQ.
    y contains binary labels: 0 or 1.
    """

    # Standardize features so CGPA and IQ use comparable scales.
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
            label=name,
            edgecolors="black" if marker == "o" else None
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
            f"Actual={int(actual)} | Probability={probability:.3f} | "
            f"Predicted={predicted}"
        )


def main():
    # --------------------------------------------------------
    # STARTER DATA: only three examples.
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
            show_graph(
                X, y, weights, mean, std,
                title=f"Training data: {len(X)} students"
            )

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

The model retrains using all four records and opens an updated graph.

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

When you add a new labeled student and retrain, the weights and probability regions may change.

## 12. Classroom experiments

### Experiment A – Add a positive example

```text
CGPA = 9
IQ = 130
Placement = 1
```

Observe the updated boundary.

### Experiment B – Add a negative example

```text
CGPA = 4
IQ = 80
Placement = 0
```

Observe the probability regions again.

### Experiment C – Add a surprising example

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
- It uses a fixed learning rate and a fixed number of training iterations.
- It does not include train/test splitting, validation, regularization, or production model evaluation.
- The probability is the model's estimate based on the supplied examples, not a guarantee of placement.
- A straight decision boundary may not represent a complex non-linear dataset well.

**Part 1 takeaway:** Perceptron helps us understand the movement of a linear boundary. Logistic Regression takes the linear score, converts it to a probability using Sigmoid, and learns weights by minimizing Binary Cross-Entropy Loss.

---

# Part 2 – Logistic Regression using Scikit-learn

In Part 1, we implemented Logistic Regression ourselves using NumPy. We wrote the Sigmoid function, calculated gradients, and updated weights.

Now we will use **Scikit-learn**, a popular Python machine-learning library. Scikit-learn already provides a Logistic Regression implementation, so we can focus on preparing data, training the model, making predictions, and evaluating results.

## 15. Why use Scikit-learn?

With the manual implementation, we write the learning algorithm. With Scikit-learn, we use an existing implementation.

| Task | Manual NumPy implementation | Scikit-learn |
|---|---|---|
| Sigmoid calculation | We write it | Handled internally |
| Loss calculation | We write it | Handled internally |
| Weight optimization | We write it | Built-in solver |
| Training | Our training loop | `model.fit(X, y)` |
| Class prediction | Our prediction code | `model.predict()` |
| Probability | Our Sigmoid calculation | `model.predict_proba()` |

Scikit-learn is not a different algorithm. It is a library that provides an implementation of Logistic Regression.

## 16. Install Scikit-learn

```bash
python -m pip install numpy matplotlib scikit-learn
```

Check the installation:

```bash
python -c "import sklearn; print(sklearn.__version__)"
```

## 17. Understand the four important Scikit-learn steps

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X, y)

prediction = model.predict([[6.5, 105]])
probability = model.predict_proba([[6.5, 105]])
```

| Code | Meaning |
|---|---|
| `LogisticRegression()` | Create a Logistic Regression model |
| `model.fit(X, y)` | Train the model using features and known labels |
| `model.predict()` | Predict the class: 0 or 1 |
| `model.predict_proba()` | Return the probability for each class |

Remember:

- `X` contains input features, such as CGPA and IQ.
- `y` contains the actual answers, such as placement 0 or 1.
- `fit()` learns model parameters from the examples.
- `predict()` returns a class.
- `predict_proba()` returns probabilities in class order, which can be checked using `model.classes_`.

## 18. Basic Scikit-learn example – start with only 3 records

Create a file named:

```text
logistic_regression_sklearn.py
```

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Step 1: Three training examples
# Columns: CGPA, IQ
X = np.array([
    [8.0, 120.0],
    [7.0, 110.0],
    [4.0,  80.0]
])

# 1 = Placement, 0 = No Placement
y = np.array([1, 1, 0])

# Step 2: Create a model.
# Scaling helps because CGPA and IQ use different numeric ranges.
model = make_pipeline(
    StandardScaler(),
    LogisticRegression()
)

# Step 3: Train the model
model.fit(X, y)

# Step 4: Inspect the learned parameters
logistic_model = model.named_steps["logisticregression"]

print("Classes:", logistic_model.classes_)
print("Intercept:", logistic_model.intercept_)
print("Coefficients:", logistic_model.coef_)

# Step 5: Predict a new student
new_student = np.array([[6.5, 105.0]])

prediction = model.predict(new_student)
probabilities = model.predict_proba(new_student)

print("\nNew student:", new_student[0])
print("Predicted class:", prediction[0])
print("Class probabilities:", probabilities[0])

# Show which probability belongs to which class
for class_label, probability in zip(
    logistic_model.classes_, probabilities[0]
):
    print(f"Probability of class {class_label}: {probability:.2%}")
```

Run it:

```bash
python logistic_regression_sklearn.py
```

**What to observe:** The model learns its coefficients during `fit()`. The values printed are learned parameters, not values that we manually supplied. Because this is only three records, the prediction is only a demonstration.

## 19. Interactive Scikit-learn practical – add your own students

This version starts with three records and asks whether you want to add another student. Every time you add a student, the model is trained again using all the records entered so far.

Create:

```text
logistic_regression_sklearn_interactive.py
```

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# --------------------------------------------------
# STEP 1: Start with three training records
# Columns: CGPA, IQ
# Target: 1 = Placement, 0 = No Placement
# --------------------------------------------------

X = np.array([
    [8.0, 120.0],
    [7.0, 110.0],
    [4.0,  80.0]
])

y = np.array([1, 1, 0])


# --------------------------------------------------
# STEP 2: Create and train the Scikit-learn model
# --------------------------------------------------

def train_model(X, y):
    if len(np.unique(y)) < 2:
        print("Training needs examples from both class 0 and class 1.")
        return None

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    )

    model.fit(X, y)
    return model


# --------------------------------------------------
# STEP 3: Display predictions for training records
# --------------------------------------------------

def show_training_results(model, X, y):
    predictions = model.predict(X)
    probabilities = model.predict_proba(X)
    logistic_model = model.named_steps["logisticregression"]

    print("\n========== TRAINING RESULTS ==========")

    for i in range(len(X)):
        print(
            f"CGPA={X[i][0]:.1f}, IQ={X[i][1]:.1f} | "
            f"Actual={y[i]} | "
            f"Predicted={predictions[i]} | "
            f"Probabilities={np.round(probabilities[i], 3)}"
        )

    print("\nClasses:", logistic_model.classes_)
    print("Learned coefficients:", logistic_model.coef_)
    print("Learned intercept:", logistic_model.intercept_)


# --------------------------------------------------
# STEP 4: Plot data and probability decision boundary
# --------------------------------------------------

def show_graph(model, X, y):
    x_min = max(0, X[:, 0].min() - 1)
    x_max = min(10, X[:, 0].max() + 1)

    y_min = X[:, 1].min() - 15
    y_max = X[:, 1].max() + 15

    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, 150),
        np.linspace(y_min, y_max, 150)
    )

    grid = np.c_[xx.ravel(), yy.ravel()]
    probabilities = model.predict_proba(grid)

    # Find the column representing class 1.
    logistic_model = model.named_steps["logisticregression"]
    class_one_index = list(logistic_model.classes_).index(1)

    placement_probability = probabilities[:, class_one_index]
    placement_probability = placement_probability.reshape(xx.shape)

    plt.figure(figsize=(8, 6))

    contour = plt.contourf(
        xx, yy, placement_probability,
        levels=np.linspace(0, 1, 11),
        alpha=0.3
    )

    plt.colorbar(contour, label="Probability of placement")

    # The red line is where probability equals 0.5.
    plt.contour(
        xx, yy, placement_probability,
        levels=[0.5],
        colors="red",
        linewidths=2
    )

    plt.scatter(
        X[y == 1, 0], X[y == 1, 1],
        color="green", marker="o", s=100,
        label="Placement (1)"
    )

    plt.scatter(
        X[y == 0, 0], X[y == 0, 1],
        color="blue", marker="x", s=100,
        label="No Placement (0)"
    )

    plt.xlabel("CGPA")
    plt.ylabel("IQ")
    plt.title("Scikit-learn Logistic Regression")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# --------------------------------------------------
# STEP 5: Keep accepting new training records
# --------------------------------------------------

print("LOGISTIC REGRESSION USING SCIKIT-LEARN")
print("Enter actual training labels: 1 = Placement, 0 = No Placement")

while True:
    print(f"\nTotal training records: {len(X)}")

    model = train_model(X, y)

    if model is not None:
        show_training_results(model, X, y)
        show_graph(model, X, y)

    answer = input(
        "\nDo you want to add another student? (y/n): "
    ).strip().lower()

    if answer not in ("y", "yes"):
        break

    try:
        cgpa = float(input("Enter CGPA (0 to 10): "))
        iq = float(input("Enter IQ: "))
        placement = int(input("Enter actual placement (1 or 0): "))

        if not 0 <= cgpa <= 10:
            print("CGPA must be between 0 and 10. Record not added.")
            continue

        if placement not in (0, 1):
            print("Placement must be 0 or 1. Record not added.")
            continue

        X = np.vstack([X, [cgpa, iq]])
        y = np.append(y, placement)

        print("Student added. The model will train again.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")


# --------------------------------------------------
# STEP 6: Train final model and predict a new student
# --------------------------------------------------

model = train_model(X, y)

if model is not None:
    print("\n========== FINAL MODEL ==========")
    show_training_results(model, X, y)
    show_graph(model, X, y)

    print("\n========== PREDICT A NEW STUDENT ==========")

    try:
        cgpa = float(input("Enter new student's CGPA: "))
        iq = float(input("Enter new student's IQ: "))

        if not 0 <= cgpa <= 10:
            print("CGPA must be between 0 and 10.")
        else:
            new_student = np.array([[cgpa, iq]])

            predicted_class = model.predict(new_student)[0]
            probabilities = model.predict_proba(new_student)[0]
            logistic_model = model.named_steps["logisticregression"]

            print("\nPredicted class:", predicted_class)

            for class_label, probability in zip(
                logistic_model.classes_, probabilities
            ):
                print(
                    f"Probability of class {class_label}: "
                    f"{probability:.2%}"
                )

            if predicted_class == 1:
                print("Prediction: PLACEMENT")
            else:
                print("Prediction: NO PLACEMENT")

    except ValueError:
        print("Please enter valid numeric values.")
```

Run:

```bash
python logistic_regression_sklearn_interactive.py
```

### Example of adding data

```text
Do you want to add another student? (y/n): y
Enter CGPA (0 to 10): 9
Enter IQ: 130
Enter actual placement (1 or 0): 1

Student added. The model will train again.
```

The graph is regenerated using the expanded dataset. The final section then asks for a new student's CGPA and IQ and predicts the class and probabilities.

## 20. What does Scikit-learn do internally?

When you execute:

```python
model.fit(X, y)
```

Scikit-learn performs the optimization process internally:

1. Receives the training features and labels.
2. Applies the preprocessing steps in the pipeline (`StandardScaler` in our example).
3. Initializes model parameters.
4. Optimizes the Logistic Regression coefficients using its configured solver.
5. Stores the learned parameters in the trained model.

The default `LogisticRegression` uses the LBFGS solver and L2 regularization. Its internal optimization is therefore not exactly the same as the simple gradient-descent loop from Part 1.

## 21. Understand the graph

The interactive practical displays:

- Green circles: actual placement records.
- Blue crosses: actual no-placement records.
- Background shading: predicted probability of placement.
- Red line: the 0.5 probability boundary.

When you add a new labeled example and retrain, the model may learn different coefficients and a different decision boundary.

The graph visualizes the model's predictions. It does not guarantee that the model will generalize to unseen students.

## 22. Important Scikit-learn concepts

### A. `coef_`

```python
print(model.named_steps["logisticregression"].coef_)
```

Shows the learned feature coefficients. In this pipeline, they correspond to the standardized features.

### B. `intercept_`

```python
print(model.named_steps["logisticregression"].intercept_)
```

Shows the learned intercept (bias).

### C. `classes_`

```python
print(model.named_steps["logisticregression"].classes_)
```

Shows the class order used by the model. `predict_proba()` returns probability columns in this order.

### D. `score()`

```python
print("Training accuracy:", model.score(X, y))
```

Returns the mean classification accuracy on the supplied data. This is training accuracy here, not an unbiased test score.

## 23. Compare the manual and Scikit-learn implementations

| Topic | Manual NumPy | Scikit-learn |
|---|---|---|
| Linear score | Written by us | Calculated internally |
| Sigmoid | Written by us | Calculated internally |
| Loss | Written by us | Optimized internally |
| Weight optimization | Our gradient descent | Built-in solver |
| Regularization | Not included in our simple demo | L2 by default |
| Prediction | Our code | `predict()` |
| Probability | Our Sigmoid | `predict_proba()` |
| Main learning goal | Understand the mathematics | Learn practical ML workflow |

**Important:** Do not expect the coefficients or probabilities from the two programs to match exactly. The manual version uses its own training procedure and does not include the same regularization and optimization settings. The Scikit-learn version also standardizes the features.

## 24. Classroom exercises

1. Add five more student records and observe how the probability graph changes.
2. Add an example with high CGPA and IQ but label it as no placement. Discuss how the model responds.
3. Change the prediction threshold from 0.5 to 0.7 by comparing probabilities manually. Observe how the predicted class changes.
4. Print `coef_`, `intercept_`, and `classes_`. Explain what each represents.
5. Compare training accuracy with the number of records. Explain why accuracy on a tiny training dataset does not prove that the model will perform well on new students.

## 25. Important limitations

- Three starter records are only for learning the API, not for reliable prediction.
- Add representative examples from both classes before training.
- The program reports training predictions; it does not evaluate performance on a separate test dataset.
- A real project should use train/test splitting, suitable evaluation metrics, representative data, and careful threshold selection.
- The output is a model-estimated probability, not a guarantee of placement.

**Final teaching takeaway:** In Part 1, we built Logistic Regression to understand its mathematics. In Part 2, we use Scikit-learn to perform the same type of classification through a practical machine-learning workflow.
