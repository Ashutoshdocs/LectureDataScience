# Logistic Regression for Complete Beginners

You need no maths or machine learning background to read this. By the end you will know what Logistic Regression is, understand every line of a working program, and be able to demo it to someone else.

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

A teacher has watched many students over the years. If you say "I studied 9 hours", she says "you will almost certainly pass". If you say "2 hours", she says "probably not". If you say "5 hours", she says "could go either way".

She is doing two things:

1. She works out a **chance** (a number from 0% to 100%).
2. She turns that chance into a **yes or no** answer.

Logistic Regression does exactly this. It looks at past examples, learns how the chance changes, and then answers yes/no questions about new cases.

**Everyday uses:** Is this email spam? Will this customer cancel? Will this loan be repaid?

> **The confusing name:** "Regression" normally means predicting a number, such as a house price. Logistic Regression is used for picking a category, such as pass or fail. It has "regression" in its name because it predicts a number first (the chance) and then turns it into a category.

---

## 2. Words you need to know

| Word | Plain meaning | In our example |
|---|---|---|
| **Machine learning** | The computer finds the rule from examples instead of you writing the rule | Learning from 20 past students |
| **Feature** | A piece of information you give the computer | Hours studied |
| **Label** | The answer you want | 1 = passed, 0 = failed |
| **Model** | The rule the computer has learned | The S-shaped curve you will see below |
| **Training** | Showing the computer examples with their answers | Showing it 15 students |
| **Testing** | Checking it on examples it has not seen | Asking it about the other 5 students |
| **Classification** | Choosing a category | Pass or fail |
| **Probability** | A chance, written from 0 to 1 | 0.70 means 70% |

---

## 3. How it works, step by step

### Step A: Calculate a score

The computer multiplies the hours by one number and adds another number:

```text
score = (weight x hours) + bias
```

- **Weight** says how strongly studying matters. A bigger weight means each extra hour helps more.
- **Bias** is the starting point. It is the score of someone who studied 0 hours.

The computer finds both numbers by itself. In our program it finds weight = 0.88 and bias = -4.42.

### Step B: Turn the score into a chance

A score can be any number, such as -4 or 12. A chance must be between 0 and 1. So we pass the score through a formula called the **sigmoid**, which squeezes any number into that range:

```text
chance = 1 / (1 + e^(-score))        (e is a fixed number, about 2.718)
```

Drawn as a picture, it makes a stretched letter S:

```text
chance
 100% |                      __________
      |                  ___/
  50% |- - - - - - - - -/- - - - - - - -
      |            ____/
   0% |___________/
      +----------------------------------
        few hours               many hours
```

You do not need to memorise the formula. Remember only this:

- A very negative score gives a chance near 0%.
- A score of zero gives exactly 50%.
- A very positive score gives a chance near 100%.

### Step C: Turn the chance into an answer

If the chance is 50% or more, say **pass**. Otherwise, say **fail**. This cut-off is called the **threshold**, and you can change it.

### Let's do one by hand

A student studies 6 hours:

```text
score  = (0.88 x 6) + (-4.42) = 5.28 - 4.42 = 0.86
chance = 1 / (1 + e^(-0.86)) = about 0.70
```

The chance is 70%, which is above 50%, so the answer is **pass**.

### How does it find the weight and bias?

Think of tuning an old radio. You turn the knob, listen, and turn again until the sound is clear.

1. The computer starts with some values.
2. It predicts, and measures how wrong it is. This wrongness is called the **loss**. Being confident and wrong is punished the most.
3. It nudges the weight and bias to reduce the loss.
4. It repeats until nudging no longer helps.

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

The complete program is `logistic_demo.py`. If you do not have that file, create one with that name and paste the Python blocks below into it, in order. Together they make the whole program.

### Bring in the tools

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
```

- `import` means "fetch this toolbox so I can use it".
- `as np` gives the toolbox a short nickname, so we type less.
- `LogisticRegression` is the model itself. Someone has already written the hard maths for us.
- `train_test_split` divides the data into a learning part and an exam part.
- `accuracy_score` and `confusion_matrix` mark the exam.

### Step 1: The data

```python
# STEP 1: The data (20 students)
hours = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0,
                  5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0])
