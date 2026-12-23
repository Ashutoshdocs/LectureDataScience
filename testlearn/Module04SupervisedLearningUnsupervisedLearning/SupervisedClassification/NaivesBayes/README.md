# Naive Bayes: 3 Simple Practicals

A beginner-friendly guide to **Naive Bayes** with three small, hands-on programs, one for each common type.

| Practical | Type | Example | Data type |
|---|---|---|---|
| 1 | **Gaussian** Naive Bayes | Student Pass / Fail | Numbers (study hours) |
| 2 | **Multinomial** Naive Bayes | Email Spam / Not Spam | Word **counts** |
| 3 | **Bernoulli** Naive Bayes | Review Positive / Negative | Word **present or not** (0/1) |

---

## 1. The Idea in One Line

> Naive Bayes calculates the probability of each class using the evidence, then predicts the class with the **highest probability**.

### Bayes' Theorem

```
P(Class | Evidence) = P(Evidence | Class) × P(Class) / P(Evidence)
```

| Term | Meaning | Student example |
|---|---|---|
| **Prior** `P(Class)` | Probability before seeing any evidence | 5 of 10 students passed → P(Pass) = 0.5 |
| **Likelihood** `P(Evidence \| Class)` | How common the evidence is in that class | 4 of 5 Pass students did assignments → 0.8 |
| **Posterior** `P(Class \| Evidence)` | Updated probability after the evidence | What we want to know |

### Why "Naive"?

It assumes every feature is **independent** once the class is known. For example, it treats "studied a lot" and "did assignments" as separate clues. That isn't fully true in real life, but it works surprisingly well and keeps the maths simple.

---

## 2. Setup

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

pip install pandas scikit-learn
```

Project files:

```
naive-bayes-practicals/
├── README.md
├── practical1_gaussian.py
├── practical2_multinomial.py
└── practical3_bernoulli.py
```

---

## 3. Quick Hand Calculation (Before Coding)

**Dataset**

| Student | Study hours | Assignments | Result |
|---|---|---|---|
| S1 | 1 | No | Fail |
| S2 | 2 | No | Fail |
| S3 | 3 | Yes | Fail |
| S4 | 4 | No | Fail |
| S5 | 5 | Yes | Pass |
| S6 | 6 | Yes | Pass |
| S7 | 7 | No | Pass |
| S8 | 8 | Yes | Pass |
| S9 | 5 | No | Fail |
| S10 | 9 | Yes | Pass |

**New student:** 5 study hours (call it "Low", meaning ≤ 5), assignments = Yes

| Step | Pass | Fail |
|---|---|---|
| Prior | 5/10 = 0.5 | 5/10 = 0.5 |
| P(Low hours \| class) | 1/5 = 0.2 | 5/5 = 1.0 |
| P(Assignments = Yes \| class) | 4/5 = 0.8 | 1/5 = 0.2 |
| **Score** (multiply all) | 0.5 × 0.2 × 0.8 = **0.08** | 0.5 × 1.0 × 0.2 = **0.10** |
| **Probability** (score ÷ total 0.18) | 44.4% | **55.6%** |

**Hand prediction: FAIL.**

> This simple version turns study hours into "Low/High" groups. Practical 1 uses **Gaussian** Naive Bayes, which works with the actual numbers instead, so its answer differs. See the note after Practical 1.

---

## 4. Practical 1: Gaussian Naive Bayes (Numbers)

**Use when:** features are numbers such as marks, age, temperature or study hours.
**How it works:** for each class it learns the **average** and **spread** of each feature (a bell curve), then checks how well the new value fits each curve.

### `practical1_gaussian.py`

```python
import pandas as pd
from sklearn.naive_bayes import GaussianNB

# Student data: numbers (study hours) + 0/1 (assignments)
data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 5, 9],
    "assignments": [0, 0, 1, 0, 1, 1, 0, 1, 0, 1],   # 0 = No, 1 = Yes
    "result": ["Fail", "Fail", "Fail", "Fail", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Pass"],
}
df = pd.DataFrame(data)

X = df[["study_hours", "assignments"]]
y = df["result"]

model = GaussianNB()
model.fit(X, y)

new_student = pd.DataFrame({"study_hours": [5], "assignments": [1]})

print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(new_student)[0].round(3))
print("Prediction    :", model.predict(new_student)[0])
```

### Run

```bash
python practical1_gaussian.py
```

### Output

```text
Classes       : ['Fail' 'Pass']
Probabilities : [0.133 0.867]
Prediction    : Pass
```

### Why Pass here but Fail by hand?

| Method | How it sees "5 hours" | Result |
|---|---|---|
| Hand calculation | Just "Low", the same as 1 hour | Fail (55.6%) |
| GaussianNB | Fail students average 3 hours; Pass students average 7. **5 is in between**, and assignments = Yes tips it to Pass | Pass (86.7%) |

Both are "correct" for their own method. Grouping numbers into categories throws away detail, which is why real projects use GaussianNB for numeric data.

---

## 5. Practical 2: Multinomial Naive Bayes (Word Counts)

**Use when:** features are **counts**, such as how many times each word appears in a document.
**Example:** spam detection.

### `practical2_multinomial.py`

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Small set of emails with labels
emails = [
    "win free money now",
    "free prize win win",
    "claim your free gift",
    "meeting at 10 tomorrow",
    "project report attached",
    "lunch with the team tomorrow",
]
labels = ["Spam", "Spam", "Spam", "Not Spam", "Not Spam", "Not Spam"]

# Turn text into WORD COUNTS
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

new_email = ["free money for the team"]
X_new = vectorizer.transform(new_email)

print("Words learned :", list(vectorizer.get_feature_names_out()))
print("New email     :", new_email[0])
print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(X_new)[0].round(3))
print("Prediction    :", model.predict(X_new)[0])
```

