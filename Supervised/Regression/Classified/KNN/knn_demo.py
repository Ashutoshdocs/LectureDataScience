import numpy as np
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# STEP 1: The data. Each row is one fruit: [weight in grams, sweetness 1-10]
X = np.array([
    [150, 7], [160, 8], [170, 7], [155, 6], [165, 7], [175, 8], [145, 7], [180, 6],
    [100, 2], [110, 3], [95, 1], [105, 2], [115, 3], [90, 2], [120, 1], [108, 2],
])
y = np.array(["apple"] * 8 + ["lemon"] * 8)

# STEP 2: Keep some fruits aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# STEP 3: Put weight and sweetness on the same scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# STEP 4: Create the model and give it the fruits to remember
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train_scaled, y_train)

# STEP 5: Test it on fruits it has never seen
predictions = model.predict(X_test_scaled)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))

# STEP 6: Draw the fruits
for name, color in [("apple", "red"), ("lemon", "gold")]:
    rows = X[y == name]
    plt.scatter(rows[:, 0], rows[:, 1], color=color, label=name)
plt.xlabel("Weight (grams)")
plt.ylabel("Sweetness (1-10)")
plt.legend()
plt.savefig("knn_fruits.png")
print("Picture saved as knn_fruits.png")

# STEP 7: Live demo
while True:
    text = input("\nWeight and sweetness, e.g. 140 5 (or q to quit): ")
    if text.strip().lower() == "q":
        break
    try:
        weight, sweetness = [float(part) for part in text.split()]
    except ValueError:
        print("Please type two numbers with a space, like 140 5")
        continue
    new_fruit = scaler.transform([[weight, sweetness]])
    distances, positions = model.kneighbors(new_fruit)
    print("The 3 nearest neighbors are:")
    for distance, position in zip(distances[0], positions[0]):
        w, s = X_train[position]
        print(f"  {y_train[position]} ({w} g, sweetness {s}), distance {distance:.2f}")
    print("Final answer:", model.predict(new_fruit)[0])
