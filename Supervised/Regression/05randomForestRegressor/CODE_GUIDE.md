# 🏠 Random Forest: Code Guide

**Teach your computer to guess a house price by asking 100 trees and taking the average.**

Never written code before? Perfect. Go slowly, from top to bottom.

---

## 1. The big idea

In our pretend town, the price depends on how far the house is from the city centre:

| Where | Price |
|---|---|
| 0 to 4 km: the city centre 🏙️ | Very high |
| 4 to 10 km: near the city | Quite high |
| 10 to 15 km: an old factory area 🏭 | Suddenly low |
| 15 to 19 km: a new IT park 💻 | Suddenly high again! |
| More than 19 km: villages 🌾 | Low, and slowly lower |

The price **jumps** up and down like stairs. We show the computer 200 houses, it learns the jumps, and then it guesses the price of a new house. Learning from examples like this is called **machine learning**.

---

## 2. What is a Random Forest?

First, a quick reminder. A **decision tree** guesses a price by asking yes / no questions, like "Is it closer than 4 km?" (Project 04 explains it slowly.)

One tree has a problem: it can be like a child who **memorises** answers. A **random forest** 🌳🌳🌳 fixes this by asking **many** trees.

### The jar of sweets 🍬

How many sweets are in the jar? One friend says 80. Another says 130. Another says 95. Each one is a bit wrong. But the **average** of 100 friends is often very close! Too-high guesses and too-low guesses cancel each other.

A random forest does the same: 100 trees guess, and we take the average.

### Why "random"?

If all 100 trees studied the same houses, they would all say the same thing. That is useless! So each tree gets its **own mixed bag** of houses:

- Put all 160 study houses in a bag.
- Pull one out, write it down, and **put it back**. Do this 160 times.
- Some houses are picked twice, and some are never picked.

Now every tree has seen a slightly different town, so each one thinks a little differently. (This is called **bootstrapping**.)

With many clues, you can also let each tree look at only some clues at each question. We have just one clue here, so that does not matter.

---

## 3. What is in the folder?

| File | Think of it as | What it does |
|---|---|---|
| `house_data.csv` | 📖 The story book | 200 houses with distance and price |
| `train.py` | 👩‍🏫 The teacher | Grows one big tree and a forest of 100 trees |
| `predict.py` | 🔮 The guesser | Asks you a distance, guesses the price in two ways and draws 2 graphs |
| `example_graph.png` | 🖼️ A photo | The graphs shown on this page |
| `README.md` | 🎓 The lesson | Explains how the training works, step by step |
| `CODE_GUIDE.md` | 🗺️ The map | This page |

Running `train.py` creates `house_model.pkl`. That is the computer's **saved brain** 🧠. Running `predict.py` creates `graph.png`, a picture of your latest guess.

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 4. Let's run it!

**Step 1: Install Python** from https://www.python.org/downloads/. On Windows, tick **"Add Python to PATH"** before you click Install.

**Step 2: Unzip the folder.** On Windows, right-click the ZIP and choose **Extract All**. On Mac, double-click it.

**Step 3: Open a terminal in the folder.** A terminal is a window where you type orders to the computer.

- **Windows:** open the `05randomForestRegressor` folder, click the address bar, type `cmd`, press **Enter**.
- **Mac:** open the **Terminal** app, type `cd ` (with a space after it), drag the folder in, press **Enter**.

**Step 4: Install the helpers.** You need the internet, and you do this only once.

```
python -m pip install pandas scikit-learn joblib matplotlib
```

**Step 5: Teach the computer.**

```
python train.py
```

You will see something like:

```
Number of houses: 200
Houses to study: 160 | Houses for the exam: 40
One big tree
  Study score     : 0.977
  Exam score      : 0.839   (1.0 is perfect)
  Average mistake : 12.31 lakhs
Random forest
  Study score     : 0.966
  Exam score      : 0.870   (1.0 is perfect)
  Average mistake : 10.89 lakhs
Saved! Now run:  python predict.py
```

**Step 6: Ask for a guess.**

```
python predict.py
```

