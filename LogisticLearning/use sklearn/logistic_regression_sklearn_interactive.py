import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# Start with only three training records.
# Columns: CGPA, IQ
X = np.array([
    [8.0, 120.0],
    [7.0, 110.0],
    [4.0, 80.0]
])

# 1 = Placement, 0 = No Placement
y = np.array([1, 1, 0])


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


def show_training_results(model, X, y):
    predictions = model.predict(X)
    probabilities = model.predict_proba(X)

    print("\n========== TRAINING RESULTS ==========")
    for i in range(len(X)):
        print(
            f"CGPA={X[i][0]:.1f}, IQ={X[i][1]:.1f} | "
            f"Actual={y[i]} | Predicted={predictions[i]} | "
            f"Probabilities={np.round(probabilities[i], 3)}"
        )

    logistic_model = model.named_steps["logisticregression"]
    print("\nClasses:", logistic_model.classes_)
    print("Learned coefficients:", logistic_model.coef_)
    print("Learned intercept:", logistic_model.intercept_)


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

    class_one_index = list(model.classes_).index(1)
    placement_probability = probabilities[:, class_one_index]
    placement_probability = placement_probability.reshape(xx.shape)

    plt.figure(figsize=(8, 6))
    contour = plt.contourf(
        xx, yy, placement_probability,
        levels=np.linspace(0, 1, 11),
        alpha=0.3
    )
    plt.colorbar(contour, label="Probability of placement")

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


print("LOGISTIC REGRESSION USING SCIKIT-LEARN")
print("1 = Placement | 0 = No Placement")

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

            print("\nPredicted class:", predicted_class)
            for class_label, probability in zip(
                model.classes_, probabilities
            ):
                print(
                    f"Probability of class {class_label}: "
                    f"{probability:.2%}"
                )

            print(
                "Prediction:",
                "PLACEMENT" if predicted_class == 1 else "NO PLACEMENT"
            )

    except ValueError:
        print("Please enter valid numeric values.")
