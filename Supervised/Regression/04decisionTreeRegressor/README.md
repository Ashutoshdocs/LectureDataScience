# 🏠 Decision Tree Regressor: How Training Works

**Imagine you are teaching a child to guess house prices by asking YES / NO questions about distance.** The child does not learn a formula. The child learns a list of good questions.

**What is in this folder?**

| File | What it does |
|---|---|
| `house_data.csv` | 200 example houses (made up for learning) |
| `train.py` | Teaches the computer. **This page explains it.** |
| `predict.py` | Asks you a distance, guesses the price and draws 2 graphs |
| `CODE_GUIDE.md` | Explains every line of code, how to install Python, and how to fix errors |

**To run it,** open a terminal in this folder and type these one at a time:

```
python -m pip install pandas scikit-learn joblib matplotlib
python train.py
python predict.py
```

New to all this? `CODE_GUIDE.md` shows each step slowly.

---

## 1. First, what data are we giving to the model?

Your CSV has 200 houses. We give the model only **ONE clue**:

```
distance_km      (how far the house is from the city centre)
```

And we ask it to predict:

```
price_lakhs      (1 lakh = 100,000 rupees)
```

These are the first houses in your CSV:

| Distance from city | House price |
|---|---|
| 12.9 km | 69.29 lakhs |
| 27.8 km | 59.87 lakhs |
| 8.6 km | 117.39 lakhs |
| 2.3 km | 175.64 lakhs |
| 9.7 km | 116.53 lakhs |
| 21.7 km | 70.64 lakhs |
| 23.5 km | 76.95 lakhs |
| 16.4 km | 141.64 lakhs |

Look closely. The house at 16.4 km costs **more** than the house at 8.6 km! So "far = cheap" is not always true here.

The model must discover:

- Are houses near the city expensive?
- Where does the price suddenly change?
- Is there a far place that is expensive again?

**We do not give these rules to the model. It must find them in the CSV.**

### Study houses and exam houses

Before training, `train.py` splits the houses:

| Group | Houses | Used for |
|---|---|---|
| `X_train`, `y_train` | 160 | Studying |
| `X_test`, `y_test` | 40 | A surprise exam |

`X` is the clue (distance). `y` is the answer (price). The model never sees the exam houses while it studies.

---

## 2. How does the Decision Tree learn?

Imagine you are a house seller. Someone asks: *"How much will this house cost?"* You start asking questions:

**Question 1: Is the house within 18.9 km of the city centre?**

- YES → Ask another question.
- NO → It is in the villages. Probably about 50 to 72 lakhs.

**Question 2: Is it within 3.95 km?**

- YES → It is in the city centre! About 178 lakhs.
- NO → Ask another question.

That is a Decision Tree. And here is the clever part: **nobody told the computer to use 18.9 or 3.95.** It found those numbers by itself.

---

## 3. How does training actually happen?

```python
tree = DecisionTreeRegressor(max_leaf_nodes=6, random_state=42)
tree.fit(X_train, y_train)
```

### A. `DecisionTreeRegressor(...)`: a blank notebook 📓

This makes an **empty** tree. It knows nothing yet, like a student with a blank notebook.

- `max_leaf_nodes=6` means: make at most **six** final groups.
- `random_state=42` means: give the same result every time we run it.

### B. `tree.fit(...)`: the learning 🧠

This is where the real learning happens. The computer looks at the 160 study houses and tries many questions:

- Is the distance 5 km or less?
- Is it 10 km or less?
- Is it 15 km or less?
- ...and so on, between all the houses.

For each question it checks: **"Do the houses in each group now have similar prices?"** It keeps the best question.

---

## 4. How does it decide which question is best?

**This is the most important idea.** Let's use six pretend houses:

| Distance | Price |
|---|---|
| 2 km | 120 |
| 3 km | 110 |
| 4 km | 100 |
| 15 km | 45 |
| 18 km | 35 |
| 20 km | 30 |

### Option A: Is the distance less than 10 km?

