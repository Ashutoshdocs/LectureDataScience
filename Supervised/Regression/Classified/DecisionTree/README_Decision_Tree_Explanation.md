# Decision Tree: Play Outside or Stay Home?

A beginner-friendly, line-by-line explanation of `tree_demo.py`.

**Contents**

1. [What are we building?](#1-what-are-we-building)
2. [Install the libraries](#2-install-the-libraries)
3. [Import the tools](#3-import-the-tools)
4. [Step 1: Create the weather data](#4-step-1-create-the-weather-data)
5. [Step 2: Split the data](#5-step-2-split-the-data)
6. [Step 3: Grow the tree](#6-step-3-grow-the-tree)
7. [How the tree chooses its questions](#7-how-the-tree-chooses-its-questions)
8. [Step 4: Test the tree](#8-step-4-test-the-tree)
9. [Step 5: Print the rules](#9-step-5-print-the-rules)
10. [Step 6: Compare the features](#10-step-6-compare-the-features)
11. [Step 7: Draw the tree](#11-step-7-draw-the-tree)
12. [Step 8: Live demo](#12-step-8-live-demo)
13. [Complete program](#13-complete-program)
14. [The whole process in one picture](#14-the-whole-process-in-one-picture)
15. [Try changing the depth](#15-try-changing-the-depth)
16. [Quick questions](#16-quick-questions)

---

## 1. What are we building?

We want the computer to look at the **temperature** and whether it is **raining**, and decide: **play** outside or **stay home**?

A Decision Tree answers by asking simple yes/no questions, one after another. This is the tree our program builds:

```mermaid
flowchart TD
    A{"Is it raining?"} -->|No| B{"Is it 34 degrees or cooler?"}
    A -->|Yes| C["STAY HOME"]
    B -->|Yes| D["PLAY"]
    B -->|No| E["STAY HOME"]
```

We do not write these questions ourselves. We give the computer examples of past days, and it finds the questions.

Some words to know:

| Word | Meaning | In our tree |
|---|---|---|
| **Root** | The first question, at the top | Is it raining? |
| **Node** | Any box in the tree | Any question or answer |
| **Branch** | The path you follow after an answer | Yes or no |
| **Leaf** | A final answer | PLAY or STAY HOME |
| **Depth** | The most questions you may have to answer | 2 |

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
| scikit-learn | Provides the Decision Tree and the testing tools |

---

## 3. Import the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
```

| Line imports | Why we need it |
|---|---|
| `numpy as np` | Stores the days. `np` is a short nickname |
| `matplotlib.pyplot as plt` | Saves the picture. `plt` is a short nickname |
| `DecisionTreeClassifier` | The Decision Tree model |
| `export_text` | Prints the tree's rules as text |
| `plot_tree` | Draws the tree as a picture |
| `train_test_split` | Divides the days into a learning group and an exam group |
| `accuracy_score` | Calculates the share of correct answers |

---

## 4. Step 1: Create the weather data

```python
X = np.array([
    [22, 0], [25, 0], [28, 0], [24, 0], [30, 0], [26, 0], [21, 0], [27, 0],
    [38, 0], [40, 0], [37, 0], [41, 0],
    [22, 1], [25, 1], [28, 1], [24, 1], [30, 1], [39, 1], [26, 1], [21, 1],
])
y = np.array(["play"] * 8 + ["stay home"] * 12)
feature_names = ["temperature", "raining"]
```

### What is `X`?

`X` is the information we give the computer. It is a table with 20 rows and 2 columns:

- Each **row** is one day.
- The first **column** is the temperature in degrees Celsius.
- The second **column** is rain: `1` means yes and `0` means no.

So `[22, 0]` is a day with 22 degrees and no rain. Temperature and rain are called **features**. We write rain as a number because scikit-learn needs numbers for its features.

### What is `y`?

`y` holds what we did on each day. These answers are called **labels**. They can stay as words.

| Rows | Weather | Label |
|---|---|---|
| First 8 | Dry and pleasant | play |
| Next 4 | Dry but very hot | stay home |
| Last 8 | Raining | stay home |

`["play"] * 8` makes a list with "play" written 8 times, and `+` joins it to 12 copies of "stay home".

**Important:** `X` and `y` match by position. Also notice that we never tell the computer *why* we stayed home. It must discover that.

### What is `feature_names`?

These are readable names for the two columns. We use them later when we print and draw the tree.

---

## 5. Step 2: Split the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

We hide some days and use them later as an exam. Testing on days the tree already knows would be like giving out the exam answers beforehand.

| Setting | Meaning |
|---|---|
| `test_size=0.25` | Keep 25% for the exam: 5 days. The other 15 are for training |
| `random_state=42` | Make the same random split every time. The number 42 is not special |
| `stratify=y` | Keep the same mix of "play" and "stay home" in both groups |

The function returns four results:

| Variable | Contains |
|---|---|
| `X_train` | Weather of the 15 training days |
| `X_test` | Weather of the 5 exam days |
| `y_train` | Answers for the 15 training days |
| `y_test` | Answers for the 5 exam days |

---

## 6. Step 3: Grow the tree

```python
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
```

- `DecisionTreeClassifier(...)` creates an empty tree.
- `max_depth=3` means "never ask more than 3 questions in a row".
- `random_state=42` keeps the result the same every time, for example if two questions are equally good.
- `fit` means "learn from these examples". This is where the tree finds its questions.

Our tree needs only 2 levels of questions, so it stops before it reaches the limit of 3.

### Why do we limit the depth?

A tree without a limit can keep asking questions until it has memorised every example, even the unusual ones. It then does badly on new days. This is called **overfitting**.

### Do we need to scale the features?

No. KNN needs scaling because it measures distances. A tree only asks whether one feature is above or below a value, so big numbers have no advantage.

---

## 7. How the tree chooses its questions

All of this happens inside `model.fit(...)`.

A good question separates the answers cleanly. To compare questions, the tree uses a "mess score" called **Gini impurity**:

```math
\text{Gini} = 1 - (\text{share of play})^2 - (\text{share of stay home})^2
```

- **0** means perfectly tidy: every day in the group has the same answer.
- **0.5** is the messiest possible with two answers: half and half.

### At the start

The 15 training days have 6 "play" and 9 "stay home":

```math
\text{Gini} = 1 - \left(\frac{6}{15}\right)^2 - \left(\frac{9}{15}\right)^2 = 1 - 0.16 - 0.36 = 0.48
```

### Comparing two possible first questions

**Question A: "Is it raining?"**

| Group | Play | Stay home | Gini |
|---|---:|---:|---:|
| Raining | 0 | 6 | 0 |
| Dry | 6 | 3 | 0.444 |

We combine the two scores. Bigger groups count more:

```math
\frac{6}{15} \times 0 + \frac{9}{15} \times 0.444 = 0.267
```

**Question B: "Is it 34 degrees or cooler?"**

| Group | Play | Stay home | Gini |
|---|---:|---:|---:|
| 34 or cooler | 6 | 6 | 0.5 |
| Hotter than 34 | 0 | 3 | 0 |

```math
\frac{12}{15} \times 0.5 + \frac{3}{15} \times 0 = 0.4
```

A lower score is better. The tree tries every useful temperature line too, and none of them scores below 0.4. So **"Is it raining?"** wins and becomes the root.

### The next question

The rainy group is already tidy, so it becomes a leaf. The dry group is still mixed, so the tree asks again: "Is it 34 degrees or cooler?"

| Dry group | Play | Stay home | Gini |
|---|---:|---:|---:|
| 34 or cooler | 6 | 0 | 0 |
| Hotter than 34 | 0 | 3 | 0 |

Every group is now tidy, so the tree stops.

### Where does 34 come from?

Nobody typed 34. Among the dry training days, the hottest "play" day was 30 and the coolest "stay home" day was 38. The tree draws its line halfway:

```math
\frac{30 + 38}{2} = 34
```

There is also a dry day of 37 degrees in our data, but it was hidden in the exam group, so the tree never saw it.

---

## 8. Step 4: Test the tree

```python
predictions = model.predict(X_test)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

`predict` takes each exam day, starts at the root, follows the answers, and returns the leaf it reaches. We do not show it the real answers.

The program prints:

```text
Real answers : ['play' 'play' 'stay home' 'stay home' 'stay home']
Model guesses: ['play' 'play' 'stay home' 'stay home' 'stay home']
Accuracy     : 1.0
```

Accuracy is the share of correct answers:

```math
\text{Accuracy} = \frac{\text{correct answers}}{\text{total answers}} = \frac{5}{5} = 1.0
```

> **Be careful with this 100%.** The exam has only 5 days, and we made the data with a very clear pattern. One mistake would drop the score to 80%. Real data is usually harder.

---

## 9. Step 5: Print the rules

```python
print("\nRules the tree learned:")
print(export_text(model, feature_names=feature_names))
```

- `\n` starts a new line, which leaves a gap before the text.
- `export_text` turns the tree into text that people can read.

The output is:

```text
|--- raining <= 0.50
|   |--- temperature <= 34.00
|   |   |--- class: play
|   |--- temperature >  34.00
|   |   |--- class: stay home
|--- raining >  0.50
|   |--- class: stay home
```

How to read it:

- Each step to the right is one question deeper.
- `raining <= 0.50` looks strange, but rain is only ever 0 or 1. So "0.5 or less" means **not raining**, and "more than 0.5" means **raining**.
- `class` is the final answer.

In plain words: **if it is dry and 34 degrees or cooler, play. Otherwise, stay home.**

---

## 10. Step 6: Compare the features

```python
for name, score in zip(feature_names, model.feature_importances_):
    print(f"Importance of {name}: {score:.2f}")
```

- `feature_importances_` shows how much each feature helped to tidy the groups. The scores add up to 1.
- `zip` pairs each name with its score.
- `{score:.2f}` shows two digits after the decimal point.

```text
Importance of temperature: 0.56
Importance of raining: 0.44
```

### Why is temperature higher if rain is the first question?

Because importance measures how much mess each question removed, not which one came first:

| Question | Mess before | Mess after | Removed | Share of the total 0.48 |
|---|---:|---:|---:|---:|
| Raining? | 0.480 | 0.267 | 0.213 | 0.44 |
| 34 or cooler? | 0.267 | 0 | 0.267 | 0.56 |

---

## 11. Step 7: Draw the tree

```python
plt.figure(figsize=(9, 6))
plot_tree(model, feature_names=feature_names,
          class_names=list(model.classes_), filled=True, fontsize=10)
plt.savefig("decision_tree.png")
print("Picture saved as decision_tree.png")
```

| Code | Meaning |
|---|---|
| `plt.figure(figsize=(9, 6))` | Make a picture 9 inches wide and 6 inches tall |
| `feature_names=...` | Show "temperature" and "raining" in the questions |
| `class_names=list(model.classes_)` | Show "play" and "stay home" in the boxes |
| `filled=True` | Color the boxes. A stronger color means a tidier group |
| `fontsize=10` | Set the text size |
| `plt.savefig(...)` | Save the picture in the current folder |

In the picture, orange boxes lean towards "play" and blue boxes lean towards "stay home".

### Reading one box

The box at the top contains:

| Line in the box | Meaning |
|---|---|
| `raining <= 0.5` | The question. Go left if true, right if false |
| `gini = 0.48` | The mess score |
| `samples = 15` | How many training days reached this box |
| `value = [6, 9]` | 6 days of "play" and 9 days of "stay home" |
| `class = stay home` | The most common answer in this box |

---

## 12. Step 8: Live demo

This part lets you type a day and get an answer.

### Ask for a day

```python
while True:
    text = input("\nTemperature and rain (1=yes, 0=no), e.g. 25 0 (or q to quit): ")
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
        temperature, raining = [float(part) for part in text.split()]
    except ValueError:
        print("Please type two numbers with a space, like 25 0")
        continue
```

- `text.split()` cuts `"25 0"` into `"25"` and `"0"`.
- `float(part)` turns each piece into a number.
- If the user types a word, or only one number, Python raises a `ValueError`. We catch it and show a polite message.
- `continue` goes back to the start of the loop and asks again.

### Predict and print

```python
    print("Final answer:", model.predict([[temperature, raining]])[0])
```

- `[[temperature, raining]]` has double brackets because the model expects a table, even for one day.
- `[0]` takes the single answer out of the result.

### Examples

| You type | Final answer | Path through the tree |
|---|---|---|
| `25 0` | play | Dry, then 34 or cooler |
| `25 1` | stay home | Raining. It never asks about temperature |
| `40 0` | stay home | Dry, then hotter than 34 |
| `34 0` | play | Exactly on the line counts as "34 or cooler" |
| `34.1 0` | stay home | Just over the line |
| `-10 0` | play | Dry, then 34 or cooler. See the note below |

> **Why "play" at minus 10 degrees?** The training data has no cold days. The coolest was 21 degrees. The tree never learned that it can be too cold, so it only checks for "too hot". A model cannot know what its data never showed.

---

## 13. Complete program

Save this as `tree_demo.py`:

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# STEP 1: The data. Each row is one day: [temperature in C, raining? 1=yes 0=no]
X = np.array([
    [22, 0], [25, 0], [28, 0], [24, 0], [30, 0], [26, 0], [21, 0], [27, 0],
    [38, 0], [40, 0], [37, 0], [41, 0],
    [22, 1], [25, 1], [28, 1], [24, 1], [30, 1], [39, 1], [26, 1], [21, 1],
])
y = np.array(["play"] * 8 + ["stay home"] * 12)
feature_names = ["temperature", "raining"]

# STEP 2: Keep some days aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# STEP 3: Create the tree and let it learn
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# STEP 4: Test it on days it has never seen
predictions = model.predict(X_test)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))

# STEP 5: Print the rules it discovered
print("\nRules the tree learned:")
print(export_text(model, feature_names=feature_names))

# STEP 6: Which question mattered more?
for name, score in zip(feature_names, model.feature_importances_):
    print(f"Importance of {name}: {score:.2f}")

# STEP 7: Draw the tree
plt.figure(figsize=(9, 6))
plot_tree(model, feature_names=feature_names,
          class_names=list(model.classes_), filled=True, fontsize=10)
plt.savefig("decision_tree.png")
print("Picture saved as decision_tree.png")

# STEP 8: Live demo
while True:
    text = input("\nTemperature and rain (1=yes, 0=no), e.g. 25 0 (or q to quit): ")
    if text.strip().lower() == "q":
        break
    try:
        temperature, raining = [float(part) for part in text.split()]
    except ValueError:
        print("Please type two numbers with a space, like 25 0")
        continue
    print("Final answer:", model.predict([[temperature, raining]])[0])
```

Run it:

```bash
python tree_demo.py
```

On Mac or Linux, you may need `python3` instead of `python`.

---

## 14. The whole process in one picture

```mermaid
flowchart TD
    A["20 days with known answers"] --> B["Split the data"]
    B --> C["15 training days"]
    B --> D["5 exam days"]
    C --> E["Try questions and keep the best one"]
    E --> F{"Are the groups tidy, or is the depth limit reached?"}
    F -->|No| E
    F -->|Yes| G["Finished tree"]
    G --> H["Predict the exam days"]
    D --> H
    H --> I["Compare with the real answers"]
    I --> J["Accuracy"]
```

---

## 15. Try changing the depth

In Step 3, change `max_depth=3` to another value and run the program again.

| `max_depth` | Accuracy | What happens |
|---|---:|---|
| `1` | 0.8 | Only one question: rain. It cannot learn "too hot", so `40 0` wrongly gives "play" |
| `2` | 1.0 | Enough for both questions |
| `3` | 1.0 | Our choice. It builds the same tree as 2 |
| `None` | 1.0 | No limit. It still builds the same tree, because our data is so clean |

- **Too simple:** the tree misses the pattern. This is called **underfitting**.
- **Too deep:** the tree memorises examples. This is called **overfitting**. You will not see it with our clean data, but it is common with real data.

---

## 16. Quick questions

**Q1. Who writes the questions in the tree?**

Nobody. The tree finds them from the examples when we call `fit()`.

**Q2. What does a Gini of 0 mean?**

Every day in the group has the same answer, so there is nothing more to ask.

**Q3. Why does the tree say `raining <= 0.50`?**

Rain is stored as 0 or 1, and 0.5 is halfway between them. So it is just a yes/no question about rain.

**Q4. What does `max_depth` do?**

It limits how many questions the tree can ask in a row. This helps to prevent overfitting.

**Q5. Do we need to scale the data?**

No. The tree compares one feature at a time with a value, so the size of the numbers does not matter.

**Q6. Can a Decision Tree predict a number?**

Yes. In scikit-learn, this is `DecisionTreeRegressor`. Each leaf then gives an average value.

**Q7. What is a Random Forest?**

Many slightly different trees that vote together. It is usually more reliable than one tree.