### Run

```bash
python practical2_multinomial.py
```

### Output

```text
Words learned : ['10', 'at', 'attached', 'claim', 'free', 'gift', 'lunch', 'meeting', 'money', 'now', 'prize', 'project', 'report', 'team', 'the', 'tomorrow', 'win', 'with', 'your']
New email     : free money for the team
Classes       : ['Not Spam' 'Spam']
Probabilities : [0.333 0.667]
Prediction    : Spam
```

### What happened

| Word in new email | Seen mostly in |
|---|---|
| free | Spam |
| money | Spam |
| team | Not Spam |
| the | Not Spam |
| for | *Not in the vocabulary, so ignored* |

Two "spammy" words against two "normal" words. "free" appears in **every** spam email, so Spam wins with 66.7%.

**`CountVectorizer`** turns each email into a row of word counts, for example:

```
"free prize win win"  →  free=1, prize=1, win=2, all other words=0
```

---

## 6. Practical 3: Bernoulli Naive Bayes (Yes/No Features)

**Use when:** features are **binary**: a word is present (1) or absent (0). How many times it appears doesn't matter.
**Example:** sentiment analysis of reviews.

### `practical3_bernoulli.py`

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import BernoulliNB

# Product reviews with labels
reviews = [
    "good product loved it",
    "very good quality",
    "loved the fast delivery",
    "bad product broke fast",
    "very bad quality",
    "waste of money",
]
labels = ["Positive", "Positive", "Positive", "Negative", "Negative", "Negative"]

# binary=True -> 1 if the word APPEARS, 0 if not (counts are ignored)
vectorizer = CountVectorizer(binary=True)
X = vectorizer.fit_transform(reviews)

model = BernoulliNB()
model.fit(X, labels)

new_review = ["good quality loved it"]
X_new = vectorizer.transform(new_review)

print("New review    :", new_review[0])
print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(X_new)[0].round(3))
print("Prediction    :", model.predict(X_new)[0])
```

### Run

```bash
python practical3_bernoulli.py
```

### Output

```text
New review    : good quality loved it
Classes       : ['Negative' 'Positive']
Probabilities : [0.015 0.985]
Prediction    : Positive
```

### What happened

"good", "loved" and "it" appear only in positive reviews; "quality" appears in both. So the model is **98.5% sure** the review is Positive.

**Bernoulli vs Multinomial:** Bernoulli also counts **missing** words as evidence. For example, the absence of "bad" makes Positive more likely. Multinomial only looks at the words that are present.

---

## 7. Which Type Should I Use?

| Your features look like… | Use | scikit-learn |
|---|---|---|
| Numbers (marks, age, hours) | Gaussian | `GaussianNB()` |
| Counts (word counts, clicks) | Multinomial | `MultinomialNB()` |
| Yes/No, 0/1 (word present, has feature) | Bernoulli | `BernoulliNB()` |

---

## 8. Naive Bayes vs What You've Already Learned

| Algorithm | How it predicts |
|---|---|
| KNN | Looks at the nearest neighbours and takes a vote |
| Logistic Regression | Learned equation → sigmoid → probability |
| Decision Tree | Asks questions and follows branches to a leaf |
| **Naive Bayes** | **Prior × likelihoods → the class with the highest probability** |

---

## 9. Pros and Cons

| Pros | Cons |
|---|---|
| Very fast to train and predict | Assumes features are independent (rarely fully true) |
| Works well with small data | Its probabilities can be over-confident |
| Excellent for text (spam, news, sentiment) | Gaussian version assumes bell-curve shaped data |
| Simple to understand | A word never seen in training is ignored |

---

## 10. Common Errors

| Error | Fix |
|---|---|
| `ModuleNotFoundError: sklearn` | `pip install scikit-learn` (with the venv active) |
| `could not convert string to float` | Encode text as numbers (e.g. No = 0, Yes = 1), or use `CountVectorizer` for sentences |
| `Negative values in data passed to MultinomialNB` | Multinomial needs counts (0 or more). Use GaussianNB for data with negative numbers |
| Using `fit_transform` on new text | For new text use **`vectorizer.transform()`**, not `fit_transform()` |

---

## 11. Quick Interview Questions

**Q1. What is Naive Bayes?**
A classification algorithm that uses Bayes' Theorem to calculate the probability of each class and picks the highest.

**Q2. Why is it called "naive"?**
It assumes features are independent of each other once the class is known.

**Q3. What are the prior, likelihood and posterior?**
Prior = class probability before the evidence; likelihood = how common the evidence is in a class; posterior = the updated probability after the evidence.

**Q4. Name the three main types.**
Gaussian (numbers), Multinomial (counts) and Bernoulli (binary 0/1).

**Q5. Where is Naive Bayes used?**
Spam detection, news classification and sentiment analysis.

---

## Summary

```
Prior  ×  Likelihoods  →  Score per class  →  Normalise  →  Highest probability wins
```

| Practical | Model | Input | Prediction |
|---|---|---|---|
| 1 | GaussianNB | 5 hours, assignments = Yes | **Pass** (86.7%) |
| 2 | MultinomialNB | "free money for the team" | **Spam** (66.7%) |
| 3 | BernoulliNB | "good quality loved it" | **Positive** (98.5%) |