| Group | Prices | Average |
|---|---|---|
| YES | 120, 110, 100 | 110 |
| NO | 45, 35, 30 | 36.67 |

**Good!** Inside each group, the prices are close together.

### Option B: Is the distance less than 3 km?

| Group | Prices | Average |
|---|---|---|
| YES | 120 | 120 |
| NO | 110, 100, 45, 35, 30 | 64 |

**Bad!** The NO group is a mess. It has 110 and 30 together. If we guess 64 for all of them, we are wrong for every house.

### How does it measure "a mess"?

It uses the **Mean Squared Error (MSE)**. A long name, but only three small steps:

1. For each house, find how far its price is from its group's average.
2. Multiply that number by itself, so big mistakes count much more.
3. Take the average of all of them.

For Option A, the YES group has an average of 110:

| Price | Away from 110 | Times itself |
|---|---|---|
| 120 | 10 | 100 |
| 110 | 0 | 0 |
| 100 | −10 | 100 |

(100 + 0 + 100) ÷ 3 = **66.67**. The NO group gives **38.89**. Both groups have 3 houses, so together: **52.78**.

| | Mess left (MSE) |
|---|---|
| Before any question | 1397.22 |
| **Option A: less than 10 km** | **52.78** 😀 |
| Option B: less than 3 km | 961.67 😟 |

Smaller is better, so **Option A wins**.

### Now with your real houses

The same contest with your 160 study houses. The mess before any question is **1665.1**.

| Question | Mess left |
|---|---|
| 5 km or less? | 901.2 |
| 10 km or less? | 843.0 |
| 14.9 km or less? | 1244.9 |
| **18.9 km or less?** | **758.6** 🏆 |
| 25 km or less? | 1194.6 |

That is why the first question in your tree is **18.9 km**.

---

## 5. What happens after the first question?

The tree does not stop. It looks at its groups and asks: *"Which split will clean up the most mess now?"* Then it does it again, and again.

This is how **your** tree really grew:

| Leaves | New question it added | Mess left | Exam score |
|---|---|---|---|
| 2 | 18.90 km | 758.6 | 0.368 |
| 3 | 3.95 km | 361.9 | 0.754 |
| 4 | 14.90 km | 303.8 | 0.784 |
| 5 | 9.95 km | 152.3 | 0.880 |
| 6 | 28.45 km | 124.7 | 0.885 |

Each question makes the groups cleaner. The last one helps only a little.

### What is inside each leaf? 🍃

A **leaf** is a final group. Its prediction is the **average price** of the study houses in it:

| Leaf | Study houses inside | Prediction | What is it? |
|---|---|---|---|
| 3.95 km or less | 21 | **178.30 lakhs** | City centre 🏙️ |
| 3.95 to 9.95 km | 27 | **126.52 lakhs** | Near the city |
| 9.95 to 14.90 km | 19 | **79.90 lakhs** | Old factory area 🏭 |
| 14.90 to 18.90 km | 30 | **129.89 lakhs** | New IT park 💻 |
| 18.90 to 28.45 km | 52 | **71.87 lakhs** | Villages 🌾 |
| More than 28.45 km | 11 | **49.81 lakhs** | Far villages |

The tree found the IT park by itself! It does not know the words "IT park". It only saw that the prices there are high.

---

## 6. What exactly does `max_leaf_nodes=6` do?

Imagine 100 students. You tell the teacher: *"Put them into groups by their marks, but make at most **six** groups."* The teacher cannot make seven.

Your tree has the same rule: at most six leaves.

```
                          18.90 km or less?
                      YES /              \ NO
             3.95 km or less?          28.45 km or less?
            YES /       \ NO          YES /       \ NO
           178.30   14.90 km or less?   71.87      49.81
                    YES /       \ NO
             9.95 km or less?   129.89
             YES /      \ NO
            126.52     79.90
```

Count the numbers at the ends: six leaves. ✅

### Why limit the leaves?

Because a tree with no limit starts to **memorise**:

| Limit | Study score | Exam score |
|---|---|---|
| 2 leaves | 0.544 | 0.368 |
| **6 leaves** | 0.925 | **0.885** 🏆 |
| 100 leaves | 0.977 | 0.837 |

