# 🏠 Gradient Boosting: Code Guide

**Teach your computer to guess a house price by fixing its own mistakes, again and again.**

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

## 2. What is Gradient Boosting?

First, a quick reminder. A **decision tree** guesses a price by asking yes / no questions, like "Is it closer than 4 km?" (Project 04 explains it slowly.)

**Gradient boosting** uses many **tiny** trees, one after another. Each new tree looks at the mistakes so far and **fixes a little bit**.

### Drawing a face ✏️

1. First you draw a plain circle. It is a bad face.
2. You look: "The eyes are missing." You add eyes.
3. You look again: "The nose is missing." You add a nose.
4. After many small fixes, it is a good face!

### The same with a house

Say the real price is **180**:

| Round | Guess | Mistake left | What happens |
|---|---|---|---|
| Start | 105 | 75 | Begin with the average price |
| Tree 1 | 112.5 | 67.5 | Fix 10% of 75 |
| Tree 2 | 119.3 | 60.8 | Fix 10% of 67.5 |
| ... | ... | ... | Keep going |
| Tree 100 | about 180 | almost 0 | Very close! |

### Forest or boosting?

| | Random forest (project 05) | Gradient boosting |
|---|---|---|
| Trees work | All at the **same time** | **One after another** |
| Each tree is | Big | Tiny |
| Final answer | The **average** | Start + **all the small fixes** |
| Like | 100 friends voting | One artist fixing a drawing 100 times |

**Boosting** means making many weak helpers strong together. **Gradient** is a maths word for "which way should I go to make the mistake smaller?"

---

## 3. What is in the folder?

| File | Think of it as | What it does |
|---|---|---|
| `house_data.csv` | 📖 The story book | 200 houses with distance and price |
| `train.py` | 👩‍🏫 The teacher | Grows small trees one by one, each fixing old mistakes |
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

- **Windows:** open the `06gradientBoostingRegressor` folder, click the address bar, type `cmd`, press **Enter**.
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
Only 5 trees
  Study score     : 0.524
  Exam score      : 0.474   (1.0 is perfect)
  Average mistake : 23.33 lakhs
All 100 trees
  Study score     : 0.948
  Exam score      : 0.880   (1.0 is perfect)
  Average mistake : 10.81 lakhs
Saved! Now run:  python predict.py
```

**Step 6: Ask for a guess.**

```
python predict.py
```

```
How far is the house from the city centre in km, 0.5 to 30 (or q to quit): 2
>>> Only 5 trees : 135.24 lakhs (Rs 13,524,157)
>>> All 100 trees: 178.60 lakhs (Rs 17,860,000)   <- trust this one
    Start (average price): 105.38 lakhs
    After tree   1: 112.67 lakhs
    After tree   5: 135.24 lakhs
    After tree  20: 165.64 lakhs
    After tree  50: 176.33 lakhs
    After tree 100: 178.60 lakhs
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
| `GradientBoostingRegressor` | Grows the team of small trees |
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

**Step 5: First stop early, after 5 trees**

```python
beginner = GradientBoostingRegressor(
    n_estimators=5, learning_rate=0.1, max_depth=2, random_state=42
)
beginner.fit(X_train, y_train)
```

| Word | Meaning |
|---|---|
| `n_estimators=5` | Use only 5 trees |
| `learning_rate=0.1` | Each tree fixes only 10% of the mistake. Small, careful steps. |
| `max_depth=2` | Each tree is tiny: at most 2 questions in a row |
| `random_state=42` | Same result every time |

Why not fix 100% at once? A child who runs too fast falls down. Small steps usually give a better final answer.

**Step 6: Now let the team grow to 100 trees**

```python
expert = GradientBoostingRegressor(
    n_estimators=100, learning_rate=0.1, max_depth=2, random_state=42
)
expert.fit(X_train, y_train)
```

Everything is the same except `n_estimators=100`. So the difference you see comes **only** from having more trees.

**Step 7: Give both of them the exam**

```python
for name, model in [("Only 5 trees", beginner), ("All 100 trees", expert)]:
    guesses = model.predict(X_test)
```

`for` means "do this once for each thing in the list". So both get the same exam.

