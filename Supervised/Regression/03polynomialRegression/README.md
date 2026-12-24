# 🏠 Polynomial House Price Guesser

**Teach your computer to guess a house price from its age, using a CURVE.**

Never written code before? Perfect. Go slowly, from top to bottom.

---

## 1. The big idea

In our pretend town:

- A **new** house costs a lot. It is shiny! ✨
- A **middle-aged** house costs less. It is worn out.
- A **very old** house costs more again. It is a special heritage house! 🏛️

So the price goes **down**, then **up**. Like a smile, or a slide with a climb at the end.

We show the computer 60 houses. It learns the shape and guesses the price of a new one. Learning from examples like this is called **machine learning**.

---

## 2. What is Polynomial Regression?

**Simple linear regression** uses a stiff wooden ruler. It can only draw a straight line.

**Polynomial regression** uses a bendy ruler. It can draw a curve.

```
price
  |*                                    
  | *                                   
  |   *                              *  
  |     *                         *     
  |        *                   *        
  |            *          *             
  |                 *                   
  +------------------------------------ age
   new           middle-aged          very old
```

Try to put one straight line through those stars. You can't! You need to **bend**.

### How does it bend?

With one small trick: we give the computer an extra clue, **age × age**.

| age | age × age |
|---|---|
| 1 | 1 |
| 10 | 100 |
| 50 | 2,500 |
| 100 | 10,000 |

See how the second column grows slowly, then very fast? That is what bends the line.

```
Straight line:  price = start + (a × age)
Curve:          price = start + (a × age) + (b × age × age)
```

You may know this from school as **y = ax² + bx + c** (the letters are just swapped around).

**Degree** tells the computer how bendy the ruler is. Degree 1 is a straight line. Degree 2 is one bend, and that is what we use.

---

## 3. What is in the folder?

| File | Think of it as | What it does |
|---|---|---|
| `house_data.csv` | 📖 The story book | 60 houses with age and price |
| `train.py` | 👩‍🏫 The teacher | Finds the best curve |
| `predict.py` | 🔮 The guesser | Asks you an age, guesses the price in two ways and draws 2 graphs |
| `example_graph.png` | 🖼️ A photo | The graphs shown on this page |
| `README.md` | 🗺️ The map | This page |

Running `train.py` creates `house_model.pkl`. That is the computer's **saved brain** 🧠. Running `predict.py` creates `graph.png`, a picture of your latest guess.

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 4. Let's run it!

**Step 1: Install Python** from https://www.python.org/downloads/. On Windows, tick **"Add Python to PATH"** before you click Install.

**Step 2: Unzip the folder.** On Windows, right-click the ZIP and choose **Extract All**. On Mac, double-click it.

**Step 3: Open a terminal in the folder.** A terminal is a window where you type orders to the computer.

- **Windows:** open the `03polynomialRegression` folder, click the address bar, type `cmd`, press **Enter**.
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
Number of houses: 60
Straight line score: 0.368
Curve score:         0.970   (1.0 is perfect)
The rule is:
  price = 121.34 + (-2.4711 x age) + (0.02050 x age x age)
Saved! Now run:  python predict.py
```

Look at the two scores. The straight line does badly. The curve does very well!

**Step 6: Ask for a guess.**

```
python predict.py
```

```
How old is the house in years, 0 to 100 (or q to quit): 100
>>> Straight line guess: 45.64 lakhs (Rs 4,563,809)
>>> Curve guess:         79.22 lakhs (Rs 7,921,927)   <- trust this one
    They disagree by 33.58 lakhs
Graph saved as graph.png. Close the graph window to continue.
```

Two graphs open in a new window. Look at them, then **close the window** to continue.

Try more ages. Type `q` to stop. 🎉 **You just used polynomial regression!**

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
age_years,price_lakhs
46,52.09
```

The first line has the column names. Each line after that is one house. This one is 46 years old and costs 52.09 lakhs (1 lakh = 100,000 rupees).

### `train.py` (the teacher)

**Step 1: Bring in the tools**

```python
import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
```

