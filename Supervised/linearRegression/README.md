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
| `predict.py` | 🔮 The guesser | Asks you a size and guesses the price |
| `README.md` | 🗺️ The map | This page |

Running `train.py` creates a fifth file, `house_model.pkl`. That is the computer's **saved brain** 🧠.

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 4. Let's run it!

**Step 1: Install Python** from https://www.python.org/downloads/. On Windows, tick **"Add Python to PATH"** before you click Install.

**Step 2: Unzip the folder.** On Windows, right-click the ZIP and choose **Extract All**. On Mac, double-click it.

**Step 3: Open a terminal in the folder.** A terminal is a window where you type orders to the computer.

- **Windows:** open the `simple_house_price` folder, click the address bar, type `cmd`, press **Enter**.
- **Mac:** open the **Terminal** app, type `cd ` (with a space after it), drag the folder in, press **Enter**.

**Step 4: Install the helpers.** You need the internet, and you do this only once.

```
python -m pip install pandas scikit-learn joblib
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
>>> My guess: 84.47 lakhs (Rs 8,446,751)
```

Try more sizes. Type `q` to stop. 🎉 **You just used machine learning!**

> **On Mac or Linux:** if `python` does not work, type `python3` instead.

---

## 5. The files, step by step

Lines starting with `#` in the code are notes for humans. The computer skips them.

### `house_data.csv`

```
area_sqft,price_lakhs
620,41.55
```

The first line has the column names. Each line after that is one house. This one is 620 square feet and costs 41.55 lakhs (1 lakh = 100,000 rupees).

### `train.py`

| Step | Code | In baby words |
|---|---|---|
| 1 | `import pandas as pd` | Take the tools out of the toy box |
| 2 | `pd.read_csv(...)` | Open the book of houses |
| 3 | `X = data[["area_sqft"]]` | X is the clue: size |
| 3 | `y = data["price_lakhs"]` | y is the answer: price |
| 4 | `model = LinearRegression()` | Make an empty brain |
| 4 | `model.fit(X, y)` | **Study!** Find the best line |
| 5 | `model.intercept_`, `model.coef_` | Read the start and the slope |
| 6 | `joblib.dump(...)` | Save the brain in a file |

**What is the score?** It says how closely the line follows the dots. 1.0 means every dot is exactly on the line. Ours is 0.978, which is very close because our made-up data is neat.

We check the score on the same houses it studied, to keep things simple. In bigger projects, people hide some houses and test on those, like a surprise exam.

### `predict.py`

| Step | Code | In baby words |
|---|---|---|
| 1 | `import joblib` | Take out the tools |
| 2 | `joblib.load(...)` | Wake up the saved brain |
| 3 | `input(...)` | Ask you a question and wait |
| 3 | `float(text)` | Turn your typing into a number |
| 4 | `model.predict(house)` | Guess the price! |

If you type `abc`, it says "Oops!" and asks again. It only accepts 500 to 3500 because it never saw houses outside that range.

---

## 6. Check the maths yourself

For a house of 1500 square feet:

```
price = start + slope   × size
      = 9.78  + 0.04979 × 1500
      = 9.78  + 74.69
      = 84.47 lakhs ✅
```

The same as the computer's guess. No magic, just one multiply and one add!

(`train.py` shows the slope rounded to 0.0498. Here we use one more digit, 0.04979, so the answer matches.)

---

## 7. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named ...` | Do Step 4 again. |
| `can't open file 'train.py'` | Wrong folder. Do Step 3 again. |
| `I have not learned yet!` | Run `python train.py` first. |

---

## 8. Play and learn

1. Guess 1000, then 2000. The difference is about 50 lakhs. Why? (Hint: slope × 1000)
2. Add your own house to `house_data.csv`, save it, and run `train.py` again. Did the rule change?

**The whole project in one line:** `train.py` draws the best line through the houses, and `predict.py` reads the price from that line. Well done! 🎈