passed = np.array([0, 0, 0, 0, 0, 0, 0, 1, 0, 0,
                   1, 0, 1, 1, 1, 1, 1, 1, 1, 1])
```

- `hours` is how long each student studied. `passed` is what happened to them.
- The two lists match by position. The first student studied 0.5 hours and got 0, which means failed.
- The data is made up, and it is messy on purpose. One student passed with 4 hours and another failed with 6. Real life is like that.
- A line starting with `#` is a comment. It is a note for humans and the computer ignores it.

### Step 2: Put the data into table shape

```python
# STEP 2: Put the hours into table shape
X = hours.reshape(-1, 1)
y = passed
```

- scikit-learn wants the features as a table, with one row per student and one column per feature.
- `reshape(-1, 1)` turns the flat list into a table with one column. The `-1` means "work out the number of rows yourself".
- By tradition, `X` holds the information and `y` holds the answers.

### Step 3: Keep some students aside

```python
# STEP 3: Keep some students aside for the exam
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

- If a teacher gives you the exact exam questions beforehand, a full score proves nothing. So we hide some students from the computer and use them as the exam.
- `test_size=0.25` keeps 25% for the exam. That is 5 students, leaving 15 to learn from.
- `random_state=42` makes the shuffle the same every time, so you get the same results as this guide. The number 42 has no special meaning.
- `stratify=y` keeps a similar mix of passes and fails in both parts.

### Step 4: Learn

```python
# STEP 4: Create the model and let it learn
model = LogisticRegression()
model.fit(X_train, y_train)
```

- The first line creates an empty brain that knows nothing.
- `fit` means "learn from these examples". This is where the computer finds the best weight and bias.

### Step 5: Take the exam

```python
# STEP 5: Test it on students it has never seen
predictions = model.predict(X_test)
print("Hours studied :", X_test.ravel())
print("Real answers  :", y_test)
print("Model guesses :", predictions)
print("Accuracy      :", accuracy_score(y_test, predictions))
print("Confusion matrix:")
print(confusion_matrix(y_test, predictions))
```

- `predict` asks the model for its yes/no answers. We give it the hours but not the real results.
- `ravel()` flattens the table back into a simple list so it prints neatly.
- **Accuracy** is the share of correct answers. 1.0 means 100%.
- The **confusion matrix** is a small table that shows which kinds of mistakes were made. Section 6 shows how to read it.

### Step 6: Look inside

```python
# STEP 6: Look at what it learned
w = model.coef_[0][0]
b = model.intercept_[0]
print(f"Weight = {w:.2f}, Bias = {b:.2f}")
print(f"50-50 point = {-b / w:.2f} hours")
```

- `coef_` holds the weight and `intercept_` holds the bias.
- `[0][0]` pulls the single number out of its table.
- `:.2f` means "show two digits after the decimal point".
- The 50-50 point is where the score is zero. Below it the model says fail, and above it the model says pass. Its proper name is the **decision boundary**.

### Step 7: Draw the curve

```python
# STEP 7: Draw the S-curve
line = np.linspace(0, 11, 200).reshape(-1, 1)
plt.scatter(hours, passed, label="Students")
plt.plot(line, model.predict_proba(line)[:, 1], color="red", label="Chance of passing")
plt.axhline(0.5, color="gray", linestyle="--", label="50% line")
plt.xlabel("Hours studied")
plt.ylabel("Chance of passing")
plt.legend()
plt.savefig("logistic_curve.png")
print("Picture saved as logistic_curve.png")
```

- `linspace(0, 11, 200)` makes 200 evenly spaced hours from 0 to 11, so the curve looks smooth.
- `scatter` draws one dot per student.
- `predict_proba` gives chances instead of yes/no. It returns two columns: the chance of failing and the chance of passing. `[:, 1]` takes the second one, because Python counts from 0.
- `axhline` draws the dashed line at 50%.
- `savefig` saves the picture in the folder you are working in.

### Step 8: Live demo

```python
# STEP 8: Live demo
while True:
    text = input("\nHours studied (or q to quit): ")
    if text.strip().lower() == "q":
        break
    try:
        value = float(text)
    except ValueError:
        print("Please type a number, like 5 or 6.5")
        continue
    chance = model.predict_proba([[value]])[0][1]
    result = "PASS" if chance >= 0.5 else "FAIL"
    print(f"Chance of passing: {chance:.0%} -> {result}")
