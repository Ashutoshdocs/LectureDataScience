import math

# Same 10 students: (study_hours, assignments, result)
students = [
    (1, 0, "Fail"), (2, 0, "Fail"), (3, 1, "Fail"), (4, 0, "Fail"),
    (5, 1, "Pass"), (6, 1, "Pass"), (7, 0, "Pass"), (8, 1, "Pass"),
    (5, 0, "Fail"), (9, 1, "Pass"),
]


def gini(group):
    """Gini = 1 - sum(p_i^2)"""
    if not group:
        return 0.0
    n = len(group)
    p_pass = sum(1 for s in group if s[2] == "Pass") / n
    p_fail = 1 - p_pass
    return 1 - (p_pass ** 2 + p_fail ** 2)


def entropy(group):
    """Entropy = -sum(p_i * log2(p_i))"""
    n = len(group)
    result = 0.0
    for label in ("Pass", "Fail"):
        p = sum(1 for s in group if s[2] == label) / n
        if p > 0:
            result -= p * math.log2(p)
    return result


def counts(group):
    p = sum(1 for s in group if s[2] == "Pass")
    return f"{p} Pass, {len(group) - p} Fail"


# Step 1: Impurity of the whole group (root node)
root_gini = gini(students)
print(f"Root: {counts(students)}")
print(f"Root Gini    = {root_gini:.4f}")
print(f"Root Entropy = {entropy(students):.4f}\n")

# Step 2: Candidate splits (threshold = midpoint between neighbouring values)
hours = sorted(set(s[0] for s in students))
candidates = [("study_hours", (a + b) / 2) for a, b in zip(hours, hours[1:])]
candidates.append(("assignments", 0.5))

# Step 3: Score every split by weighted Gini
print(f"{'Split':<22}{'Left (<=)':<18}{'Right (>)':<18}{'Weighted Gini':>14}{'Gain':>8}")
best = None
for feature, threshold in candidates:
    col = 0 if feature == "study_hours" else 1
    left = [s for s in students if s[col] <= threshold]
    right = [s for s in students if s[col] > threshold]
    n = len(students)
    weighted = len(left) / n * gini(left) + len(right) / n * gini(right)
    gain = root_gini - weighted
    print(f"{feature + ' <= ' + str(threshold):<22}{counts(left):<18}{counts(right):<18}"
          f"{weighted:>14.4f}{gain:>8.4f}")
    if best is None or gain > best[2]:
        best = (feature, threshold, gain)

print(f"\nBest split: {best[0]} <= {best[1]} (Gini reduction = {best[2]:.4f})")