```
How far is the house from the city centre in km, 0.5 to 30 (or q to quit): 8
>>> One big tree : 150.20 lakhs (Rs 15,020,000)
>>> Random forest: 135.52 lakhs (Rs 13,552,220)   <- trust this one
    The first 5 trees of the forest say:
      Tree 1: 150.20 lakhs
      Tree 2: 107.40 lakhs
      Tree 3: 150.20 lakhs
      Tree 4: 150.20 lakhs
      Tree 5: 150.20 lakhs
    The forest's answer is the average of all 100 trees
Graph saved as graph.png. Close the graph window to continue.
```

Two graphs open in a new window. Look at them, then **close the window** to continue. Try more distances. Type `q` to stop. 🎉

> **On Mac or Linux:** if `python` does not work, type `python3` instead.

---

## 5. The code, explained slowly

Open each file beside this page and follow along.

### First, a tiny Python lesson

You will see these again and again:

| You see | Baby meaning |
|---|---|
| `# hello` | A note for humans. The computer skips it. |
| `area = 5` | A box named `area` with 5 inside. `=` means "put into the box". |
| `print("hi")` | Show words on the screen. |
| `import tool` | Take a tool out of the toy box. |
| `import tool as t` | Take it out and give it a short nickname, `t`. |
| `model.fit(X, y)` | The dot means "use a skill that belongs to it". Here, the model uses its skill `fit`. |
| `def draw():` | Teach the computer a new trick called `draw`. It only does the trick when we call it later. |
| `f"Price: {price:.2f}"` | Words with a box inside. `{price:.2f}` shows the price with 2 numbers after the dot. |
| Spaces at the start of a line | "This line belongs to the line above it." Do not delete them! |

### `house_data.csv`

```
distance_km,price_lakhs
12.9,69.29
```

The first line has the column names. Each line after that is one house. This one is 12.9 km from the city centre and costs 69.29 lakhs (1 lakh = 100,000 rupees).

### `train.py` (the teacher)

**Step 1: Bring in the tools**

| Tool | Its job |
|---|---|
| `Path` | Finds files on your computer |
| `joblib` | Saves the brains |
| `pandas` (nickname `pd`) | Reads tables |
| `RandomForestRegressor` | Grows the forest |
| `DecisionTreeRegressor` | Grows one tree, to compare |
| `mean_absolute_error` | Measures the average mistake |
| `train_test_split` | Hides some houses for the exam |

```python
FOLDER = Path(__file__).resolve().parent
```

"Remember which folder I am in", so Python can find the CSV next to this file.

**Step 2: Open the CSV**

```python
data = pd.read_csv(FOLDER / "house_data.csv")
```

Read the table and put it in a box called `data`.

**Step 3: Clue and answer**

```python
X = data[["distance_km"]]
y = data["price_lakhs"]
```

`X` is the clue (distance). `y` is the answer (price). X has **two** brackets because the learner wants a **table** of clues, even when there is only one.

**Step 4: Hide some houses for a surprise exam**

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

`test_size=0.2` hides 20% of the houses. So **160 houses** are for studying (`train`) and **40 houses** are hidden for the exam (`test`). `random_state=42` shuffles the same way every time, so your results repeat.

**The exam is very important for trees.** A tree can learn the study houses by heart, like a child who memorises the answers. Only new houses show whether it really understood.

**Step 5: Grow one big tree with no limit**

```python
tree = DecisionTreeRegressor(random_state=42)
tree.fit(X_train, y_train)
```

We did not set any limit, so the tree keeps asking questions until almost every house has its **own leaf**. It memorises.

**Step 6: Grow a forest**

```python
forest = RandomForestRegressor(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)
```

`n_estimators=100` means "grow **100 trees**". "Estimator" is just a big word for "guesser". `random_state=42` makes the random picking the same every time.

**Step 7: Give both of them the exam**

```python
for name, model in [("One big tree", tree), ("Random forest", forest)]:
    guesses = model.predict(X_test)
```

`for` means "do this once for each thing in the list". So both get the same exam.

- **Study score:** how well it does on houses it has already seen.
- **Exam score:** how well it does on hidden houses. **This is the one that matters.** 1.0 is perfect.
- **Average mistake:** how many lakhs the guesses are wrong by, on average. Smaller is better.

Look at the big tree: study score **0.977**, but exam score only **0.839**. Great at homework, weaker in the exam. That gap is called **overfitting**.

**Step 8: Save both brains**