```

- `while True` repeats forever, so the audience can keep trying numbers.
- `input` waits for someone to type. Typing `q` runs `break`, which leaves the loop.
- `float(text)` turns typed text into a number. If someone types "abc", `try` and `except` catch the problem and show a polite message instead of crashing.
- `[[value]]` has double brackets because the model expects a table, even for one student.
- The last two lines turn the chance into PASS or FAIL and show it as a percentage. The `0.5` here is the threshold.

---

## 6. What you will see

Run the program from the folder that contains it:

```bash
python logistic_demo.py
```

(On Mac or Linux, use `python3`.)

```text
Hours studied : [2.5 4.5 9.  7.5 2. ]
Real answers  : [0 0 1 1 0]
Model guesses : [0 0 1 1 0]
Accuracy      : 1.0
Confusion matrix:
[[3 0]
 [0 2]]
Weight = 0.88, Bias = -4.42
50-50 point = 5.04 hours
Picture saved as logistic_curve.png
```

**In plain words:** the model got all 5 hidden students right. It believes about 5 hours of study is the tipping point between failing and passing.

**Reading the confusion matrix:**

| | Model said fail | Model said pass |
|---|---|---|
| **Really failed** | 3 (correct) | 0 (mistake) |
| **Really passed** | 0 (mistake) | 2 (correct) |

> **Be honest about the 100%.** Five students is a tiny exam. The model would still get the unusual students wrong, such as the one who passed with 4 hours. On real data, 100% is rare and often means something has gone wrong.

---

## 7. How to demo it

This takes about 5 minutes.

**Before you start:** run the program once, open `logistic_curve.png`, and keep the program waiting at the "Hours studied" question.

1. **Ask the audience.** "If someone studies 2 hours, will they pass? What about 9? What about 5?" Point out that they are sure about 2 and 9 but unsure about 5.
2. **Show the picture.** "Each dot is a student. Dots at the bottom failed and dots at the top passed. The red curve is what the computer learned."
3. **Type these numbers live:**

| Type this | The program says | What to say |
|---|---|---|
| `2` | 7% -> FAIL | "Little study, little chance." |
| `9` | 97% -> PASS | "Very sure, but never 100%." |
| `5` | 49% -> FAIL | "It is almost a coin toss. The model knows it is unsure." |
| `6` | 70% -> PASS | "One extra hour in the middle makes a big difference." |

4. **Let someone from the audience choose a number.**
5. **Finish with one line:** "It turns information into a chance, and the chance into a yes or no."

**Extra experiment:** in Step 8, change `0.5` to `0.8` and run it again. Now 6 hours gives FAIL, because the model must be 80% sure before it says pass. This shows that people choose the threshold.

---

## 8. Strengths, weaknesses and common mistakes

**Strengths**

- It is fast and simple.
- It gives a chance, not just an answer.
- You can explain it, because the weight shows what matters and in which direction.

**Weaknesses**

- It assumes a steady pattern, such as "more hours is always better". If studying 20 hours made people tired and fail, this basic version would miss it.
- It divides groups with a straight boundary, so it struggles with twisted patterns.

**Common mistakes**

- **Using it to predict amounts.** For a price or a temperature, use Linear Regression.
- **Testing on the training data.** The score looks better than it really is.
- **Trusting accuracy alone.** If 99 of 100 emails are normal, a model that always says "normal" is 99% accurate and completely useless. Check the confusion matrix.
- **Assuming cause.** The model finds patterns. It does not prove that one thing causes another.

---

## 9. Questions people may ask you

**Can it use more than one feature?**
Yes. You could add sleep and attendance. Each feature gets its own weight, and they are all added into one score.

**Can it handle more than two answers?**
Yes. scikit-learn's version also works with three or more categories, such as low, medium and high.

**What if I type 100 hours?**
It will say close to 100%, but the model never saw anyone study more than 10 hours. Do not trust answers far outside the data it learned from.

**How is it different from Linear Regression?**
Linear Regression draws a straight line and predicts an amount. Logistic Regression bends the line into an S and predicts a chance.

### Remember it in one sentence

> Logistic Regression adds up the evidence, turns it into a chance between 0 and 100%, and answers yes or no.