| Tool | Its job |
|---|---|
| `joblib` | Saves the brain |
| `pandas` (nickname `pd`) | Reads tables |
| `LinearRegression` | Finds the best numbers |
| `PolynomialFeatures` | Makes the extra clue, age × age |
| `make_pipeline` | Joins two jobs into one |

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
X = data[["age_years"]]
y = data["price_lakhs"]
```

`X` is the clue (age). `y` is the answer (price). X has **two** brackets because the learner wants a **table** of clues, even when there is only one.

**Step 4: Try the stiff ruler first**

```python
line = LinearRegression()
line.fit(X, y)
```

Make an empty brain, then `fit` ("study!"). It can only draw a straight line. Its score is **0.368**, which is bad.

**Step 5: Now the bendy ruler**

```python
model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    LinearRegression(),
)
model.fit(X, y)
```

A **pipeline** is like a small factory with two workers in a row:

```
age 20  -->  worker 1: PolynomialFeatures  -->  20 and 400  -->  worker 2: LinearRegression  -->  price
```

- Worker 1 takes the age and also makes age × age. `degree=2` means "go up to age × age".
- Worker 2 finds the best number for each clue.
- `include_bias=False` means "do not add an extra column of 1s". Worker 2 already finds the starting price by itself.

Look closely: worker 2 is the **same** `LinearRegression` as before! The only new thing is the extra clue. The score jumps to **0.970**.

**Step 6: Look at the rule**

```python
learner = model[-1]
start = learner.intercept_
a, b = learner.coef_
```

`[-1]` means "the last one", so we get worker 2. `intercept_` is the starting price. `coef_` holds two numbers, one for age and one for age × age, and we put them in two boxes, `a` and `b`.

**Step 7: Save the brain**

```python
joblib.dump(model, FOLDER / "house_model.pkl")
```

`dump` means "put it in a file". Only the curve is saved.

**What is the score?** It says how closely the line or curve follows the houses. 1.0 is perfect. We check it on the same houses it studied, to keep things simple. In bigger projects, people hide some houses and test on those, like a surprise exam. Project 02 does that.

### `predict.py` (the guesser)

**Step 1: Bring in the tools.** Two are new: `matplotlib.pyplot` (nickname `plt`) draws graphs, and `mean_absolute_error` measures the average mistake.

**Step 2: Wake up the brain**

```python
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
```

"If the brain file is not there, stop and tell the user what to do."

```python
curve = joblib.load(MODEL_FILE)
```

This is the bendy ruler that `train.py` saved.

**Step 3: Make a straight line too**

```python
line = LinearRegression()
line.fit(X, y)
```

`train.py` did not save the straight line, so we quickly learn it again. Now we have two guessers, `line` and `curve`, and can compare them.

**Step 4: Teach the computer to draw one graph**

```python
def draw_one(box, name, model, color, age):
```

`def` teaches a new trick called `draw_one`. We need two graphs that look the same, so we write the trick once and use it twice, with a different `model` each time.

```python
    guesses = model.predict(X)
    mistake = mean_absolute_error(y, guesses)
    score = model.score(X, y)
```

Guess all 60 houses. Then find how wrong the guesses are on average, and the score.

```python
    box.vlines(data["age_years"], y, guesses, color="#b0b0b0", label="Mistake")
```

`vlines` draws **standing sticks**. Each stick goes from the real price to the guessed price. **A long stick is a big mistake.**

```python
    box.scatter(data["age_years"], y, color="#257de0", zorder=2, label="Real houses")
```

`scatter` draws **dots**, one for each real house: how far right is the age, how high is the price. `#257de0` is a colour code for blue. `zorder=2` puts the dots on top of the sticks.

```python
    ages = pd.DataFrame({"age_years": range(0, 101)})
    box.plot(ages["age_years"], model.predict(ages), color=color,
```

`range(0, 101)` gives 0, 1, 2... up to 100. (It stops just before 101.) We guess the price for every age, and `plot` joins the guesses into a line. A straight line needs only two points, but a curve needs many small steps to look smooth.

```python
    price = model.predict(pd.DataFrame({"age_years": [age]}))[0]
    box.scatter([age], [price], color="black", marker="*", s=300,
```

Your house, as a big black star. `[0]` takes the first guess from the list. Python counts from 0!

**Step 5: Put 2 graphs side by side**

```python
    figure, (left, right) = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    draw_one(left, "Straight line (linear)", line, "#f47230", age)
    draw_one(right, "Curve (polynomial)", curve, "#00b894", age)
```

`subplots(1, 2)` splits the paper into 1 row with 2 boxes, `left` and `right`. `sharey=True` gives both the **same price ruler**, so the comparison is fair. Then we use our trick twice.

```python
    figure.savefig(FOLDER / "graph.png", dpi=120)
    plt.show()
    plt.close()
```

- `savefig` saves the picture as `graph.png`. Each new guess replaces the old picture.
- `show` opens the window. **The program waits until you close it.**
- `close` throws the paper away, so the next graph starts clean.

**Step 6: Keep asking**

```python
while True:
    text = input(...)
```

`while True` means "do this again and again, forever". `input` asks the question and waits for you to type.

```python
    if text.lower() == "q":
        break
```

`break` means "stop repeating". `lower()` makes big letters small, so `Q` works too.

```python
    try:
        age = float(text)
    except ValueError:
        print("Oops! Please type a number only, like 20")
        continue
```

