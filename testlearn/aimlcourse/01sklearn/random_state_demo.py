from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# -------------------------------------------------
# STEP 1: Same student dataset for every experiment
# -------------------------------------------------

X = [
    [2], [3], [4], [5],
    [6], [7], [8], [9]
]

y = [40, 45, 52, 62, 68, 75, 85, 92]

student_names = ["A", "B", "C", "D", "E", "F", "G", "H"]

# -------------------------------------------------
# STEP 2: Function to run one experiment
# -------------------------------------------------

def run_experiment(random_state):

    print("\n" + "=" * 65)
    print(f"EXPERIMENT: random_state = {random_state}")
    print("=" * 65)

    # Split the same dataset
    X_train, X_test, y_train, y_test, names_train, names_test = train_test_split(
        X,
        y,
        student_names,
        test_size=0.25,
        random_state=random_state
    )

    print("\nTRAINING STUDENTS:")
    print(names_train)

    print("\nTESTING STUDENTS:")
    print(names_test)

    # Create and train the same algorithm
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict marks for unseen test students
    predictions = model.predict(X_test)

    print("\nPREDICTION COMPARISON:")
    print("-" * 50)

    for name, features, actual, predicted in zip(
        names_test, X_test, y_test, predictions
    ):
        print(
            f"Student {name} | Study hours: {features[0]} "
            f"| Actual: {actual} | Predicted: {predicted:.2f}"
        )

    # Evaluate the model
    mae = mean_absolute_error(y_test, predictions)

    print("\nMODEL DETAILS:")
    print(f"Slope:     {model.coef_[0]:.4f}")
    print(f"Intercept: {model.intercept_:.4f}")
    print(f"MAE:       {mae:.2f}")

    return mae


# -------------------------------------------------
# STEP 3: Run experiments with different random states
# -------------------------------------------------

states = [10, 20, 42, 100, 7]

results = {}

for state in states:
    results[state] = run_experiment(state)

# -------------------------------------------------
# STEP 4: Compare all results
# -------------------------------------------------

print("\n\n" + "=" * 65)
print("FINAL COMPARISON")
print("=" * 65)

print(f"{'Random State':<18}{'MAE':<15}")
print("-" * 33)

for state, mae in results.items():
    print(f"{state:<18}{mae:<15.2f}")

print("\nIMPORTANT OBSERVATION:")
print("The dataset and algorithm stayed the same.")
print("The train/test split changed because random_state changed.")
print("Therefore, the learned model and test MAE can also change.")

# -------------------------------------------------
# STEP 5: Prove reproducibility
# -------------------------------------------------

print("\n\n" + "=" * 65)
print("REPRODUCIBILITY TEST")
print("=" * 65)

print("Running random_state=42 again...")

mae_first = run_experiment(42)
mae_second = run_experiment(42)

print("\nFIRST MAE: ", round(mae_first, 2))
print("SECOND MAE:", round(mae_second, 2))

if mae_first == mae_second:
    print("PROOF: Same random_state gives the same split and result.")
else:
    print("Unexpected difference. Check the experiment setup.")
