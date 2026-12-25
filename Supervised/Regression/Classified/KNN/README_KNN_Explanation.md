# K-Nearest Neighbors (KNN): Is It an Apple or a Lemon?

A beginner-friendly, line-by-line explanation of `knn_demo.py`.

**Contents**

1. [What are we building?](#1-what-are-we-building)
2. [Install the libraries](#2-install-the-libraries)
3. [Import the tools](#3-import-the-tools)
4. [Step 1: Create the fruit data](#4-step-1-create-the-fruit-data)
5. [Step 2: Split the data](#5-step-2-split-the-data)
6. [Step 3: Scale the features](#6-step-3-scale-the-features)
7. [Step 4: Create the model](#7-step-4-create-the-model)
8. [Step 5: Test the model](#8-step-5-test-the-model)
9. [Step 6: Draw the fruits](#9-step-6-draw-the-fruits)
10. [Step 7: Live demo](#10-step-7-live-demo)
11. [Complete program](#11-complete-program)
12. [The whole process in one picture](#12-the-whole-process-in-one-picture)
13. [Try changing K](#13-try-changing-k)
14. [Quick questions](#14-quick-questions)

---

## 1. What are we building?

We want the computer to look at a fruit's **weight** and **sweetness** and decide whether it is an **apple** or a **lemon**.

We give it fruits whose names we already know. When a new fruit arrives, the program does this:

1. Measure how far the new fruit is from every known fruit.
2. Pick the nearest ones. The number we pick is called **K**, and here K is 3.
3. Let them vote. The most common name wins.

This is a **classification** problem, because the answer is a category and not an amount.

---

## 2. Install the libraries

```bash
python -m pip install numpy matplotlib scikit-learn
```

| Library | What it does |
|---|---|
| NumPy | Stores and works with numbers in tables |
| Matplotlib | Draws the picture |
| scikit-learn | Provides the KNN model, the scaler and the testing tools |

---

## 3. Import the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
```

| Line imports | Why we need it |
|---|---|
| `numpy as np` | Stores the fruits. `np` is a short nickname |
| `matplotlib.pyplot as plt` | Draws the chart. `plt` is a short nickname |
| `KNeighborsClassifier` | The KNN model |
| `StandardScaler` | Puts weight and sweetness on a similar scale |
| `train_test_split` | Divides the fruits into a learning group and an exam group |
| `accuracy_score` | Calculates the share of correct answers |

---

## 4. Step 1: Create the fruit data

```python
X = np.array([
    [150, 7], [160, 8], [170, 7], [155, 6], [165, 7], [175, 8], [145, 7], [180, 6],
    [100, 2], [110, 3], [95, 1], [105, 2], [115, 3], [90, 2], [120, 1], [108, 2],
])
y = np.array(["apple"] * 8 + ["lemon"] * 8)
```

### What is `X`?

`X` is the information we give the computer. It is a table with 16 rows and 2 columns:

- Each **row** is one fruit.
- The first **column** is weight in grams.
- The second **column** is sweetness from 1 to 10.

So `[150, 7]` is a fruit that weighs 150 g and has sweetness 7. Weight and sweetness are called **features**.

### What is `y`?

`y` holds the correct names, called **labels**.

- `["apple"] * 8` makes a list with "apple" written 8 times.
- `+` joins it to a list with "lemon" written 8 times.

**Important:** `X` and `y` match by position. The first 8 rows are apples and the last 8 are lemons.

---

## 5. Step 2: Split the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

We hide some fruits and use them later as an exam. Testing on fruits the model already knows would be like giving out the exam answers beforehand.

| Setting | Meaning |
|---|---|
| `test_size=0.25` | Keep 25% for the exam: 4 fruits. The other 12 are for training |
| `random_state=42` | Make the same random split every time. The number 42 is not special |
| `stratify=y` | Keep the same mix of apples and lemons in both groups |

The function returns four results:

| Variable | Contains |
|---|---|
| `X_train` | Weight and sweetness of the 12 training fruits |
| `X_test` | Weight and sweetness of the 4 exam fruits |
| `y_train` | Names of the 12 training fruits |
| `y_test` | Names of the 4 exam fruits |

---

## 6. Step 3: Scale the features

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

This is the most important preparation step in KNN.

### Why do we need it?

KNN measures the straight-line distance between two fruits:

```math
\text{distance} = \sqrt{(\text{weight difference})^2 + (\text{sweetness difference})^2}
```

Weight goes from 90 to 180, but sweetness only goes from 1 to 8. The weight differences are much bigger, so weight almost decides the result alone.

Here is a fruit where this goes wrong: **125 g with sweetness 8**. It is very sweet, like our apples. Without scaling:

```math
\text{to lemon (115 g, 3)} = \sqrt{10^2 + 5^2} = 11.18
```

```math
\text{to apple (150 g, 7)} = \sqrt{25^2 + 1^2} = 25.02
```

The lemon looks closer, even though its sweetness is completely different. In fact, all 3 nearest neighbors are lemons. With scaling, all 3 are apples:

| | Distance to the lemon | Distance to the apple | Final answer |
|---|---:|---:|---|
| Without scaling | 11.18 | 25.02 | lemon |
| With scaling | 1.90 | 0.84 | apple |

### What does the scaler do?

It changes each number into "how far above or below average is this?"

```math
\text{scaled value} = \frac{\text{value} - \text{average}}{\text{standard deviation}}
```

The **standard deviation** is a measure of how spread out the numbers are. From our 12 training fruits, the scaler learns:

| Feature | Average | Standard deviation |
|---|---:|---:|
| Weight | 134.42 | 33.51 |
| Sweetness | 4.58 | 2.66 |

After scaling, an average fruit is 0, a heavier or sweeter one is positive, and a lighter or less sweet one is negative.

### Why `fit_transform` first and only `transform` later?

- `fit_transform(X_train)` does two jobs: it **learns** the averages and spreads, then **converts** the training fruits.
- `transform(X_test)` only **converts**, using the numbers already learned.

If we learned new averages from the exam fruits, we would be peeking at the exam.

---

## 7. Step 4: Create the model

```python
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train_scaled, y_train)
```

- `n_neighbors=3` is our **K**. Three neighbors will vote.
- `fit` gives the model the training fruits and their names.

In many models, `fit` means finding a rule. KNN mostly just **stores** the examples. The real work happens later, when we ask a question. This is why KNN is called a **lazy learner**.

Notice that we give it `X_train_scaled`, not `X_train`.

---

## 8. Step 5: Test the model

```python
predictions = model.predict(X_test_scaled)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

`predict` finds the 3 nearest neighbors of each exam fruit and takes the vote. We do not show it the real names.

The program prints:

```text
Real answers : ['apple' 'lemon' 'apple' 'lemon']
Model guesses: ['apple' 'lemon' 'apple' 'lemon']
Accuracy     : 1.0
```

Accuracy is the share of correct answers:

```math
\text{Accuracy} = \frac{\text{correct answers}}{\text{total answers}} = \frac{4}{4} = 1.0
```

> **Be careful with this 100%.** The exam has only 4 fruits, and our apples and lemons are very different from each other. One mistake would drop the score to 75%. Real data is usually harder.

---

## 9. Step 6: Draw the fruits

```python
for name, color in [("apple", "red"), ("lemon", "gold")]:
    rows = X[y == name]
    plt.scatter(rows[:, 0], rows[:, 1], color=color, label=name)
plt.xlabel("Weight (grams)")
plt.ylabel("Sweetness (1-10)")
plt.legend()
plt.savefig("knn_fruits.png")
print("Picture saved as knn_fruits.png")
```

| Code | Meaning |
|---|---|
| `for name, color in [...]` | Run twice: once for red apples, once for gold lemons |
| `X[y == name]` | Keep only the rows with this fruit name |
| `rows[:, 0]` | The first column: weight. Python counts from 0 |
| `rows[:, 1]` | The second column: sweetness |
| `plt.scatter(...)` | Draw one dot for each fruit |
| `plt.xlabel`, `plt.ylabel` | Name the two axes |
| `plt.legend()` | Show which color is which fruit |
| `plt.savefig(...)` | Save the picture in the current folder |

The picture shows all 16 fruits with their original numbers, not the scaled ones, so it is easy to read.

---

## 10. Step 7: Live demo

This part lets you type a new fruit and see who votes.

### Ask for a fruit

```python
while True:
    text = input("\nWeight and sweetness, e.g. 140 5 (or q to quit): ")
    if text.strip().lower() == "q":
        break
```

- `while True` repeats until we stop it.
- `input` waits for the user to type, and always returns text.
- `strip()` removes extra spaces, and `lower()` makes the text lowercase, so both `q` and `Q` work.
- `break` leaves the loop.

### Turn the text into two numbers

```python
    try:
        weight, sweetness = [float(part) for part in text.split()]
    except ValueError:
        print("Please type two numbers with a space, like 140 5")
        continue
```

- `text.split()` cuts `"140 5"` into `"140"` and `"5"`.
- `float(part)` turns each piece into a number.
- The first number goes into `weight` and the second into `sweetness`.
- If the user types a word, or only one number, Python raises a `ValueError`. We catch it and show a polite message.
- `continue` goes back to the start of the loop and asks again.

### Scale the new fruit

```python
    new_fruit = scaler.transform([[weight, sweetness]])
```

The model remembers scaled fruits, so the new fruit must be scaled in the same way. Forgetting this is a classic KNN mistake.

The double brackets `[[ ]]` are there because the scaler expects a table, even for one fruit.

### Find the neighbors

```python
    distances, positions = model.kneighbors(new_fruit)
```

`kneighbors` returns two tables:

- `distances`: how far away the 3 nearest fruits are.
- `positions`: which rows they are in the training data.

### Show who voted

```python
    print("The 3 nearest neighbors are:")
    for distance, position in zip(distances[0], positions[0]):
        w, s = X_train[position]
        print(f"  {y_train[position]} ({w} g, sweetness {s}), distance {distance:.2f}")
    print("Final answer:", model.predict(new_fruit)[0])
```

- `distances[0]` and `positions[0]` are the results for our first, and only, new fruit.
- `zip` pairs each distance with its position.
- `X_train[position]` gets the original weight and sweetness, which are easier to read than scaled values.
- `{distance:.2f}` shows two digits after the decimal point.
- The last line prints the winner of the vote.

### Example

Type `135 5`:

```text
The 3 nearest neighbors are:
  apple (150 g, sweetness 7), distance 0.88
  lemon (115 g, sweetness 3), distance 0.96
  apple (165 g, sweetness 7), distance 1.17
Final answer: apple
```

Two apples and one lemon voted, so apple wins 2 to 1. The distances are small because they are measured after scaling, not in grams.

---

## 11. Complete program

Save this as `knn_demo.py`:

```python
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
```

Run it:

```bash
python knn_demo.py
```

On Mac or Linux, you may need `python3` instead of `python`.

---

## 12. The whole process in one picture

```mermaid
flowchart TD
    A["16 fruits with known names"] --> B["Split the data"]
    B --> C["12 training fruits"]
    B --> D["4 exam fruits"]
    C --> E["Learn the averages and scale"]
    E --> F["Model stores the scaled fruits"]
    D --> G["Scale with the same averages"]
    F --> H["Find the 3 nearest neighbors"]
    G --> H
    H --> I["Take a vote"]
    I --> J["Compare with the real names"]
    J --> K["Accuracy"]
```

When you type a new fruit in the live demo, it follows the same path as an exam fruit: scale, find 3 neighbors, vote. There is no real name to compare it with.

---

## 13. Try changing K

In Step 4, change `n_neighbors=3` to another number and run the program again.

| K | Accuracy | What happens |
|---:|---:|---|
| 1 | 1.0 | Only one neighbor decides. Risky, because one odd fruit can mislead it |
| 3 | 1.0 | Our choice |
| 5 | 1.0 | Also works well here |
| 12 | 0.5 | Every training fruit votes, so it is always a tie |

With K = 12, the vote is always 6 apples against 6 lemons. scikit-learn breaks this tie by choosing the first name in alphabetical order, so **every** fruit becomes an apple.

- **K too small:** the model listens to one odd neighbor. This is called **overfitting**.
- **K too large:** the model listens to fruits that are far away. This is called **underfitting**.

With two categories, an odd K avoids ties.

---

## 14. Quick questions

**Q1. What does K mean?**

The number of neighbors that vote. In our program, K is 3.

**Q2. Why do we scale the data?**

So that weight and sweetness both get a fair say. Without scaling, the feature with bigger numbers takes over.

**Q3. Why do we not call `fit_transform` on the test data?**

Because the scaler should learn only from the training data. Learning from the test data would be peeking at the exam.

**Q4. What does `fit()` do in KNN?**

It mostly stores the training examples. The real work happens when we call `predict()`.

**Q5. What is the difference between `predict()` and `kneighbors()`?**

`predict()` gives the final answer. `kneighbors()` shows which neighbors voted and how far away they are.

**Q6. What if I type a 5000 g watermelon?**

It will still say apple or lemon, because those are the only names it knows. It cannot say "I don't know".

**Q7. Is KNN the same as K-Means?**

No. KNN uses examples with known names. K-Means has no names and makes groups by itself.