What you type is always **words**, even if you type `20`. `float` turns it into a real number. If you typed `abc`, that fails, and Python would normally crash. `try` and `except` are a safety net: "Try this. If it breaks, do this instead." `continue` jumps back to the question.

```python
    if not 0 <= age <= 100:
```

"If the number is **not** between 0 and 100..." then say Oops and ask again. The computer never saw houses outside this range.

Outside this range the curve keeps shooting up, and the guesses become silly.

**Step 7: Guess in both ways**

```python
    house = pd.DataFrame({"age_years": [age]})
    line_price = line.predict(house)[0]
    curve_price = curve.predict(house)[0]
```

Make a tiny table with one house and ask both guessers. You only give the age. The curve makes age × age by itself.

```python
    print(f"    They disagree by {abs(curve_price - line_price):.2f} lakhs")
```

`abs` removes the minus sign, because we only want to know how far apart they are.

**Step 8: Draw**

```python
    draw_graphs(age)
```

Now we use the trick we taught in Step 5.

---

## 6. Linear or polynomial: which is better?

![Two graphs side by side. The straight line misses most houses. The curve follows them.](example_graph.png)

Both graphs show the **same 60 houses**. Look at the **grey sticks**, the mistakes. On the left they are long. On the right they are tiny.

| | Straight line (linear) | Curve (polynomial) |
|---|---|---|
| Score (1.0 is perfect) | 0.368 😟 | **0.970** 😀 |
| Average mistake | 13.79 lakhs | **2.79 lakhs** |
| New houses | Guesses **too low** | Good |
| Middle-aged houses | Guesses **too high** | Good |
| Very old houses | Guesses **too low** | Good |

The straight line's average mistake is about **5 times bigger**.

### Now with real guesses

| Age | Straight line says | Curve says | They disagree by |
|---|---|---|---|
| 0 | 87.76 lakhs | 121.34 lakhs | 33.58 |
| 20 | 79.34 lakhs | 80.12 lakhs | **0.78** |
| 60 | 62.49 lakhs | 46.87 lakhs | 15.62 |
| 100 | 45.64 lakhs | 79.22 lakhs | 33.58 |

Who is right? Look in the CSV. The new house (age 0) really costs **117.92 lakhs**. The curve is close. The line is about 30 lakhs too low!

**Why is the line so bad?** The price goes down, then up. A straight line can only go one way. It picked "down", so it thinks a 100-year-old heritage house is the cheapest of all. Wrong!

**A trap at age 20:** both guesses are almost the same, because the line and the curve **cross** near there. A bad model can be right sometimes by luck, like a stopped clock. So never judge a model by one house. Look at the score and the average mistake for **all** the houses.

**So is polynomial always better?** No!

- Dots look like a **straight road** → use **linear** (project 01).
- Dots look like a **bend or a smile** → use **polynomial**.

**Always draw the dots first, then choose.**

---

## 7. Check the maths yourself

For a house that is 20 years old:

| Part | Sum | Result |
|---|---|---|
| Start | | 121.34 |
| Age | −2.4711 × 20 | −49.42 |
| Age × age | 0.0205 × 20 × 20 | +8.20 |
| **Total** | | **80.12 lakhs** ✅ |

Type `20` in `predict.py` and look at the curve guess. It is the same. No magic!

- The **minus** number pulls the price down as the house gets older.
- The **plus** number is tiny, but age × age becomes huge, so in the end it wins and pushes the price back up.

---

## 8. Be careful: too bendy is bad!

If you set the degree very high, like 15, the curve wiggles like a snake to touch every dot. It **memorises** the houses instead of understanding them, and then guesses badly for new ones. This is called **overfitting**.

**Rule:** use the smallest degree that does a good job.

---

## 9. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named ...` | Do Step 4 again. |
| `can't open file 'train.py'` | Wrong folder. Do Step 3 again. |
| `No module named matplotlib` | This is the drawing tool. Do the "install the helpers" step again. |
| The program looks stuck after a guess | It is waiting for you. Close the graph window. |
| No graph window opens | Open `graph.png` in the project folder. The picture is saved there too. |
| `I have not learned yet!` | Run `python train.py` first. |

---

## 10. Play and learn

1. Guess ages 0, 20, 60 and 100. Watch the curve's price go down, then up. When do the line and the curve agree?
2. Find the cheapest age. (Hint: it is close to 60.)
3. In `train.py`, change `degree=2` to `degree=1` and run it. The curve score drops to the straight line score! After the scores, you will see an error, because the rule now has only one number. That is fine. Change it back to 2 and run it again.

**The whole project in one line:** `train.py` bends a ruler to fit the houses, and `predict.py` shows why the curve beats the straight line. Well done! 🎈
