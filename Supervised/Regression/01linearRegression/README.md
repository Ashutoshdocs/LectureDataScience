# 🏠 Simple House Price Guesser

**Teach your computer to guess a house price from ONE clue: its size.**

Never written code before? Perfect. Go slowly, from top to bottom.

---

## 1. The big idea

Small house, small price. Big house, big price. You already know this!

We show the computer 50 houses with their sizes and prices. It finds the pattern. Then you tell it a new size, and it guesses the price.

Learning from examples like this is called **machine learning**.

---

## 2. What is Simple Linear Regression?

- **Simple** = only **one** clue (the size).
- **Linear** = a straight **line**.
- **Regression** = guessing a **number** (the price).

Imagine every house is a dot on paper. The computer takes a ruler and draws the **one straight line** that passes closest to all the dots:

```
price
  |                      . /
  |                   . / .
  |                 . /
  |              . / .
  |           . /
  |         / .
  |      . /
  +--------------------------- size
```

For a new house, find its size at the bottom, go up to the line, and read the price. That is all!

Every straight line needs only two numbers:

```
price = start + slope × size
```

- **start**: where the line begins.
- **slope**: how much the price goes up for each extra square foot.

You may know this from school as **y = mx + c**.

---

## 3. What is in the folder?

| File | Think of it as | What it does |
|---|---|---|
| `house_data.csv` | 📖 The story book | 50 houses with size and price |
| `train.py` | 👩‍🏫 The teacher | Finds the best line |
| `predict.py` | 🔮 The guesser | Asks you a size, guesses the price and draws a graph |
| `example_graph.png` | 🖼️ A photo | The graph shown on this page |
| `README.md` | 🗺️ The map | This page |

Running `train.py` creates `house_model.pkl`. That is the computer's **saved brain** 🧠. Running `predict.py` creates `graph.png`, a picture of your latest guess.

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 4. Let's run it!

**Step 1: Install Python** from https://www.python.org/downloads/. On Windows, tick **"Add Python to PATH"** before you click Install.

**Step 2: Unzip the folder.** On Windows, right-click the ZIP and choose **Extract All**. On Mac, double-click it.

**Step 3: Open a terminal in the folder.** A terminal is a window where you type orders to the computer.

- **Windows:** open the `01linearRegression` folder, click the address bar, type `cmd`, press **Enter**.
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
Number of houses: 50
Learning finished! The rule is:
  price = 9.78 + 0.0498 x area
  Score: 0.978   (1.0 is perfect)
Saved! Now run:  python predict.py
```

**Step 6: Ask for a guess.**

```
python predict.py
```

```
House size in square feet, 500 to 3500 (or q to quit): 1500
>>> My guess:  (Rs 8,446,751)
Graph saved as graph.png. Close the graph window to continue.
```

A graph opens in a new window. Look at it, then **close it** to continue.

Try more sizes. Type `q` to stop. 🎉 **You just used machine learning!**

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
area_sqft,price_lakhs
620,41.55
```

The first line has the column names. Each line after that is one house. This one is 620 square feet and costs 41.55 lakhs (1 lakh = 100,000 rupees).

### `train.py` (the teacher)

**Step 1: Bring in the tools**

```python
from pathlib import Path
import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
```

| Tool | Its job |
|---|---|
| `Path` | Finds files on your computer |
| `joblib` | Saves the brain |
| `pandas` (nickname `pd`) | Reads tables |
| `LinearRegression` | Finds the best line |

```python
FOLDER = Path(__file__).resolve().parent
```

`__file__` is this file. `.parent` is the folder it lives in. So this line means "remember which folder I am in", and Python can find the CSV next to it.

**Step 2: Open the CSV**

```python
data = pd.read_csv(FOLDER / "house_data.csv")
```

Read the table and put it in a box called `data`. The `/` joins the folder and the file name.

**Step 3: Clue and answer**

```python
X = data[["area_sqft"]]
y = data["price_lakhs"]
```

`X` is the clue (size). `y` is the answer (price).

Why **two** brackets for X? The learner wants a **table** of clues, even when there is only one. Two brackets give a table. One bracket gives a simple list, which is right for the answers.

**Step 4: Learn!**

```python
model = LinearRegression()
model.fit(X, y)
```

The first line makes an empty brain. The second line, `fit`, means **"study!"** The computer finds the one line with the smallest total mistake. (It squares each mistake first, so big mistakes hurt much more than small ones.)

**Step 5: Look at the rule**

```python
start = model.intercept_
slope = model.coef_[0]
```

`intercept_` is where the line starts: **9.78**. `coef_` is a list of slopes. We have only one clue, so we take the first one with `[0]`. Python counts from 0! The slope is **0.0498**.

```python
model.score(X, y)
```

The score says how closely the line follows the dots. 1.0 means every dot is exactly on the line. Ours is 0.978, very close, because our made-up data is neat.

We check the score on the same houses it studied, to keep things simple. In bigger projects, people hide some houses and test on those, like a surprise exam. Project 02 does that.

