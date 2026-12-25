# 🏠 Gradient Boosting Regressor: How Training Works

**Imagine an artist drawing a face. The first drawing is bad. The artist looks at the mistakes, fixes a little, looks again, and fixes a little more.** After 100 small fixes, it is a good drawing.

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

## 2. How does Gradient Boosting learn?

### A quick reminder: one tree

A **decision tree** asks YES / NO questions like "Is it within 4 km?" until it reaches a **leaf** 🍃 with a number in it. (Project 04 explains this slowly.)

### The new idea: learn from mistakes

1. Start with a very simple guess: the **average price** for every house.
2. Look at the **mistakes**.
3. Grow a **tiny tree** that predicts the mistakes.
4. Fix the guesses **a little bit**.
5. Go back to step 2. Repeat 100 times.

**Surprise:** the tiny trees do not learn *prices*. They learn **mistakes**!

### Forest or boosting?

| | Random forest (project 05) | Gradient boosting |
|---|---|---|
| Trees learn | The price | The **mistakes** left so far |
| Trees work | Alone | **One after another** |
| Each tree is | Big | Tiny |
| Final answer | The average | Start + all the small fixes |
| Like | 100 friends voting | One artist fixing a drawing 100 times |

---

## 3. How does training actually happen?

```python
expert = GradientBoostingRegressor(
    n_estimators=100, learning_rate=0.1, max_depth=2, random_state=42
)
expert.fit(X_train, y_train)
```

### A. `GradientBoostingRegressor(...)`: the rules for the team 📋

| Rule | Meaning |
|---|---|
| `n_estimators=100` | Use 100 small trees |
| `learning_rate=0.1` | Each tree fixes only **10%** of the mistake |
| `max_depth=2` | Each tree is tiny: at most 2 questions in a row, so at most 4 leaves |
| `random_state=42` | Same result every time |

### B. `expert.fit(...)`: fix, look, fix again 🧠

This is where the 100 rounds happen.

`train.py` also trains a `beginner` with the same rules but only **5** trees. Then we can see what happens if we stop too early.

---

## 4. Let's do the fixing by hand

**This is the most important idea.** We use six pretend houses:

| Distance | Real price |
|---|---|
| 2 km | 120 |
| 3 km | 110 |
| 4 km | 100 |
| 15 km | 45 |
| 18 km | 35 |
| 20 km | 30 |

To keep it short, we fix **half** (50%) of the mistake each time, and each tree asks only one question: *"Less than 10 km?"*

### Start: guess the average for everyone

The average is **73.33**. Now find the mistakes (real price − guess):

| Distance | Real | Guess | Mistake |
|---|---|---|---|
| 2 km | 120 | 73.33 | **+46.67** |
| 3 km | 110 | 73.33 | **+36.67** |
| 4 km | 100 | 73.33 | **+26.67** |
| 15 km | 45 | 73.33 | **−28.33** |
| 18 km | 35 | 73.33 | **−38.33** |
| 20 km | 30 | 73.33 | **−43.33** |

**Plus** means "my guess is too low". **Minus** means "my guess is too high".

### Tree 1: learn the mistakes

| Question: less than 10 km? | Average mistake in the group |
|---|---|
| YES | **+36.67** |
| NO | **−36.67** |

Fix half of it:

```
Near houses:  73.33 + 0.5 × 36.67  =  91.67
Far houses:   73.33 − 0.5 × 36.67  =  55.00
```

### Tree 2 and tree 3: do it again

Each new tree looks at the **new** mistakes, which are now smaller:

| | Near houses guess | Far houses guess | Average mistake |
|---|---|---|---|
| Start | 73.33 | 73.33 | 36.67 |
| After tree 1 | 91.67 | 55.00 | 18.33 |
| After tree 2 | 100.83 | 45.83 | 9.44 |
| After tree 3 | 105.42 | 41.25 | 7.64 |

The mistake keeps shrinking. **That is gradient boosting!**

> **What does "gradient" mean?** It is a maths word for "which direction makes the mistake smaller?" Here, that direction is simply the mistake itself: go up if you were too low, go down if you were too high.

---

## 5. Now with your real houses

The average price of your 160 study houses is **105.38 lakhs**. That is the start.

### Your real tree 1

It learned these **mistakes** (not prices!):

| Question path | Mistake it found | Meaning |
|---|---|---|
| 3.95 km or less | **+72.93** | Much too low! Go up. |
| 3.95 to 18.90 km | **+10.82** | A little too low |
| 18.90 to 28.45 km | **−33.51** | Too high. Go down. |
| More than 28.45 km | **−55.57** | Much too high! |

### Follow one house: 2 km from the city

