# Decision Tree Classifier for Complete Beginners

You need no maths or machine learning background to read this. By the end you will know what a Decision Tree is, understand every line of a working program, and be able to demo it to someone else.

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

Think of the game "20 Questions". Someone thinks of an animal, and you ask yes/no questions: "Does it fly?" "Is it bigger than a cat?" Each answer removes some possibilities until only one is left.

A Decision Tree plays the same game. Here is how you might decide whether to play outside:

```text
                Is it raining?
                /            \
              No              Yes
              /                 \
     Is it too hot?          STAY HOME
       /        \
     No          Yes
     /             \
   PLAY         STAY HOME
```

The clever part is that **you do not write these questions**. You give the computer past examples, and it discovers which questions to ask and in what order.

**Everyday uses:** deciding whether to approve a loan, helping support staff find a fault, predicting which customers will leave.

---

## 2. Words you need to know

| Word | Plain meaning | In our example |
|---|---|---|
| **Machine learning** | The computer finds the rule from examples instead of you writing it | Learning from past days |
| **Feature** | A piece of information you give the computer | Temperature, and whether it is raining |
| **Label** | The answer you want | Play or stay home |
| **Classification** | Choosing a category | Deciding between play and stay home |
| **Node** | A box in the tree | Any question or answer |
| **Root** | The first question, at the top | Is it raining? |
| **Branch** | The path you follow after an answer | Yes or no |
| **Leaf** | A final answer, with no more questions | PLAY |
| **Depth** | How many questions deep the tree goes | 2 |

The tree is drawn upside down: the root is at the top and the leaves are at the bottom.

---

## 3. How it works, step by step

### How does it choose the best question?

A good question separates the answers cleanly. Imagine a box of mixed red and blue balls. A great question leaves you with one box of only red and one box of only blue. A useless question leaves you with two boxes that are just as mixed as before.

The computer tries the possible questions, such as "Is it raining?" or "Is it hotter than 34?", and keeps the one that leaves the groups least mixed. Then it repeats this inside each group.

### Measuring how mixed a group is

The measure is called **Gini impurity**. Think of it as a "mess score":

```text
Gini = 1 - (share of play)^2 - (share of stay home)^2
```

- **0** means perfectly tidy. Everyone in the group has the same answer.
- **0.5** is the messiest possible with two answers, when the split is half and half.

Our program learns from 15 days: 6 "play" and 9 "stay home".

```text
At the start:  6 play, 9 stay home
Gini = 1 - (6/15)^2 - (9/15)^2 = 1 - 0.16 - 0.36 = 0.48   (quite messy)

After asking "Is it raining?"
  Raining group:      0 play, 6 stay home  ->  Gini = 0      (perfectly tidy)
  Not raining group:  6 play, 3 stay home  ->  Gini = 0.44   (still messy, ask again)

After asking the dry days "Is it hotter than 34?"
  Cooler group:  6 play, 0 stay home  ->  Gini = 0
  Hotter group:  0 play, 3 stay home  ->  Gini = 0
```

Every group is now tidy, so the tree stops.

### When does it stop?

It stops when a group is completely tidy, or when it reaches a limit you set, such as a maximum depth.

### The big danger: overfitting

A tree with no limit can keep asking questions until it has memorised every example, including the flukes. It is like a student who memorises last year's answers word for word and then fails when the questions change. This is called **overfitting**.

The cure is to limit the tree, for example with `max_depth`. This is called **pruning**, like trimming a real tree.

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

The complete program is `tree_demo.py`. If you do not have that file, create one with that name and paste the Python blocks below into it, in order. Together they make the whole program.

