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
