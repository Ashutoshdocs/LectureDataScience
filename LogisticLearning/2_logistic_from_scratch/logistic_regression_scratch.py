"""
LESSON 2 - LOGISTIC REGRESSION FROM SCRATCH

Every calculation is written out with NumPy. No machine-learning library.

Run it:  python logistic_regression_scratch.py
Close each graph window to continue.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# ------------------------------------------------------------
# SETTINGS - change these when you do the experiments
# ------------------------------------------------------------
LEARNING_RATE = 0.1  # size of each step
EPOCHS = 5000        # how many times we improve the weights
THRESHOLD = 0.5      # probability needed to predict "placed"

# Background colours: orange = low probability, grey = 0.5, blue = high
COLORS = LinearSegmentedColormap.from_list(
    "placement", ["#eb6834", "#f0efec", "#2a78d6"])


# ------------------------------------------------------------
# THE MODEL
# ------------------------------------------------------------

def sigmoid(z):
    """Turn any number into a probability between 0 and 1."""
    z = np.clip(z, -500, 500)  # avoid overflow for huge numbers
    return 1 / (1 + np.exp(-z))


def calculate_loss(y, probabilities):
    """Binary cross-entropy: small = good predictions, large = bad ones."""
    p = np.clip(probabilities, 1e-15, 1 - 1e-15)  # log(0) is not allowed
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


def prepare(X, mean, std):
    """Scale the features, then add a column of ones for the bias."""
    X_scaled = (X - mean) / std
    return np.c_[np.ones(len(X_scaled)), X_scaled]


def train(X, y):
    """Learn the weights with gradient descent."""
    # CGPA is about 0-10 and IQ is about 70-150. Scaling makes them comparable.
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std[std == 0] = 1  # avoid dividing by zero

    X_ready = prepare(X, mean, std)
    weights = np.zeros(X_ready.shape[1])  # start knowing nothing
    losses = []

    for epoch in range(EPOCHS):
        z = X_ready @ weights                       # 1. score every student
        probabilities = sigmoid(z)                  # 2. score -> probability
        losses.append(calculate_loss(y, probabilities))  # 3. how wrong are we?
        gradient = X_ready.T @ (probabilities - y) / len(y)  # 4. which way?
        weights = weights - LEARNING_RATE * gradient         # 5. small step

    return weights, mean, std, losses


def predict_probability(X, weights, mean, std):
    """Return the probability of placement for each row of X."""
    return sigmoid(prepare(X, mean, std) @ weights)


# ------------------------------------------------------------
# SHOWING THE RESULTS
# ------------------------------------------------------------

def print_results(X, y, weights, mean, std, losses):
    print("\n--- How the loss went down ---")
    for epoch in (1, 10, 100, 1000, EPOCHS):
        if epoch <= len(losses):
            print(f"Epoch {epoch:>5}: loss = {losses[epoch - 1]:.4f}")

    print("\n--- Learned weights (for the scaled features) ---")
    print(f"bias = {weights[0]:.3f} | CGPA = {weights[1]:.3f} | "
          f"IQ = {weights[2]:.3f}")

    print("\n--- Predictions for the training students ---")
    for row, actual, p in zip(X, y, predict_probability(X, weights, mean, std)):
        predicted = 1 if p >= THRESHOLD else 0
        print(f"CGPA = {row[0]:4.1f} | IQ = {row[1]:5.1f} | "
              f"probability = {p:.3f} | predicted = {predicted} | "
              f"actual = {actual}")


def show_graph(X, y, weights, mean, std, losses):
    """Left: probability map and boundary. Right: loss while training."""
    figure, (left, right) = plt.subplots(1, 2, figsize=(13, 5))

    # Ask the model for a probability at every point of a grid.
    cgpa = np.linspace(max(0, X[:, 0].min() - 1), min(10, X[:, 0].max() + 1), 200)
    iq = np.linspace(X[:, 1].min() - 15, X[:, 1].max() + 15, 200)
    xx, yy = np.meshgrid(cgpa, iq)
    grid = np.c_[xx.ravel(), yy.ravel()]
    probability = predict_probability(grid, weights, mean, std).reshape(xx.shape)

    shading = left.contourf(xx, yy, probability, levels=np.linspace(0, 1, 11),
                            cmap=COLORS, alpha=0.5)
    figure.colorbar(shading, ax=left, label="Probability of placement")
    left.contour(xx, yy, probability, levels=[THRESHOLD], colors="black",
                 linewidths=2)

    placed = y == 1
    left.scatter(X[placed, 0], X[placed, 1], color="#2a78d6", marker="o", s=110,
                 edgecolors="white", label="Placed (1)")
    left.scatter(X[~placed, 0], X[~placed, 1], color="#eb6834", marker="X", s=110,
                 edgecolors="white", label="Not placed (0)")
    left.plot([], [], color="black", linewidth=2,
              label=f"Boundary (probability = {THRESHOLD})")
    left.set_xlabel("CGPA")
    left.set_ylabel("IQ")
    left.set_title(f"What the model learned from {len(X)} students")
    left.legend(loc="upper left")

    right.plot(range(1, len(losses) + 1), losses, color="#2a78d6", linewidth=2)
    right.set_xscale("log")  # most of the learning happens early
    right.set_ylim(bottom=0)
    right.set_xlabel("Epoch (log scale)")
    right.set_ylabel("Loss")
    right.set_title("Loss while training (lower is better)")
    right.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


# ------------------------------------------------------------
# ASKING THE USER
# ------------------------------------------------------------

def ask_number(question, low, high):
    """Keep asking until the user types a number from low to high."""
    while True:
        try:
            value = float(input(question))
        except ValueError:
            print("  Please type a number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please type a number from {low} to {high}.")


def ask_yes_no(question):
    return input(question).strip().lower() in ("y", "yes")


def ask_label(question):
    """Keep asking until the user types 0 or 1."""
    while True:
        answer = input(question).strip()
        if answer in ("0", "1"):
            return int(answer)
        print("  Please type 1 or 0.")


def main():
    # Three made-up students: [CGPA, IQ]
    X = np.array([
        [8.0, 120.0],
        [7.0, 110.0],
        [5.0,  90.0],
    ])
    y = np.array([1, 1, 0])  # 1 = placed, 0 = not placed

    print("LESSON 2: LOGISTIC REGRESSION FROM SCRATCH")

    while True:
        print(f"\n===== Training on {len(X)} students =====")
        weights, mean, std, losses = train(X, y)
        print_results(X, y, weights, mean, std, losses)
        show_graph(X, y, weights, mean, std, losses)

        if not ask_yes_no("\nAdd another student and train again? (y/n): "):
            break

        cgpa = ask_number("  CGPA (0 to 10): ", 0, 10)
        iq = ask_number("  IQ (40 to 200): ", 40, 200)
        label = ask_label("  Was this student placed? (1 = yes, 0 = no): ")
        X = np.vstack([X, [cgpa, iq]])
        y = np.append(y, label)

    print("\n===== Predict a new student =====")
    cgpa = ask_number("  CGPA (0 to 10): ", 0, 10)
    iq = ask_number("  IQ (40 to 200): ", 40, 200)
    p = predict_probability(np.array([[cgpa, iq]]), weights, mean, std)[0]

    print(f"\nProbability of placement: {p:.1%}")
    print("Prediction:", "PLACED" if p >= THRESHOLD else "NOT PLACED")
    print("(A toy model trained on made-up students. Not for real decisions.)")


if __name__ == "__main__":
    main()