**Step 6: Save the brain**

```python
joblib.dump(model, FOLDER / "house_model.pkl")
```

`dump` means "put it in a file". Now we do not have to study again every time.

### `predict.py` (the guesser)

**Step 1: Bring in the tools.** One is new: `matplotlib.pyplot`, nickname `plt`. It draws graphs.

**Step 2: Wake up the brain**

```python
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
```

"If the brain file is not there, stop and tell the user what to do."

```python
model = joblib.load(MODEL_FILE)
data = pd.read_csv(FOLDER / "house_data.csv")
```

Open the brain. Open the 50 houses too, because we want to draw them.

**Step 3: Teach the computer to draw**

```python
def draw_graph(area, price):
    plt.figure(figsize=(9, 6))
```

`def` teaches a new trick called `draw_graph`. It needs two things: the size and the guessed price of your house. `figure` takes a new sheet of paper, 9 wide and 6 tall.

```python
    plt.scatter(data["area_sqft"], data["price_lakhs"],
                color="#257de0", label="Houses in the CSV")
```

`scatter` draws **dots**. The first box says how far right each dot goes (size). The second says how high (price). `#257de0` is a colour code for blue. `label` is the name in the small box in the corner.

```python
    ends = pd.DataFrame({"area_sqft": [500, 3500]})
    plt.plot(ends["area_sqft"], model.predict(ends),
             color="#f47230", linewidth=2, label="The line it learned")
```

`plot` draws a **line**. To draw a straight line you need only two points. So we ask the model for the price at 500 and at 3500, and join them. A `DataFrame` is a table; here we make a tiny one with two rows.

```python
    plt.scatter([area], [price], color="black", marker="*", s=300,
                zorder=3, label=f"Your house: {price:.2f} lakhs")
```

One more dot: your house. `marker="*"` makes it a star. `s=300` makes it big. `zorder=3` puts it on top.

```python
    plt.title("Bigger house, higher price")
    plt.xlabel("House size (square feet)")
    plt.ylabel("Price (lakhs)")
    plt.grid(alpha=0.3)
    plt.legend()
```

The title, the name of the bottom ruler, the name of the side ruler, faint grid lines, and the small box that explains the colours.

```python
    plt.savefig(FOLDER / "graph.png", dpi=120)
    plt.show()
    plt.close()
```

- `savefig` saves the picture as `graph.png`. `dpi=120` sets how sharp it is. Each new guess replaces the old picture.
- `show` opens a window with the graph. **The program waits until you close that window.**
- `close` throws the paper away, so the next graph starts clean.

**Step 4: Keep asking**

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
        area = float(text)
    except ValueError:
        print("Oops! Please type a number only, like 1500")
        continue
```

What you type is always **words**, even if you type `1500`. `float` turns it into a real number. If you typed `abc`, that fails, and Python would normally crash. `try` and `except` are a safety net: "Try this. If it breaks, do this instead." `continue` jumps back to the question.

```python
    if not 500 <= area <= 3500:
```

"If the number is **not** between 500 and 3500..." then say Oops and ask again. The computer never saw houses outside this range.

**Step 5: Guess**

```python
    house = pd.DataFrame({"area_sqft": [area]})
    price = model.predict(house)[0]
```

Make a tiny table with one house, because the model learned from a table. `predict` gives back a list of guesses. We asked about one house, so we take the first: `[0]`.

```python
    print(f">>> My guess:  (Rs {price * 100000:,.0f})")
```

The model thinks in lakhs. Times 100,000 gives rupees. `:,.0f` means "put commas in, and no numbers after the dot".

**Step 6: Draw**

```python
    draw_graph(area, price)
```

Now we use the trick we taught in Step 3.

---

## 6. How to read the graph

![Blue dots for houses, an orange line through them, and a black star for your house](example_graph.png)

- Each **blue dot** is one house from the CSV. Far right = big. High up = expensive.
- The **orange line** is the rule the computer learned.
- The **black star** is your house. It is always **on** the line, because the guess comes from the line.

The dots stay close to the line. That is how your eyes can tell that **a straight line is a good choice here**.

---

## 7. Check the maths yourself

For a house of 1500 square feet:

```
price = start + slope   × size
      = 9.78  + 0.04979 × 1500
      = 9.78  + 74.69
      = 84.47 lakhs ✅
```

The computer says Rs 8,446,751. One lakh is 100,000, so 84.47 lakhs is the same number. No magic, just one multiply and one add!

(`train.py` shows the slope rounded to 0.0498. Here we use one more digit, 0.04979, so the answer matches.)

---

## 8. Something went wrong?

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

## 9. Play and learn

1. Guess 1000, then 2000. The difference is about 50 lakhs. Why? (Hint: slope × 1000)
2. Add your own house to `house_data.csv`, save it, and run `train.py` again. Did the rule change?

**The whole project in one line:** `train.py` draws the best line through the houses, and `predict.py` reads the price from that line and draws it for you. Well done! 🎈