```python
joblib.dump({"tree": tree, "forest": forest}, FOLDER / "house_model.pkl")
```

The `{ }` is a **dictionary**: a box with labelled drawers. One drawer is called "tree" and one is called "forest".

### `predict.py` (the guesser)

**Step 1: Bring in the tools.** One is new: `matplotlib.pyplot`, nickname `plt`. It draws graphs.

**Step 2: Wake up the brains**

```python
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
brains = joblib.load(MODEL_FILE)
tree = brains["tree"]
forest = brains["forest"]
```

If the brain file is not there, stop and tell the user what to do. If it is there, open it and take out the two brains by their names.

Then we open the houses and split them again with `random_state=42`. The same number gives the **same** 40 exam houses as in `train.py`.

**Step 3: Teach the computer to draw one graph**

```python
def draw_one(box, name, model, color, distance):
```

`def` teaches a new trick called `draw_one`. We need two graphs that look the same, so we write it once and use it twice.

```python
    guesses = model.predict(X_test)
    mistake = mean_absolute_error(y_test, guesses)
    score = model.score(X_test, y_test)
```

Guess the 40 exam houses, then find the average mistake and the score.

```python
    box.scatter(X_train["distance_km"], y_train, color="#9dc8f7", s=20,
    box.vlines(X_test["distance_km"], y_test, guesses, color="#808080", label="Mistake")
    box.scatter(X_test["distance_km"], y_test, color="#1757ac", s=35, zorder=2,
```

- `scatter` draws **dots**: how far right is the distance, how high is the price. Pale blue dots are study houses. Dark blue dots are exam houses. (`#9dc8f7` is just a colour code.)
- `vlines` draws **standing sticks**, from the real price to the guessed price. **A long stick is a big mistake.**

```python
    road = pd.DataFrame({"distance_km": [step / 10 for step in range(5, 301)]})
    box.plot(road["distance_km"], model.predict(road), color=color,
```

`range(5, 301)` counts 5, 6, 7... up to 300. Divided by 10, that is 0.5, 0.6, 0.7... up to 30 km. We ask for a guess at every step of the road, and `plot` joins the guesses into a line.

```python
    price = model.predict(pd.DataFrame({"distance_km": [distance]}))[0]
    box.scatter([distance], [price], color="black", marker="*", s=300,
```

Your house, as a big black star. `[0]` takes the first guess from the list. Python counts from 0!

**Step 4: Put 2 graphs side by side**

```python
    figure, (left, right) = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    draw_one(left, "One big tree", tree, "#f47230", distance)
    draw_one(right, "Random forest", forest, "#00b894", distance)
```

`subplots(1, 2)` splits the paper into 1 row with 2 boxes. `sharey=True` gives both the **same price ruler**, so the comparison is fair.

```python
    figure.savefig(FOLDER / "graph.png", dpi=120)
    plt.show()
    plt.close()
```

- `savefig` saves the picture as `graph.png`. Each new guess replaces the old picture.
- `show` opens the window. **The program waits until you close it.**
- `close` throws the paper away, so the next graph starts clean.

**Step 5: Keep asking**

```python
while True:
    if text.lower() == "q":
        break
```

`while True` means "do this again and again". `break` means "stop repeating". `lower()` makes big letters small, so `Q` works too.

```python
    try:
        distance = float(text)
    except ValueError:
        print("Oops! Please type a number only, like 12")
        continue
```

What you type is always **words**. `float` turns it into a real number. If you typed `abc`, that fails. `try` and `except` are a safety net: "Try this. If it breaks, do this instead." `continue` jumps back to the question.

```python
    if not 0.5 <= distance <= 30:
```

The computer never saw houses outside this range, so we do not let it guess there.

**Step 6: Guess in both ways**

```python
    house = pd.DataFrame({"distance_km": [distance]})
    tree_price = tree.predict(house)[0]
    forest_price = forest.predict(house)[0]
```

Make a tiny table with one house and ask both brains.

**Step 7: Ask the first 5 trees**

```python
    for number, one_tree in enumerate(forest.estimators_[:5], start=1):
        print(f"      Tree {number}: {one_tree.predict(house.values)[0]:.2f} lakhs")
```