### Bring in the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
```

- `import` means "fetch this toolbox so I can use it", and `as np` gives it a short nickname.
- `DecisionTreeClassifier` is the tree itself.
- `export_text` prints the tree as words, and `plot_tree` draws it as a picture.
- `train_test_split` divides the data into a learning part and an exam part.
- `accuracy_score` marks the exam.

### Step 1: The data

```python
# STEP 1: The data. Each row is one day: [temperature in C, raining? 1=yes 0=no]
X = np.array([
    [22, 0], [25, 0], [28, 0], [24, 0], [30, 0], [26, 0], [21, 0], [27, 0],
    [38, 0], [40, 0], [37, 0], [41, 0],
    [22, 1], [25, 1], [28, 1], [24, 1], [30, 1], [39, 1], [26, 1], [21, 1],
])
y = np.array(["play"] * 8 + ["stay home"] * 12)
feature_names = ["temperature", "raining"]
```

- `X` is a table of 20 made-up days. `[22, 0]` means 22 degrees and not raining.
- Computers prefer numbers, so we write rain as 1 for yes and 0 for no.
- `y` holds the answers. The first 8 days (pleasant and dry) are "play". The next 4 (too hot) and the last 8 (raining) are "stay home".
- `feature_names` gives the columns readable names for printing.
- Notice that we never tell the computer **why** we stayed home. It has to work that out.
- A line starting with `#` is a comment. It is a note for humans and the computer ignores it.

### Step 2: Keep some days aside

```python
# STEP 2: Keep some days aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

- We hide some days so we can test the tree fairly. Testing it on days it has already seen would be like giving out the exam answers beforehand.
- `test_size=0.25` keeps 25% for the exam. That is 5 days, leaving 15 to learn from.
- `random_state=42` makes the shuffle the same every time, so you get the same results as this guide. The number 42 has no special meaning.
- `stratify=y` keeps the same mix of "play" and "stay home" in both parts.

### Step 3: Grow the tree

```python
# STEP 3: Create the tree and let it learn
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
```

- `max_depth=3` means "never ask more than 3 questions in a row". This is our protection against memorising.
- `fit` means "learn from these examples". This is where the computer tries the questions and keeps the best ones.
- Our tree needs only 2 levels, so it stops before reaching the limit.

### Step 4: Take the exam

```python
# STEP 4: Test it on days it has never seen
predictions = model.predict(X_test)
print("Real answers :", y_test)
print("Model guesses:", predictions)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

- `predict` walks each hidden day down the tree, from the root to a leaf, and returns the leaf's answer.
- **Accuracy** is the share of correct answers. 1.0 means 100%.

### Step 5: Read the rules

```python
# STEP 5: Print the rules it discovered
print("\nRules the tree learned:")
print(export_text(model, feature_names=feature_names))
```

- This prints the tree as text, so anyone can read how it thinks. Few machine learning models can do this.
- `\n` simply means "start a new line".

### Step 6: Which question mattered more?

```python
# STEP 6: Which question mattered more?
for name, score in zip(feature_names, model.feature_importances_):
    print(f"Importance of {name}: {score:.2f}")
```

- `feature_importances_` shows how much each feature helped to tidy up the groups. The scores add up to 1.
- `zip` pairs each name with its score, and `:.2f` shows two digits after the decimal point.

### Step 7: Draw the tree

```python
# STEP 7: Draw the tree
plt.figure(figsize=(9, 6))
plot_tree(model, feature_names=feature_names,
          class_names=list(model.classes_), filled=True, fontsize=10)
plt.savefig("decision_tree.png")
print("Picture saved as decision_tree.png")
```

- `figsize` sets the size of the picture in inches.
- `filled=True` colors the boxes. A stronger color means a tidier group.
- `fontsize=10` keeps the text small enough that the boxes do not cover the True and False labels.
- `savefig` saves the picture in the folder you are working in.

### Step 8: Live demo

```python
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

- `while True` repeats forever, so the audience can keep trying days. Typing `q` runs `break`, which leaves the loop.
- `text.split()` cuts "25 0" into two pieces, and `float` turns each piece into a number.
- If someone types nonsense, `try` and `except` show a polite message instead of crashing.
- `[[temperature, raining]]` has double brackets because the model expects a table, even for one day. The `[0]` at the end takes the single answer out of the list.

---

## 6. What you will see

Run the program from the folder that contains it:

```bash
python tree_demo.py
```

(On Mac or Linux, use `python3`.)

```text
Real answers : ['play' 'play' 'stay home' 'stay home' 'stay home']
Model guesses: ['play' 'play' 'stay home' 'stay home' 'stay home']
Accuracy     : 1.0