- **2 leaves:** too simple. It has not learned enough. This is **underfitting**.
- **100 leaves:** great at homework, weaker in the exam. It memorised. This is **overfitting**.

---

## 7. How do we know the tree learned properly?

```python
for name, model in [("Straight line", line), ("Decision tree", tree)]:
    guesses = model.predict(X_test)
    print(name)
    print(f"  Study score     : {model.score(X_train, y_train):.3f}")
    print(f"  Exam score      : {model.score(X_test, y_test):.3f}   (1.0 is perfect)")
    print(f"  Average mistake : {mean_absolute_error(y_test, guesses):.2f} lakhs")
```

You are comparing two students. Both get the same study material and the same exam.

| Word | Meaning |
|---|---|
| **Study score** | How well it does on houses it studied |
| **Exam score** | How well it does on houses it has never seen. **This one matters most.** |
| **Average mistake** | How many lakhs the guesses are wrong by, on average |

**Your real results:**

| Student | Study score | Exam score | Average mistake |
|---|---|---|---|
| Straight line | 0.680 | 0.535 | 21.04 lakhs |
| **Decision tree** | 0.925 | **0.885** | **10.35 lakhs** |

**The decision tree wins.** Its average mistake is about half as big.

Why does the straight line lose? The price goes down, then **up** at the IT park, then down again. A straight line can only go one way.

![Two graphs. The straight line misses the jumps. The decision tree follows them like stairs.](example_graph.png)

The grey sticks are the mistakes. They are long on the left and short on the right. The tree looks like **stairs** because every house in a leaf gets the same price.

> **What is this score?** Its name is **R²**. 1.0 is perfect. 0 is about as good as always saying the average price. Below 0 is even worse than that!

---

## 8. What does `export_text()` do?

```python
print(export_text(tree, feature_names=["distance_km"]))
```

It prints the questions the tree learned. This is **your real tree**:

```
|--- distance_km <= 18.90
|   |--- distance_km <= 3.95
|   |   |--- value: [178.30]
|   |--- distance_km >  3.95
|   |   |--- distance_km <= 14.90
|   |   |   |--- distance_km <= 9.95
|   |   |   |   |--- value: [126.52]
|   |   |   |--- distance_km >  9.95
|   |   |   |   |--- value: [79.90]
|   |   |--- distance_km >  14.90
|   |   |   |--- value: [129.89]
|--- distance_km >  18.90
|   |--- distance_km <= 28.45
|   |   |--- value: [71.87]
|   |--- distance_km >  28.45
|   |   |--- value: [49.81]
```

`<=` means "less than or equal to". `>` means "more than". `value` is the price in that leaf.

### Let's walk through it: a house at 12 km

1. Is 12 ≤ 18.90? **Yes.**
2. Is 12 ≤ 3.95? **No.**
3. Is 12 ≤ 14.90? **Yes.**
4. Is 12 ≤ 9.95? **No.** We reached a leaf!

**Prediction: 79.90 lakhs.** Type `12` in `predict.py` and you get the same answer. ✅

---

## 9. What happens when we save the model?

```python
joblib.dump({"line": line, "tree": tree}, FOLDER / "house_model.pkl")
```

You are saving two trained brains in one file:

1. **The straight line brain**, in the drawer called `"line"`.
2. **The decision tree brain**, in the drawer called `"tree"`.

Later, `predict.py` opens the file and uses both brains **without training them again**. It gives them a new distance and asks for a price.

```
house_data.csv  -->  train.py  -->  house_model.pkl  -->  predict.py  -->  price + 2 graphs
```

---

## 10. Remember this

1. A decision tree learns **questions**, not a formula.
2. The best question makes each group's prices **as similar as possible**.
3. Each leaf predicts the **average** of its houses.
4. Too few leaves: not enough learning. Too many leaves: memorising.
5. Always trust the **exam score**, not the study score.

**Next:** project 05, Random Forest. What if we ask 100 trees instead of one? 🌳🌳🌳
