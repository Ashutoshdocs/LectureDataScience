"""K-NEAREST NEIGHBOURS (KNN): will a Medium or a Large T-shirt fit?

Install:  python -m pip install numpy scikit-learn
Run:      python knn_demo.py
"""

import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Change these and run again
NEW_CUSTOMER = [170, 66]  # Arjun: height in cm, weight in kg
K = 3                     # how many neighbours vote

# Eight made-up customers: [height in cm, weight in kg]
X = np.array([
    [168, 64], [167, 69], [163, 60], [160, 56],
    [173, 70], [176, 67], [177, 65], [181, 73],
])
y = np.array(["Medium"] * 4 + ["Large"] * 4)

# Step 1: distance from the new customer to everyone, nearest first
distances = np.sqrt(((X - NEW_CUSTOMER) ** 2).sum(axis=1))
print("Neighbours, nearest first (distance in plain cm and kg):")
for i in np.argsort(distances):
    print(f"  {X[i][0]} cm, {X[i][1]} kg | distance {distances[i]:5.2f} | {y[i]}")

# Steps 2 and 3: scale the features, find K neighbours, let them vote
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=K))
model.fit(X, y)
print(f"\nWith K = {K}, KNN predicts:", model.predict([NEW_CUSTOMER])[0])