Rules the tree learned:
|--- raining <= 0.50
|   |--- temperature <= 34.00
|   |   |--- class: play
|   |--- temperature >  34.00
|   |   |--- class: stay home
|--- raining >  0.50
|   |--- class: stay home

Importance of temperature: 0.56
Importance of raining: 0.44
Picture saved as decision_tree.png
```

### Reading the rules

- `raining <= 0.50` looks odd, but rain is only ever 0 or 1. So "0.5 or less" means "not raining", and "more than 0.5" means "raining".
- Each step to the right is one question deeper.
- In plain words: **if it is dry and 34 degrees or cooler, play. Otherwise, stay home.**

### Where did 34 come from?

Nobody typed 34. Among the dry training days, the hottest "play" day was 30 and the coolest "stay home" day was 38. The tree put its line exactly halfway between them.

### Reading the picture

| Line in the box | Meaning |
|---|---|
| `raining <= 0.5` | The question. Go left if true, right if false |
| `gini` | The mess score. 0 means tidy |
| `samples` | How many training days reached this box |
| `value` | How many days of each kind: [play, stay home] |
| `class` | The most common answer in this box |

> **Be honest about the 100%.** We made this data with a clear pattern, and the exam has only 5 days. Real data is messier and scores are usually lower.

---

## 7. How to demo it

This takes about 5 minutes.

**Before you start:** run the program once, open `decision_tree.png`, and keep the program waiting for input.

1. **Play a quick game.** Ask someone to think of an animal, and guess it with yes/no questions. Then say, "Each question cut down the possibilities. A Decision Tree does the same."
2. **Show the data in Step 1.** "I gave the computer 20 days and what we did. I never mentioned any rule."
3. **Show the picture.** "These are the questions it invented by itself."
4. **Type these days live.** Follow the path on the picture with your finger before you press Enter:

| Type this | The program says | What to say |
|---|---|---|
| `25 0` | play | "Dry, and 34 or below. We land on play." |
| `25 1` | stay home | "Same temperature, but raining. It never even asks about temperature." |
| `40 0` | stay home | "Dry, but too hot." |
| `34 0` | play | "Exactly on the line. The rule says 34 or below, so play." |
| `34.1 0` | stay home | "A tiny change flips the answer. Trees have sharp edges." |

5. **Let someone from the audience choose a day.**
6. **Finish with one line:** "It is a flowchart that the computer draws for itself."

**Extra experiment:** in Step 3, change `max_depth=3` to `max_depth=1` and run it again. Now it can ask only one question, so it cannot learn both the rain rule and the heat rule. Accuracy drops to 0.8, and `40 0` wrongly gives "play". A tree that is too simple to capture the pattern is **underfitting**.

---

## 8. Strengths, weaknesses and common mistakes

**Strengths**

- You can see and explain every decision.
- There is no need to scale the features. Unlike KNN, it does not matter if one feature has bigger numbers.
- It can learn rules that combine features, such as "dry **and** cool".

**Weaknesses**

- It overfits easily if you let it grow without a limit.
- It can be unstable. A few changed examples may produce a quite different tree.
- Its answers jump suddenly at the boundaries, as you saw with 34 and 34.1.

**Common mistakes**

- **No depth limit.** Training accuracy looks perfect, but new data goes badly.
- **Testing on the training data.** The score looks better than it really is.
- **Forgetting to turn words into numbers.** In scikit-learn, features such as "sunny" must be converted to numbers first. The labels in `y` can stay as words.
- **Treating the rules as proof of cause.** The tree finds patterns, not reasons.

---

## 9. Questions people may ask you

**What is a Random Forest?**
It is many slightly different trees that vote together. One tree can be wrong in its own way, but a crowd of trees is usually more reliable.

**Can a tree predict a number instead of a category?**
Yes. In scikit-learn this is `DecisionTreeRegressor`. Each leaf then gives an average value.

**Can it handle more than two answers?**
Yes. You could have play, stay home and go shopping. No change to the method is needed.

**How do I choose max_depth?**
Try several values, such as 2, 3, 4 and 5, and keep the one that does best on data the tree has not seen.

### Remember it in one sentence

> A Decision Tree asks a series of simple questions, each chosen to separate the answers as cleanly as possible.
