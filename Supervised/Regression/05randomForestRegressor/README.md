# 🏠 Random Forest Regressor: How Training Works

**Imagine you ask 100 friends to guess the price of a house, and then take the average of their guesses.** Each friend has seen different houses, so each one thinks a little differently.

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

## 2. How does the Random Forest learn?

### A quick reminder: one tree

A **decision tree** asks YES / NO questions like "Is it within 4 km?" until it reaches a **leaf** 🍃. The leaf's price is the average of the houses in it. (Project 04 explains this slowly.)

### The problem with one tree

One tree with no limits is like a child who learns the homework **by heart**. If one strange house is in the homework, the child believes it completely.

### The solution: ask many trees

How many sweets are in a jar? 🍬 One friend says 80. Another says 130. Another says 95. Each one is wrong, but the **average** of many friends is often very close. The too-high guesses and the too-low guesses cancel each other.

```
                     Your house: 8 km
                /       |        |        \
           Tree 1    Tree 2    Tree 3 ... Tree 100
              |         |        |          |
           150.20    107.40    150.20      ...
                \       |        |        /
                 take the AVERAGE of all 100
                           |
                     135.52 lakhs
```

---

## 3. How does training actually happen?

### First, one big tree (to compare)

```python
tree = DecisionTreeRegressor(random_state=42)
tree.fit(X_train, y_train)
```

There is **no limit** here. So it keeps asking questions until it has **123 leaves** for only 160 houses. Almost every house gets its own leaf. That is memorising!

### Then, the forest

```python
forest = RandomForestRegressor(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)
```

**A. `RandomForestRegressor(...)`: an empty field 🌱**

- `n_estimators=100` means: grow **100 trees**. ("Estimator" is a big word for "guesser".)
- `random_state=42` means: pick the same random houses every time, so results repeat.

**B. `forest.fit(...)`: growing the trees 🧠**

For **each** of the 100 trees, the computer does this:

1. Make a **new mixed bag** of houses (next section).
2. Grow a full tree from that bag.
3. Put the tree in the forest.

The trees do not talk to each other. Each one learns alone.

---

## 4. What is a "mixed bag"?

**This is the most important idea.** If all 100 trees studied the same houses, they would all give the same answer. Asking 100 copies of one friend is useless!

So each tree gets its own bag. Think of paper slips, one for each house:

1. Put all the slips in a hat. 🎩
2. Pull one out and write it down.
3. **Put it back in the hat!**
4. Repeat until you have as many as you started with.

Because we put slips back, some houses are picked **many times** and some are **never** picked.

### A tiny example with 6 pretend houses

| | Houses in the bag | Never picked |
|---|---|---|
| All houses | A B C D E F | |
| Bag for tree 1 | A A C D F F | B, E |
| Bag for tree 2 | B C C D E F | A |
| Bag for tree 3 | A B B B E F | C, D |

Every tree sees a slightly different town. This trick is called **bootstrapping**.

### Now with your real forest

Each tree picks 160 times from your 160 study houses:

| Tree | Different houses it saw | Houses it never saw | Its leaves |
|---|---|---|---|
| 1 | 107 | 53 | 91 |
| 2 | 103 | 57 | 86 |
| 3 | 98 | 62 | 84 |
| 4 | 106 | 54 | 92 |
| 5 | 98 | 62 | 82 |

On average, each tree sees about **101** different houses and misses about **59**.

> **Good to know:** when there are many clues (size, rooms, age...), a forest can also let each tree look at only some clues at a time. That makes the trees even more different. We have only one clue, so that does not matter here.

---

## 5. Why does the average help? Meet the strange house

Look at the study houses near 8 km:

| Distance | Price |
|---|---|
| 7.4 km | 140.94 |
| 7.7 km | 107.40 |
| **8.1 km** | **150.20** ← strangely expensive! |
| 8.6 km | 117.39 |
| 8.7 km | 118.64 |

Now ask: *"What does a house at 8 km cost?"*

**One big tree** says **150.20**. It simply copied the strange house at 8.1 km.

**The forest** has 100 different trees:

