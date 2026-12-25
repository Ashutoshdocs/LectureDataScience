# K-Nearest Neighbors (KNN) for Complete Beginners

You need no maths or machine learning background to read this. By the end you will know what KNN is, understand every line of a working program, and be able to demo it to someone else.

**Contents**

1. [The idea in one minute](#1-the-idea-in-one-minute)
2. [Words you need to know](#2-words-you-need-to-know)
3. [How it works, step by step](#3-how-it-works-step-by-step)
4. [Set up your computer](#4-set-up-your-computer)
5. [The code, explained in plain sentences](#5-the-code-explained-in-plain-sentences)
6. [What you will see](#6-what-you-will-see)
7. [How to demo it](#7-how-to-demo-it)
8. [Strengths, weaknesses and common mistakes](#8-strengths-weaknesses-and-common-mistakes)
9. [Questions people may ask you](#9-questions-people-may-ask-you)

---

## 1. The idea in one minute

You move to a new town and want to know whether your street is noisy. You ask the 3 nearest neighbors. Two say "noisy" and one says "quiet". You go with the majority: noisy.

That is the whole algorithm. To decide what a new thing is, KNN finds the most similar things it already knows and lets them **vote**.

The **K** is simply how many neighbors you ask. If K is 3, you ask 3.

**Everyday uses:** suggesting products liked by similar shoppers, recognising handwritten digits, spotting unusual card payments.

---

## 2. Words you need to know

| Word | Plain meaning | In our example |
|---|---|---|
| **Machine learning** | The computer learns from examples instead of you writing the rule | Learning from known fruits |
| **Feature** | A piece of information you give the computer | Weight and sweetness |
| **Label** | The answer you want | Apple or lemon |
| **Classification** | Choosing a category | Deciding which fruit it is |
| **Distance** | How different two things are. Small distance means very similar | How far apart two dots are on a chart |
| **K** | How many neighbors vote | 3 |
| **Training** | Giving the computer examples with their answers | Showing it 12 fruits |
| **Testing** | Checking it on examples it has not seen | Asking it about 4 other fruits |

---

## 3. How it works, step by step

Imagine every fruit as a dot on a chart. Weight goes left to right, and sweetness goes bottom to top:

```text
sweet
  8 |                       A    A
  7 |                    A  A  A        A = apple
  6 |                      A     A      L = lemon
  5 |                                   ? = mystery fruit
  4 |               ?
  3 |          L  L
  2 |      L  L  L
  1 |       L       L
    +--------------------------------
      90g        130g         180g
```

To name the mystery fruit:

1. **Measure** the distance from `?` to every known fruit.
2. **Sort** them from nearest to farthest.
3. **Pick** the K nearest.
4. **Vote.** The most common label wins.

### How is distance measured?

It is the straight-line distance, as if you used a ruler on the chart:

```text
distance = square root of ( (difference in weight)^2 + (difference in sweetness)^2 )
```

Our mystery fruit weighs 130 g and has sweetness 4. Compare it with two known fruits:

```text
Lemon (115 g, sweetness 3):  square root of (15^2 + 1^2) = square root of 226 = 15.0
Apple (150 g, sweetness 7):  square root of (20^2 + 3^2) = square root of 409 = 20.2
```

The lemon is nearer, so it is more similar.

### A hidden problem: unfair features

Look at those numbers again. The weight differences were 15 and 20, while the sweetness differences were only 1 and 3. Weight almost completely decided the result, just because grams are bigger numbers. Sweetness was barely heard.

The fix is called **scaling**. We convert both features to a similar range so that both get a fair say. In KNN this step matters a lot, and our code does it.

### How do you choose K?

- **K too small (such as 1):** one odd neighbor can mislead you. It is like believing a single rumour. This is called **overfitting**.
- **K too large:** you ask the whole town, including people far away who know nothing about your street. This is called **underfitting**.
- **Good habit:** start with 3 or 5, try several values, and keep the one that does best on data the model has not seen. With two categories, an odd K avoids ties.

---

## 4. Set up your computer

1. Install Python from [python.org](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH** during installation.
2. Open a terminal (Command Prompt on Windows, Terminal on Mac).
3. Install the three tools we need:

```bash
pip install numpy matplotlib scikit-learn
```

If `pip` is not found, use `python -m pip install ...` or `python3 -m pip install ...`.

| Tool | What it does |
|---|---|
| `numpy` | Stores lists and tables of numbers |
| `matplotlib` | Draws charts |
| `scikit-learn` | Contains ready-made machine learning models |

---

## 5. The code, explained in plain sentences

The complete program is `knn_demo.py`. If you do not have that file, create one with that name and paste the Python blocks below into it, in order. Together they make the whole program.

### Bring in the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
```

- `import` means "fetch this toolbox so I can use it", and `as np` gives it a short nickname.
- `KNeighborsClassifier` is the KNN model.
- `StandardScaler` does the scaling that makes the features fair.
- `train_test_split` divides the data into a learning part and an exam part.
- `accuracy_score` marks the exam.

### Step 1: The data

```python
# STEP 1: The data. Each row is one fruit: [weight in grams, sweetness 1-10]
X = np.array([
    [150, 7], [160, 8], [170, 7], [155, 6], [165, 7], [175, 8], [145, 7], [180, 6],
    [100, 2], [110, 3], [95, 1], [105, 2], [115, 3], [90, 2], [120, 1], [108, 2],
])
y = np.array(["apple"] * 8 + ["lemon"] * 8)
```

- `X` is a table of 16 made-up fruits. `[150, 7]` means a fruit of 150 grams with sweetness 7.
- `y` holds the answers. `["apple"] * 8` is a quick way to write the word "apple" 8 times.
- The first 8 rows are apples and the last 8 are lemons, so the two lists match by position.
- A line starting with `#` is a comment. It is a note for humans and the computer ignores it.

### Step 2: Keep some fruits aside

```python
# STEP 2: Keep some fruits aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

- We hide some fruits so we can test the model fairly. Testing it on fruits it already knows would be like giving out the exam answers beforehand.
- `test_size=0.25` keeps 25% for the exam. That is 4 fruits, leaving 12 to learn from.
- `random_state=42` makes the shuffle the same every time, so you get the same results as this guide. The number 42 has no special meaning.
- `stratify=y` keeps an equal mix of apples and lemons in both parts.

### Step 3: Make the features fair

```python
# STEP 3: Put weight and sweetness on the same scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

- The scaler rewrites each number as "how far above or below average is this?" An average fruit becomes 0, a heavier one becomes positive, and a lighter one becomes negative.
- `fit_transform` does two jobs: it learns the averages from the training fruits, then converts them.
- For the test fruits we use only `transform`. We reuse the averages already learned. Learning new ones from the test fruits would be a way of peeking at the exam.

### Step 4: Give the model its memory

```python
# STEP 4: Create the model and give it the fruits to remember
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train_scaled, y_train)
```

- `n_neighbors=3` is our K. Three neighbors will vote.
- `fit` usually means "learn", but KNN mostly just **stores** the fruits. The real work happens later, when you ask a question. For this reason KNN is nicknamed a **lazy learner**.

### Step 5: Take the exam

```python
# STEP 5: Test it on fruits it has never seen
predictions = model.predict(X_test_scaled)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

- `predict` finds the 3 nearest neighbors of each hidden fruit and takes the vote.
- **Accuracy** is the share of correct answers. 1.0 means 100%.

### Step 6: Draw the fruits

```python
# STEP 6: Draw the fruits
for name, color in [("apple", "red"), ("lemon", "gold")]:
    rows = X[y == name]
    plt.scatter(rows[:, 0], rows[:, 1], color=color, label=name)
plt.xlabel("Weight (grams)")
plt.ylabel("Sweetness (1-10)")
plt.legend()
plt.savefig("knn_fruits.png")
print("Picture saved as knn_fruits.png")
```

- The `for` loop runs twice: once for apples in red and once for lemons in gold.
- `X[y == name]` means "only the rows with this name".
- `rows[:, 0]` is the first column (weight) and `rows[:, 1]` is the second (sweetness). Python counts from 0.
- `savefig` saves the picture in the folder you are working in.

### Step 7: Live demo

```python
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

- `while True` repeats forever, so the audience can keep trying fruits. Typing `q` runs `break`, which leaves the loop.
- `text.split()` cuts "140 5" into two pieces, and `float` turns each piece into a number.
- If someone types nonsense, `try` and `except` show a polite message instead of crashing.
- `scaler.transform` converts the new fruit in the same way as the others. Forgetting this is a classic mistake.
- `kneighbors` returns how far away the 3 nearest fruits are, and where they sit in the training list.
- The inner `for` loop prints each neighbor, so people can **see** who voted. The last line prints the winner.

---

## 6. What you will see

Run the program from the folder that contains it:

```bash
python knn_demo.py
```

(On Mac or Linux, use `python3`.)

```text
Real answers : ['apple' 'lemon' 'apple' 'lemon']
Model guesses: ['apple' 'lemon' 'apple' 'lemon']
Accuracy     : 1.0
Picture saved as knn_fruits.png
```

Type `135 5` and you get:

```text
The 3 nearest neighbors are:
  apple (150 g, sweetness 7), distance 0.88
  lemon (115 g, sweetness 3), distance 0.96
  apple (165 g, sweetness 7), distance 1.17
Final answer: apple
```

**In plain words:** two apples and one lemon voted, so apple wins 2 to 1. The distances are small numbers like 0.88 because they are measured after scaling, not in grams.

> **Be honest about the 100%.** Our apples and lemons are very different and the exam has only 4 fruits. Real data overlaps more, and scores are usually lower.

---

## 7. How to demo it

This takes about 5 minutes.

**Before you start:** run the program once, open `knn_fruits.png`, and keep the program waiting for input.

1. **Play it with people.** Pick someone and ask the 3 people sitting nearest to them "tea or coffee?" Guess that the chosen person likes whatever the majority said. Then say, "You have just been a KNN with K equal to 3."
2. **Show the picture.** "Red dots are apples and gold dots are lemons. Similar fruits sit close together."
3. **Type these fruits live.** Ask the audience to point to the spot on the picture before you press Enter:

| Type this | The program says | What to say |
|---|---|---|
| `160 7` | apple | "All 3 neighbors are apples. An easy case." |
| `100 2` | lemon | "All 3 are lemons. The first distance is 0.00 because it already knows an identical fruit." |
| `130 4` | lemon | "It is in the gap, but the nearest three are lemons." |
| `135 5` | apple | "The vote is split 2 to 1. A small change flipped the answer." |

4. **Let someone from the audience invent a fruit.**
5. **Finish with one line:** "Tell me who your neighbors are, and I will tell you what you are."

**Extra experiment:** in Step 4, change `n_neighbors=3` to `n_neighbors=12` and run it again. The accuracy drops to 0.5, no better than a coin toss. There are only 12 training fruits, 6 apples and 6 lemons, so everybody votes every time and it is always a tie. This shows why a huge K is bad. (The words "The 3 nearest" in the printed message will not change, but 12 will be listed.)

---

## 8. Strengths, weaknesses and common mistakes

**Strengths**

- It is one of the easiest algorithms to understand and explain.
- It has almost no training time.
- It can follow oddly shaped patterns, because it assumes nothing about their shape.

**Weaknesses**

- It gets slow with lots of data, because it may have to compare each new item with a great many stored ones.
- It must keep all the training data in memory.
- It struggles with a very large number of features, because everything starts to seem equally far away. This is called the **curse of dimensionality**.

**Common mistakes**

- **Forgetting to scale.** The feature with the biggest numbers takes over.
- **Scaling the training data but not the new item.** The two can no longer be compared.
- **Picking K without testing.** Try several values.
- **Uneven groups.** If 95% of your examples are apples, apples will tend to win votes just by being everywhere.

---

## 9. Questions people may ask you

**Is KNN the same as K-Means?**
No. KNN uses examples with known answers to label something new. K-Means has no answers and sorts things into groups by itself. The K means something different in each.

**Can it use more than two features?**
Yes. You could add color and size. The distance formula simply gets more parts.

**Can it predict a number instead of a category?**
Yes. It takes the average of the neighbors' values instead of a vote. In scikit-learn this is `KNeighborsRegressor`.

**What if I type a fruit that is neither, such as a 5000 g watermelon?**
It will still answer apple or lemon, because those are the only labels it knows. It cannot say "I don't know".

### Remember it in one sentence

> KNN finds the K most similar examples it remembers and goes with the majority vote.