- `forest.estimators_` is the list of all 100 trees. `[:5]` takes only the first 5.
- `enumerate` counts them for us: 1, 2, 3...
- `house.values` gives only the numbers without the column name, because the trees inside a forest want plain numbers.

**Step 8: Draw the 2 graphs.** Now we use the trick we taught in Step 4.

---

## 6. How bad and how good?

![Two graphs side by side. One big tree makes sharp spikes. The random forest is calmer.](example_graph.png)

Look at the orange line. It has sharp **spikes**, because it runs after almost every single house. The green line is **calmer**.

| | One big tree | Random forest |
|---|---|---|
| Study score | 0.977 | 0.966 |
| Exam score (1.0 is perfect) | 0.839 | **0.870** 😀 |
| Average mistake | 12.31 lakhs | **10.89 lakhs** |

The forest is a little worse on the homework but **better in the exam**. That is what we want!

**Is it a big win?** No, it is a small one, and we should be honest about that. We have only one clue, so the 100 trees are quite similar. With many clues the trees differ more, and the forest usually helps more.

**Does the forest always win?** Not always. We made 20 different pretend towns and tested both. The forest won in **19 of them**.

### See the memorising with your own eyes

Look at **8 km**. In the CSV there is one unusual house at 8.1 km that costs **150.20 lakhs**. Its neighbours cost 107 to 141.

- The big tree says **150.20**. It simply copied that one house!
- The forest says **135.52**. Some of its trees never saw that house, so they pull the guess down.

---

## 7. Check it yourself

When you type 8, the first 5 trees say:

| Tree | Guess |
|---|---|
| 1 | 150.20 |
| 2 | 107.40 |
| 3 | 150.20 |
| 4 | 150.20 |
| 5 | 150.20 |

Average of these five: (150.20 + 107.40 + 150.20 + 150.20 + 150.20) ÷ 5 = **141.64 lakhs**.

Tree 2 did not have the unusual house in its bag, so it copied a different neighbour (107.40, at 7.7 km). The full forest does the same sum with all **100** trees and gets **135.52 lakhs** ✅.

---

## 8. All the models together

Projects 04, 05 and 06 use the **same CSV** and the **same exam**, so we can compare them:

| Model | Project | Exam score | Average mistake |
|---|---|---|---|
| Only 5 boosting trees | 06 | 0.474 | 23.33 lakhs |
| Straight line | 04 | 0.535 | 21.04 lakhs |
| One big tree, no limit | 05 | 0.839 | 12.31 lakhs |
| **Random forest** | 05 | 0.870 | 10.89 lakhs |
| **Gradient boosting** | 06 | 0.880 | 10.81 lakhs |
| **Small decision tree** | 04 | 0.885 | 10.35 lakhs |

**Surprise: the small, simple tree wins here, by a tiny bit!** Our data has only one clue and a few clear stairs, which is perfect for a small tree. The last three are so close that a different set of houses could change the order.

With **many** clues (size, rooms, age, area...), forests and boosting usually do better than one tree. So the lesson is: **start simple, then test which one is best on your data.**

---

## 9. Be careful

- **More trees do not make it memorise more.** They make the guess steadier. But after some point extra trees only make it slower.
- **You cannot read a forest easily.** One tree has questions you can follow. A hundred trees are too many to read.
- **A forest cannot go beyond what it saw.** Its answers are always averages of study houses.

---

## 10. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named ...` | Do Step 4 again. |
| `can't open file 'train.py'` | Wrong folder. Do Step 3 again. |
| `I have not learned yet!` | Run `python train.py` first. |
| The program looks stuck after a guess | It is waiting for you. Close the graph window. |
| No graph window opens | Open `graph.png` in the project folder. The picture is saved there too. |

---

## 11. Play and learn

1. Guess 8 and then 12. Do the 5 trees agree more, or less?
2. In `train.py`, change `n_estimators=100` to `1`, then `10`, then `500`. Run `train.py` each time and watch the exam score. (For the `1` test, `predict.py` will show only one tree. That is fine.)
3. Add `min_samples_leaf=5` inside `RandomForestRegressor(...)`. It means "every leaf needs at least 5 houses". Look at the graph. Is the line calmer?

**The whole project in one line:** `train.py` grows 100 slightly different trees, and `predict.py` takes the average of their guesses. Well done! 🎈
