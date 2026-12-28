# Perceptron Trick – Step-by-Step Python Demo

This practical demonstrates the **Perceptron Learning Algorithm** described in the lecture. We start with a decision boundary, find incorrectly classified points, update the weights, and visualize how the boundary moves.

> **Important:** This is a Perceptron demo, not a complete Logistic Regression implementation. The lecture uses the Perceptron Trick as an intuitive stepping stone toward Logistic Regression.

## 1. What we are trying to prove

We have four students. Each student has two features:

- `x1`: CGPA
- `x2`: IQ

The target is:

- `1`: Placement
- `0`: No placement

The model calculates:

\[
z = w_0 + w_1x_1 + w_2x_2
\]

Prediction rule:

- If `z >= 0`, predict class `1`.
- If `z < 0`, predict class `0`.

The decision boundary is:

\[
w_0 + w_1x_1 + w_2x_2 = 0
\]

## 2. Install dependencies

```bash
python -m pip install numpy matplotlib
```

## 3. Create `perceptron_demo.py`

Copy the following code into a Python file.

```python
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# STEP 1: Training data
# x1 = CGPA, x2 = IQ
# y  = 1 means placement, 0 means no placement
# --------------------------------------------------

X = np.array([
    [6.0,  7.0],
    [7.0,  8.0],
    [2.0,  3.0],
    [3.0,  2.0]
], dtype=float)

y = np.array([1, 1, 0, 0])

# Add x0 = 1 to every row.
# This allows the bias (w0) to be updated like other weights.
X_with_bias = np.c_[np.ones(len(X)), X]

# --------------------------------------------------
# STEP 2: Initialize weights
# --------------------------------------------------

weights = np.array([-5.0, 1.0, 1.0])

learning_rate = 0.1
max_epochs = 20

print("Initial weights:", weights)
print("Initial predictions:", (X_with_bias @ weights >= 0).astype(int))

# --------------------------------------------------
# STEP 3: Helper function to draw decision boundary
# --------------------------------------------------

def plot_boundary(weights, title, highlight=None):
    plt.figure(figsize=(7, 5))

    # Plot actual data points
    for i, point in enumerate(X):
        if y[i] == 1:
            plt.scatter(point[0], point[1],
                        color="green", marker="o", s=120,
                        label="Placement (1)" if i == 0 else "")
        else:
            plt.scatter(point[0], point[1],
                        color="blue", marker="x", s=120,
                        label="No placement (0)" if i == 2 else "")

    # Draw boundary: w0 + w1*x1 + w2*x2 = 0
    x_values = np.linspace(0, 10, 100)

    if abs(weights[2]) > 1e-10:
        y_values = -(weights[0] + weights[1] * x_values) / weights[2]
        plt.plot(x_values, y_values, color="red",
                 label="Decision boundary")
    elif abs(weights[1]) > 1e-10:
        x_boundary = -weights[0] / weights[1]
        plt.axvline(x_boundary, color="red",
                    label="Decision boundary")

    # Highlight the point currently being updated
    if highlight is not None:
        plt.scatter(X[highlight, 0], X[highlight, 1],
                    facecolors="none", edgecolors="orange",
                    s=300, linewidths=2, label="Selected point")

    plt.xlim(0, 10)
    plt.ylim(0, 10)
    plt.xlabel("CGPA (x1)")
    plt.ylabel("IQ (x2)")
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Show the starting boundary
plot_boundary(weights, "Initial decision boundary")

# --------------------------------------------------
# STEP 4: Perceptron learning loop
# --------------------------------------------------

for epoch in range(max_epochs):
    mistakes = 0

    print(f"\n========== EPOCH {epoch + 1} ==========")

    for i in range(len(X)):
        # Calculate z = w0 + w1*x1 + w2*x2
        z = np.dot(weights, X_with_bias[i])

        # Convert z into class prediction
        prediction = 1 if z >= 0 else 0

        print(f"\nPoint: {X[i]}")
        print(f"Actual class: {y[i]}")
        print(f"z = {z:.2f}")
        print(f"Predicted class: {prediction}")

        # Perceptron update:
        # w_new = w_old + learning_rate * (actual - predicted) * x
        error = y[i] - prediction

        if error != 0:
            mistakes += 1

            print("MISCLASSIFIED!")
            print("Old weights:", weights)

            weights = (
                weights
                + learning_rate * error * X_with_bias[i]
            )

            print("Updated weights:", weights)

            # Show the boundary after every weight update
            plot_boundary(
                weights,
                f"Epoch {epoch + 1}: Updated after point {i + 1}",
                highlight=i
            )
        else:
            print("Correctly classified. No weight update.")

    print(f"\nMisclassified points in epoch: {mistakes}")

    if mistakes == 0:
        print("CONVERGED: All training points are correctly classified.")
        break

# --------------------------------------------------
# STEP 5: Final model
# --------------------------------------------------

print("\n========== FINAL MODEL ==========")
print("Final weights:", weights)

final_predictions = (X_with_bias @ weights >= 0).astype(int)

for i in range(len(X)):
    print(
        f"Actual: {y[i]} | "
        f"Predicted: {final_predictions[i]} | "
        f"Features: {X[i]}"
    )

plot_boundary(weights, "Final decision boundary")
```