It may fix only 10% each time:

```
Start:          105.38
After tree 1:   105.38 + 0.1 × 72.93  =  112.67
After tree 2:   112.67 + 0.1 × 65.64  =  119.23
```

See? In tree 2 the mistake is smaller (65.64 instead of 72.93), because tree 1 already fixed some of it.

| After tree | Guess for 2 km |
|---|---|
| Start | 105.38 lakhs |
| 1 | 112.67 lakhs |
| 5 | 135.24 lakhs |
| 20 | 165.64 lakhs |
| 50 | 176.33 lakhs |
| 100 | **178.60 lakhs** ✅ |

Type `2` in `predict.py` and you will see these same steps.

---

## 6. What do the two big rules do?

### `n_estimators`: how many fixes?

| Trees | Study mistake | Exam mistake |
|---|---|---|
| 1 | 32.79 | 30.16 |
| 5 | 24.55 | 23.33 |
| 20 | 12.47 | 12.98 |
| 50 | 8.47 | **10.65** 🏆 |
| 100 | 7.55 | 10.81 |

The **study** mistake keeps falling. The **exam** mistake stops falling after about 50 trees.

- **Too few trees:** not finished learning. This is **underfitting**.
- **Too many trees:** it starts to fix tiny things that are just luck. This is **overfitting**. With 1000 trees, the exam score drops from 0.880 to 0.845.

This is different from a random forest, where extra trees do not cause memorising.

### `learning_rate`: how big is each fix?

All with 100 trees:

| Learning rate | Study score | Exam score | What happens |
|---|---|---|---|
| 0.01 | 0.705 | 0.665 | Steps too small. Not finished! |
| 0.05 | 0.934 | 0.883 | Good |
| **0.1** | 0.948 | **0.880** | Good |
| 0.5 | 0.975 | 0.853 | Steps too big |
| 1.0 | 0.977 | 0.838 | Jumps, and memorises |

It is like walking to a chair in the dark. 🪑 Tiny steps take forever. Giant jumps make you fall over it. Small, steady steps are best.

---

## 7. How do we know it learned properly?

```python
for name, model in [("Only 5 trees", beginner), ("All 100 trees", expert)]:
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
| Only 5 trees | 0.524 | 0.474 | 23.33 lakhs |
| **All 100 trees** | 0.948 | **0.880** | **10.81 lakhs** |

The beginner is bad at **both** the homework and the exam. That is the sign of **underfitting**: it stopped learning too early.

![Two graphs. With 5 trees the line is too flat. With 100 trees it follows the jumps.](example_graph.png)

The grey sticks are the mistakes. On the left the line is too flat, because it had time for only 5 small fixes. On the right it follows the jumps.

> **What is this score?** Its name is **R²**. 1.0 is perfect. 0 is about as good as always saying the average price. Below 0 is even worse than that!

---

## 8. Can we watch it learn?

Yes! `predict.py` shows the guess after different numbers of trees:

```python
steps = list(expert.staged_predict(house))
for number in [1, 5, 20, 50, 100]:
    print(f"    After tree {number:>3}: {steps[number - 1][0]:.2f} lakhs")
```

- `staged_predict` gives the guess after **every** tree, from 1 to 100.
- We print only five of them.
- We write `number - 1` because Python counts from 0.

Try `2`, then `12`, then `17`. Sometimes the guess goes the wrong way first and is fixed later. At 12 km it goes **up** to 109.02, then **down** to 87.30. The first trees put 12 km in the same group as the expensive IT park. Later trees found the old factory area and corrected it.

---

## 9. What happens when we save the model?

```python
joblib.dump({"beginner": beginner, "expert": expert}, FOLDER / "house_model.pkl")
```

You are saving two trained brains in one file:

1. **The beginner, with 5 trees**, in the drawer called `"beginner"`.
2. **The expert, with 100 trees**, in the drawer called `"expert"`.

Later, `predict.py` opens the file and uses both brains **without training them again**. It gives them a new distance and asks for a price.

```
house_data.csv  -->  train.py  -->  house_model.pkl  -->  predict.py  -->  price + 2 graphs
```

---

## 10. Remember this

1. Gradient boosting starts with the **average** and then fixes its mistakes.
2. Each tiny tree learns the **mistakes**, not the price.
3. `learning_rate` is the size of each fix. `n_estimators` is the number of fixes.
4. Too few trees: not finished. Too many trees: memorising.
5. Final guess = start + all the small fixes.

**Which of the three is best?** On this data they are almost equal: the small decision tree has an average mistake of 10.35 lakhs, boosting 10.81 and the forest 10.89. With many clues, forests and boosting usually win. Always test on **your** data!
