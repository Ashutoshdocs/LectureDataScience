"""
LESSON 1 - THE PERCEPTRON

Watch a straight line move until it separates two groups of students.

Run it:  python perceptron_demo.py
Close each graph window to continue to the next step.
"""

import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# SETTINGS - change these when you do the experiments
# ------------------------------------------------------------
START_WEIGHTS = [-5.0, 1.0, 1.0]  # [w0 (bias), w1 (CGPA), w2 (IQ score)]
LEARNING_RATE = 0.1               # how big each correction is
MAX_EPOCHS = 100                  # safety limit, so the loop always ends
MAX_UPDATE_GRAPHS = 5             # show graphs for the first few updates only

# ------------------------------------------------------------
# STEP 1: Training data
# Each row is one student: [CGPA, IQ score], both from 0 to 10.
# ------------------------------------------------------------
X = np.array([
    [6.0, 7.0],
    [7.0, 8.0],
    [2.0, 3.0],
    [3.0, 2.0],
])

# The known answers: 1 = placed, 0 = not placed
y = np.array([1, 1, 0, 0])


def add_bias_column(X):
    """Put a 1 in front of every row, so w0 is updated like the other weights."""
    return np.c_[np.ones(len(X)), X]


def predict(row, weights):
    """Return z and the predicted class for one row [1, x1, x2]."""
    z = np.dot(weights, row)        # z = w0*1 + w1*x1 + w2*x2
    predicted = 1 if z >= 0 else 0  # step function: only 0 or 1
    return z, predicted


def plot_boundary(X, y, weights, title, highlight=None):
    """Draw the students and the line where z = 0."""
    plt.figure(figsize=(7, 5))

    placed = y == 1
    plt.scatter(X[placed, 0], X[placed, 1], color="#2a78d6", marker="o",
                s=110, label="Placed (1)")
    plt.scatter(X[~placed, 0], X[~placed, 1], color="#eb6834", marker="X",
                s=110, label="Not placed (0)")

    # The boundary is w0 + w1*x1 + w2*x2 = 0. Solve it for x2 to draw it.
    if abs(weights[2]) > 1e-10:
        x1 = np.linspace(0, 10, 100)
        x2 = -(weights[0] + weights[1] * x1) / weights[2]
        plt.plot(x1, x2, color="black", linewidth=2, label="Decision boundary")
    elif abs(weights[1]) > 1e-10:
        plt.axvline(-weights[0] / weights[1], color="black", linewidth=2,
                    label="Decision boundary")

    if highlight is not None:
        plt.scatter(X[highlight, 0], X[highlight, 1], facecolors="none",
                    edgecolors="black", s=380, linewidths=1.5,
                    label="Mistake that caused this update")

    plt.xlim(0, 10)
    plt.ylim(0, 10)
    plt.xlabel("CGPA (x1)")
    plt.ylabel("IQ score (x2)")
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.legend(loc="upper left")
    plt.tight_layout()
    plt.show()


def train(X, y):
    """Go through the students again and again, fixing one mistake at a time."""
    X_bias = add_bias_column(X)
    weights = np.array(START_WEIGHTS, dtype=float)
    updates = 0

    for epoch in range(1, MAX_EPOCHS + 1):
        mistakes = 0
        print(f"\n===== EPOCH {epoch} (one pass over all students) =====")

        for i in range(len(X)):
            z, predicted = predict(X_bias[i], weights)
            error = y[i] - predicted  # 0 = correct, +1 or -1 = wrong

            print(f"Student {i + 1} {X[i]}: z = {z:6.2f} | "
                  f"actual = {y[i]} | predicted = {predicted}", end=" | ")

            if error == 0:
                print("correct, no change")
                continue

            # THE PERCEPTRON RULE
            weights = weights + LEARNING_RATE * error * X_bias[i]
            mistakes += 1
            updates += 1
            print(f"WRONG, new weights = {np.round(weights, 3)}")

            if updates <= MAX_UPDATE_GRAPHS:
                plot_boundary(X, y, weights,
                              f"Epoch {epoch}: line moved because of student {i + 1}",
                              highlight=i)

        print(f"Mistakes in this epoch: {mistakes}")

        if mistakes == 0:
            print("\nCONVERGED: every student is classified correctly.")
            return weights

    print(f"\nSTOPPED after {MAX_EPOCHS} epochs and still making mistakes.")
    print("Maybe it needs more epochs, or no straight line can separate the data.")
    return weights


def main():
    print("LESSON 1: PERCEPTRON")
    print("Starting weights [w0, w1, w2]:", START_WEIGHTS)
    plot_boundary(X, y, np.array(START_WEIGHTS), "Before training")

    weights = train(X, y)

    print("Final weights [w0, w1, w2]:", np.round(weights, 3))
    plot_boundary(X, y, weights, "After training")


if __name__ == "__main__":
    main()