- **Study score:** how well it does on houses it has already seen.
- **Exam score:** how well it does on hidden houses. **This is the one that matters.** 1.0 is perfect.
- **Average mistake:** how many lakhs the guesses are wrong by, on average. Smaller is better.

**Step 8: Save both brains**

```python
joblib.dump({"beginner": beginner, "expert": expert}, FOLDER / "house_model.pkl")
```

The `{ }` is a **dictionary**: a box with labelled drawers. One drawer is called "beginner" and one is called "expert".

### `predict.py` (the guesser)

**Step 1: Bring in the tools.** One is new: `matplotlib.pyplot`, nickname `plt`. It draws graphs.

**Step 2: Wake up the brains**

```python
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
brains = joblib.load(MODEL_FILE)
beginner = brains["beginner"]
expert = brains["expert"]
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
    draw_one(left, "Only 5 trees", beginner, "#f47230", distance)
    draw_one(right, "All 100 trees", expert, "#00b894", distance)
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
    beginner_price = beginner.predict(house)[0]
    expert_price = expert.predict(house)[0]
```

Make a tiny table with one house and ask both brains.

**Step 7: Watch the guess get better**

```python
    steps = list(expert.staged_predict(house))
    for number in [1, 5, 20, 50, 100]:
        print(f"    After tree {number:>3}: {steps[number - 1][0]:.2f} lakhs")
```

`staged_predict` gives the guess after **every** tree: 1 tree, 2 trees, 3 trees... up to 100. We show only five of them. We write `number - 1` because Python counts from 0, so tree 1 is at place 0.

**Step 8: Draw the 2 graphs.** Now we use the trick we taught in Step 4.

---

## 6. How bad and how good?

![Two graphs side by side. With 5 trees the line is too flat. With 100 trees it follows the jumps.](example_graph.png)

The left graph is the **same** model, stopped too early. The right graph shows it after 100 trees. Look how the **grey sticks** (the mistakes) shrink!

| | Only 5 trees | All 100 trees |
|---|---|---|
| Exam score (1.0 is perfect) | 0.474 😟 | **0.880** 😀 |
| Average mistake | 23.33 lakhs | **10.81 lakhs** |

**Why is the left one so flat?** It began with the average price for everybody and had time for only 5 small fixes. This is called **underfitting**: it has not learned enough yet.

### How the exam mistake falls

| After how many trees | Average mistake |
|---|---|
| 1 | 30.16 lakhs |
| 5 | 23.33 lakhs |
| 20 | 12.98 lakhs |
| 50 | **10.65 lakhs** |
| 100 | 10.81 lakhs |

Big wins at the start, then almost nothing. Tree 100 is even a tiny bit worse than tree 50. More is not always better!

---

## 7. Check it yourself

Type **2** and look at the steps:

```
Start (average price): 105.38 lakhs
After tree   1: 112.67 lakhs
```

What did tree 1 do? It saw that houses near the city centre cost about **72.93 lakhs more** than the average. But it may fix only 10% (`learning_rate=0.1`):

```
105.38 + 0.1 × 72.93
= 105.38 + 7.29
= 112.67 lakhs ✅
```

Then tree 2 looks at what is still wrong, and adds its own small fix. After 100 trees the guess is **178.60 lakhs**.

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

- **Too few trees:** it has not learned enough (**underfitting**). You saw this on the left graph.
- **Too many trees:** it starts to memorise (**overfitting**). With 1000 trees, the study score goes up to 0.977, but the exam score **falls** to 0.845.
- **A small learning rate needs more trees.** Tiny steps need more steps to reach the same place.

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

1. Guess 2, 12 and 17. Which guess moves the most from the start?
2. In `train.py`, change `n_estimators=100` to `1000` and run it. Watch the study score go up and the exam score go down. (`predict.py` will still show the first 100 trees in its list.)
3. Change `learning_rate=0.1` to `1.0` in both places. Now each tree fixes everything at once. Is the exam score better or worse?

**The whole project in one line:** `train.py` grows 100 tiny trees that fix each other's mistakes, and `predict.py` adds up all the small fixes. Well done! 🎈