## 4. Run the demo

```bash
python perceptron_demo.py
```

The program opens graphs showing:

1. The initial decision boundary.
2. The selected point when it is misclassified.
3. The updated boundary after each correction.
4. The final decision boundary.

## 5. Understand the weight update

The update rule is:

\[
W_{\text{new}} =
W_{\text{old}} +
\eta(y-\hat{y})X
\]

Where:

- \(W\) = weights `[w0, w1, w2]`
- \(\eta\) = learning rate
- \(y\) = actual class
- \(\hat{y}\) = predicted class
- \(X\) = `[1, x1, x2]`

There are three possible situations:

| Actual | Predicted | What happens? |
|---:|---:|---|
| 1 | 1 | No update |
| 0 | 0 | No update |
| 1 | 0 | Add learning-rate-scaled feature vector |
| 0 | 1 | Subtract learning-rate-scaled feature vector |

### Example calculation

Suppose:

```python
weights = [-5, 1, 1]
learning_rate = 0.1

X = [1, 6, 7]
actual = 1
predicted = 0
```

Error:

```python
error = actual - predicted
error = 1
```

Update:

```python
new_weights = old_weights + learning_rate * error * X
```

Therefore:

```text
w0 = -5 + (0.1 * 1 * 1) = -4.9
w1 =  1 + (0.1 * 1 * 6) =  1.6
w2 =  1 + (0.1 * 1 * 7) =  1.7
```

New weights:

```text
[-4.9, 1.6, 1.7]
```

The decision boundary changes because its weights have changed.

## 6. Why do we add a column of ones?

Original feature row:

```text
[6, 7]
```

After adding the bias feature:

```text
[1, 6, 7]
```

Now all three parameters can be updated with one formula:

```python
weights = weights + learning_rate * error * X_with_bias[i]
```

The first weight is the bias (`w0`).

## 7. What does convergence mean?

In this demo, convergence means that an entire pass through the training dataset has zero misclassified points.

The loop stops when:

```python
mistakes == 0
```

The Perceptron Convergence Theorem applies when the training data is linearly separable. If the data is not linearly separable, this simple algorithm may not converge; the maximum epoch limit prevents an endless loop.

## 8. Experiments to perform

### Experiment A – Change the learning rate

Try:

```python
learning_rate = 0.01
```

Then:

```python
learning_rate = 0.5
```

Observe how the size of each weight update changes.

### Experiment B – Change the initial weights

Try:

```python
weights = np.array([5.0, -1.0, -1.0])
```

Observe how a different starting boundary changes the learning path.

### Experiment C – Add another student

Add a new feature row and its actual label:

```python
X = np.array([
    [6.0, 7.0],
    [7.0, 8.0],
    [2.0, 3.0],
    [3.0, 2.0],
    [8.0, 7.0]
])

y = np.array([1, 1, 0, 0, 1])
```

Observe how the model adjusts to the additional point.

### Experiment D – Try non-linearly separable data

Create a dataset where the two classes cannot be separated by one straight line. Observe that the algorithm may keep making mistakes and reach the maximum epoch count.

## 9. How does this connect to Logistic Regression?

The Perceptron and Logistic Regression both start with a linear score:

\[
z = W \cdot X
\]

But they use different prediction and learning approaches.

| Concept | Perceptron | Logistic Regression |
|---|---|---|
| Linear score | \(W \cdot X\) | \(W \cdot X\) |
| Output | Hard class (0 or 1) | Probability between 0 and 1 |
| Activation | Step function | Sigmoid function |
| Learning | Perceptron update rule | Loss minimization, commonly gradient descent |
| Objective | Correctly classify points | Minimize logistic loss |

Logistic Regression applies the sigmoid function:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

It converts the linear score into a probability. A common classification threshold is 0.5.

**Teaching takeaway:** First observe how the Perceptron moves a straight decision boundary when a point is misclassified. Then study how Logistic Regression uses sigmoid probabilities and a loss function to learn its boundary.

## 10. Expected learning outcomes

After running this demo, you should be able to explain:

- Why we need a decision boundary for binary classification.
- How the weights define the boundary.
- Why a misclassified point causes a weight update.
- How the learning rate controls update size.
- Why correctly classified points do not change the weights.
- What convergence means for linearly separable data.
- How the Perceptron provides intuition for Logistic Regression.
