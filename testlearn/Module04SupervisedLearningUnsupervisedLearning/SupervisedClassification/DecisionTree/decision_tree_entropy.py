import math
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

CRITERION = "entropy"

# ---------------- Step 1: Historical student data ----------------
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Pass"],
}
df = pd.DataFrame(data)
features = ["study_hours", "assignments"]


# ---------------- Step 2: The impurity formula ----------------
def impurity(n_pass, n_fail):
    """Entropy = -(p_pass * log2(p_pass) + p_fail * log2(p_fail))"""
    total = n_pass + n_fail
    result = 0.0
    for count in (n_pass, n_fail):
        p = count / total
        if p > 0:                      # 0 * log2(0) is treated as 0
            result -= p * math.log2(p)
    return result


def counts(rows):
    n_pass = int((rows["result"] == "Pass").sum())
    return n_pass, len(rows) - n_pass


# ---------------- Step 3: Score every possible split by hand ----------------
def best_split(rows, title):
    n_pass, n_fail = counts(rows)
    parent = impurity(n_pass, n_fail)
    print(f"\n{title}: {n_pass} Pass, {n_fail} Fail -> Entropy = {parent:.4f}")
    print(f"{'Question':<22}{'Left (<=)':<12}{'Right (>)':<12}{'Weighted':>10}{'Info gain':>12}")
    results = []
    for feature in features:
        values = sorted(rows[feature].unique())
        for a, b in zip(values, values[1:]):
            threshold = (a + b) / 2
            left = rows[rows[feature] <= threshold]
            right = rows[rows[feature] > threshold]
            lp, lf = counts(left)
            rp, rf = counts(right)
            weighted = (len(left) / len(rows)) * impurity(lp, lf) \
                     + (len(right) / len(rows)) * impurity(rp, rf)
            gain = parent - weighted
            print(f"{feature + ' <= ' + str(threshold):<22}{f'{lp}P {lf}F':<12}{f'{rp}P {rf}F':<12}"
                  f"{weighted:>10.4f}{gain:>12.4f}")
            results.append((feature, threshold, gain))
    top = max(r[2] for r in results)
    winners = [r for r in results if abs(r[2] - top) < 1e-9]
    for feature, threshold, gain in winners:
        print(f"Best question: {feature} <= {threshold}  (Info gain = {gain:.4f})")
    if len(winners) > 1:
        print("TIE! These questions are equally good. scikit-learn keeps one of them.")
    return winners


# Root: all students. scikit-learn chooses study_hours <= 4.5
best_split(df, "ROOT (all 10 students)")

# Left side (study_hours <= 4.5) is already pure (4 Fail) -> LEAF.
# Right side is mixed, so search again. scikit-learn chooses assignments <= 0.5
right_branch = df[df["study_hours"] > 4.5]
best_split(right_branch, "LEVEL 2 (students with study_hours > 4.5)")

# Assignments = Yes side is pure (4 Pass) -> LEAF.
# Assignments = No side is mixed (S7, S9), so search again.
no_branch = right_branch[right_branch["assignments"] == 0]
best_split(no_branch, "LEVEL 3 (study_hours > 4.5 and assignments = No)")


# ---------------- Step 4: Let scikit-learn build the same tree ----------------
X = df[features]
y = df["result"]
model = DecisionTreeClassifier(criterion=CRITERION, random_state=42)
model.fit(X, y)

print("\nLearned rules (scikit-learn, criterion='" + CRITERION + "'):")
print(export_text(model, feature_names=features, show_weights=True))

tree = model.tree_
print(f"{'Node':<6}{'Type':<10}{'Samples':>8}{'[Fail, Pass]':>14}{'Entropy':>10}")
for node in range(tree.node_count):
    kind = "Leaf" if tree.children_left[node] == -1 else "Decision"
    samples = int(tree.n_node_samples[node])
    fail, pas = [int(v) for v in (tree.value[node][0] * samples).round()]
    print(f"{node:<6}{kind:<10}{samples:>8}{str([fail, pas]):>14}{tree.impurity[node]:>10.4f}")


# ---------------- Step 5: Predict for a new student ----------------
new_student = pd.DataFrame({"study_hours": [6], "assignments": [1]})
print("\nNew student: study_hours = 6, assignments = Yes")
print("Leaf reached       :", model.apply(new_student)[0])
print("Classes            :", model.classes_)
print("Probabilities      :", model.predict_proba(new_student)[0])
print("Predicted Result   :", model.predict(new_student)[0])


# ---------------- Step 6: Draw the tree ----------------
plt.figure(figsize=(14, 8))
plot_tree(model, feature_names=features, class_names=model.classes_,
          filled=True, rounded=True)
plt.title("Decision Tree (criterion = '" + CRITERION + "')")
plt.savefig("tree_entropy.png", dpi=120, bbox_inches="tight")
plt.show()
