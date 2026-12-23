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
| `predict.py` | 🔮 The guesser | Asks you an age and guesses the price |
| `README.md` | 🗺️ The map | This page |

Running `train.py` creates a fifth file, `house_model.pkl`. That is the computer's **saved brain** 🧠.

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 4. Let's run it!

**Step 1: Install Python** from https://www.python.org/downloads/. On Windows, tick **"Add Python to PATH"** before you click Install.

**Step 2: Unzip the folder.** On Windows, right-click the ZIP and choose **Extract All**. On Mac, double-click it.

**Step 3: Open a terminal in the folder.** A terminal is a window where you type orders to the computer.

- **Windows:** open the `polynomial_house_price` folder, click the address bar, type `cmd`, press **Enter**.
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
How old is the house in years, 0 to 100 (or q to quit): 20
>>> My guess: 80.12 lakhs (Rs 8,011,740)
```

Try more ages. Type `q` to stop. 🎉 **You just used polynomial regression!**

> **On Mac or Linux:** if `python` does not work, type `python3` instead.

---

## 5. The files, step by step

Lines starting with `#` in the code are notes for humans. The computer skips them.

### `house_data.csv`

```
age_years,price_lakhs
46,52.09
```

The first line has the column names. Each line after that is one house. This one is 46 years old and costs 52.09 lakhs (1 lakh = 100,000 rupees).

### `train.py`

| Step | Code | In baby words |
|---|---|---|
| 1 | `import pandas as pd` | Take the tools out of the toy box |
| 2 | `pd.read_csv(...)` | Open the book of houses |
| 3 | `X = ...`, `y = ...` | X is the clue (age), y is the answer (price) |
| 4 | `line.fit(X, y)` | Try the stiff ruler first |
| 5 | `PolynomialFeatures(degree=2)` | Make the extra clue, age × age |
| 5 | `make_pipeline(...)` | Join two jobs: make the clue, then learn |
| 5 | `model.fit(X, y)` | **Study!** Find the best curve |
| 6 | `intercept_`, `coef_` | Read the numbers it learned |
| 7 | `joblib.dump(...)` | Save the brain in a file |

**What is `include_bias=False`?** It means "do not add an extra column of 1s". The learner already finds the starting price by itself.

**What is the score?** It says how closely the line or curve follows the houses. 1.0 is perfect.

We check the score on the same houses it studied, to keep things simple. In bigger projects, people hide some houses and test on those, like a surprise exam.

### `predict.py`

| Step | Code | In baby words |
|---|---|---|
| 1 | `import joblib` | Take out the tools |
| 2 | `joblib.load(...)` | Wake up the saved brain |
| 3 | `input(...)` | Ask you a question and wait |
| 3 | `float(text)` | Turn your typing into a number |
| 4 | `model.predict(house)` | Guess the price! |

You only type the age. The brain makes age × age by itself.

If you type `abc`, it says "Oops!" and asks again. It only accepts 0 to 100 because it never saw older houses. Outside that range the curve keeps shooting up, and the guesses become silly.

---

## 6. Check the maths yourself

For a house that is 20 years old:

| Part | Sum | Result |
|---|---|---|
| Start | | 121.34 |
| Age | −2.4711 × 20 | −49.42 |
| Age × age | 0.0205 × 20 × 20 | +8.20 |
| **Total** | | **80.12 lakhs** ✅ |

The same as the computer's guess. No magic!

- The **minus** number pulls the price down as the house gets older.
- The **plus** number is tiny, but age × age becomes huge, so in the end it wins and pushes the price back up.

---

## 7. Be careful: too bendy is bad!

If you set the degree very high, like 15, the curve wiggles like a snake to touch every dot. It **memorises** the houses instead of understanding them, and then guesses badly for new ones. This is called **overfitting**.

**Rule:** use the smallest degree that does a good job.

---

## 8. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named ...` | Do Step 4 again. |
| `can't open file 'train.py'` | Wrong folder. Do Step 3 again. |
| `I have not learned yet!` | Run `python train.py` first. |

---

## 9. Play and learn

1. Guess ages 0, 20, 60 and 100. Watch the price go down, then up.
2. Find the cheapest age. (Hint: it is close to 60.)
3. In `train.py`, change `degree=2` to `degree=1` and run it. The curve score drops to the straight line score! After the scores, you will see an error, because the rule now has only one number. That is fine. Change it back to 2 and run it again.

**The whole project in one line:** `train.py` bends a ruler to fit the houses, and `predict.py` reads the price from that curve. Well done! 🎈