| What they say | How many trees |
|---|---|
| 150.20 (copying the strange house) | 59 |
| 107.40 | 30 |
| 140.94 | 7 |
| 117.39 | 2 |
| 128.42 | 1 |
| 118.64 | 1 |

Why do they disagree? Because **41 trees never had the strange house in their bag!** They looked at other neighbours. The average of all 100 is **135.52 lakhs**, a much calmer answer.

### Check the sum yourself

```
(59 × 150.20) + (30 × 107.40) + (7 × 140.94) + (2 × 117.39) + 128.42 + 118.64  =  about 13,552
13,552 ÷ 100 trees  =  135.52 lakhs ✅
```

---

## 6. What exactly does `n_estimators=100` do?

It sets how many friends you ask. This is what happened on your data:

| Trees | Exam score | Average mistake |
|---|---|---|
| 1 | 0.860 | 11.22 lakhs |
| 5 | 0.864 | 10.91 lakhs |
| 10 | 0.869 | 10.77 lakhs |
| 50 | 0.870 | 10.83 lakhs |
| **100** | **0.870** | 10.89 lakhs |
| 500 | 0.867 | 11.12 lakhs |

- After about 10 trees, almost nothing changes. The small ups and downs are just luck.
- More trees do **not** make it memorise more. They only make it steadier, and slower.
- Our trees are quite similar because they have only one clue. With many clues, more trees usually help more.

---

## 7. How do we know the forest learned properly?

```python
for name, model in [("One big tree", tree), ("Random forest", forest)]:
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
| One big tree | 0.977 | 0.839 | 12.31 lakhs |
| **Random forest** | 0.966 | **0.870** | **10.89 lakhs** |

The big tree is a little better at the **homework**, but the forest is better in the **exam**. When the study score is much higher than the exam score, the model has memorised. This is called **overfitting**.

The forest's win is small here, because we have only one clue. We also tested 20 different pretend towns, and the forest won in **19** of them.

![Two graphs. One big tree has sharp spikes. The random forest is calmer.](example_graph.png)

The orange line has sharp **spikes**, because it runs after single houses. The green line is **calmer**.

> **What is this score?** Its name is **R²**. 1.0 is perfect. 0 is about as good as always saying the average price. Below 0 is even worse than that!

---

## 8. Can we look inside the forest?

One tree can be printed and read. A hundred trees are too many to read! But we can ask some of them. `predict.py` does this:

```python
for number, one_tree in enumerate(forest.estimators_[:5], start=1):
    print(f"      Tree {number}: {one_tree.predict(house.values)[0]:.2f} lakhs")
```

- `forest.estimators_` is the list of all 100 trees.
- `[:5]` takes the first 5.
- `enumerate` counts them: 1, 2, 3...

Type `8` and you will see:

```
Tree 1: 150.20 lakhs
Tree 2: 107.40 lakhs
Tree 3: 150.20 lakhs
Tree 4: 150.20 lakhs
Tree 5: 150.20 lakhs
```

Tree 2 disagrees. Now you know why: the strange house was **not in its bag**.

---

## 9. What happens when we save the model?

```python
joblib.dump({"tree": tree, "forest": forest}, FOLDER / "house_model.pkl")
```

You are saving two trained brains in one file:

1. **The one big tree**, in the drawer called `"tree"`.
2. **The forest, with all 100 trees inside**, in the drawer called `"forest"`.

Later, `predict.py` opens the file and uses both brains **without training them again**. It gives them a new distance and asks for a price.

```
house_data.csv  -->  train.py  -->  house_model.pkl  -->  predict.py  -->  price + 2 graphs
```

---

## 10. Remember this

1. A random forest is **many trees**, and the answer is their **average**.
2. Each tree studies a **different mixed bag** of houses.
3. One tree can be fooled by one strange house. A forest is harder to fool.
4. More trees make it steadier, but after some point they stop helping.
5. You can read one tree, but not a whole forest.

**Next:** project 06, Gradient Boosting. There the trees do not vote. They **fix each other's mistakes**! ✏️
