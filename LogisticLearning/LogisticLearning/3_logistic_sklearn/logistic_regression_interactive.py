"""
LESSON 3B - LOGISTIC REGRESSION WITH SCIKIT-LEARN (interactive version)

Works like Lesson 2, but scikit-learn does the training.

Run it:  python logistic_regression_interactive.py
Close each graph window to continue.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# ------------------------------------------------------------
# SETTINGS - change these when you do the experiments
# ------------------------------------------------------------
C = 1.0          # regularization: smaller C = more cautious model
THRESHOLD = 0.5  # probability needed to predict "placed"

# Background colours: orange = low probability, grey = 0.5, blue = high
COLORS = LinearSegmentedColormap.from_list(
    "placement", ["#eb6834", "#f0efec", "#2a78d6"])


# ------------------------------------------------------------
# THE MODEL
# ------------------------------------------------------------

def train(X, y):
    """Scale the features, then fit logistic regression."""
    model = make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=1000))
    model.fit(X, y)
    return model


def predict_probability(model, X):
    """Return the probability of placement (class 1) for each row of X."""
    # Columns follow model.classes_, which is [0, 1], so column 1 is "placed".
    return model.predict_proba(X)[:, 1]


# ------------------------------------------------------------
# SHOWING THE RESULTS
# ------------------------------------------------------------

def print_results(model, X, y):
    classifier = model.named_steps["logisticregression"]
    print("\n--- Learned weights (for the scaled features) ---")
    print(f"bias = {classifier.intercept_[0]:.3f} | "
          f"CGPA = {classifier.coef_[0][0]:.3f} | "
          f"IQ = {classifier.coef_[0][1]:.3f}")

    print("\n--- Predictions for the training students ---")
    for row, actual, p in zip(X, y, predict_probability(model, X)):
        predicted = 1 if p >= THRESHOLD else 0
        print(f"CGPA = {row[0]:4.1f} | IQ = {row[1]:5.1f} | "
              f"probability = {p:.3f} | predicted = {predicted} | "
              f"actual = {actual}")


def show_graph(model, X, y):
    """Draw the probability map, the boundary and the students."""
    # Ask the model for a probability at every point of a grid.
    cgpa = np.linspace(max(0, X[:, 0].min() - 1), min(10, X[:, 0].max() + 1), 200)
    iq = np.linspace(X[:, 1].min() - 15, X[:, 1].max() + 15, 200)
    xx, yy = np.meshgrid(cgpa, iq)
    grid = np.c_[xx.ravel(), yy.ravel()]
    probability = predict_probability(model, grid).reshape(xx.shape)

    plt.figure(figsize=(8, 5.5))
    shading = plt.contourf(xx, yy, probability, levels=np.linspace(0, 1, 11),
                           cmap=COLORS, alpha=0.5)
    plt.colorbar(shading, label="Probability of placement")
    plt.contour(xx, yy, probability, levels=[THRESHOLD], colors="black",
                linewidths=2)

    placed = y == 1
    plt.scatter(X[placed, 0], X[placed, 1], color="#2a78d6", marker="o", s=110,
                edgecolors="white", label="Placed (1)")
    plt.scatter(X[~placed, 0], X[~placed, 1], color="#eb6834", marker="X", s=110,
                edgecolors="white", label="Not placed (0)")
    plt.plot([], [], color="black", linewidth=2,
             label=f"Boundary (probability = {THRESHOLD})")
    plt.xlabel("CGPA")
    plt.ylabel("IQ")
    plt.title(f"scikit-learn: what it learned from {len(X)} students")
    plt.legend(loc="upper left")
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
    # The same three made-up students as Lesson 2: [CGPA, IQ]
    X = np.array([
        [8.0, 120.0],
        [7.0, 110.0],
        [5.0,  90.0],
    ])
    y = np.array([1, 1, 0])  # 1 = placed, 0 = not placed

    print("LESSON 3: LOGISTIC REGRESSION WITH SCIKIT-LEARN")

    while True:
        print(f"\n===== Training on {len(X)} students =====")
        model = train(X, y)
        print_results(model, X, y)
        show_graph(model, X, y)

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
    p = predict_probability(model, np.array([[cgpa, iq]]))[0]

    print(f"\nProbability of placement: {p:.1%}")
    print("Prediction:", "PLACED" if p >= THRESHOLD else "NOT PLACED")
    print("(A toy model trained on made-up students. Not for real decisions.)")


if __name__ == "__main__":
    main()
