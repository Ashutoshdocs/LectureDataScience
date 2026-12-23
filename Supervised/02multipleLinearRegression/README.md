# 🏠 House Price Guesser

**Teach your computer to guess the price of a house. No experience needed.**

If you have never written code, you are in the right place. Go slowly, from top to bottom.

---

## 1. What are we making?

Imagine a child who has seen 200 houses. For each house, someone told the child the size, the number of rooms and the price.

Now you show the child a **new** house. The child thinks: *"Big house, 3 bedrooms, near the city... about 97 lakhs!"*

Our computer is that child:

1. It **looks** at many houses with known prices.
2. It **learns** the pattern.
3. It **guesses** the price of a new house.

This is called **machine learning**: the computer learns from examples.

---

## 2. What is in the folder?

| File | Think of it as | What it does |
|---|---|---|
| `house_data.csv` | 📖 The story book | Holds 200 example houses with prices |
| `train.py` | 👩‍🏫 The teacher | Reads the book and teaches the computer |
| `predict.py` | 🔮 The guesser | Asks you about a house and guesses its price |
| `README.md` | 🗺️ The map | The page you are reading now |

When you run `train.py`, a **fifth** file appears: `house_model.pkl`. That is the computer's **saved brain** 🧠. You cannot read it by opening it, and that is normal.

```
house_data.csv  -->  train.py  -->  house_model.pkl  -->  predict.py  -->  price!
   (book)           (teacher)          (brain)           (guesser)
```

> **Note:** The houses are made up for learning. Do not use this to buy or sell a real house.

---

## 3. What is Linear Regression?

It is a big name for a small idea: **drawing the best straight line through dots.**

Say an ice cream shop has these prices:

| Scoops | Price |
|---|---|
| 1 | 20 |
| 2 | 30 |
| 3 | 40 |

What do 4 scoops cost? You probably said **50**. You just did linear regression!

You noticed two things:

- There is a **starting price** of 10 (for the cone).
- Each scoop **adds** 10.

So: `price = 10 + 10 × scoops`

Houses work the same way, but with five clues instead of one:

```
price = starting price
      + (a number × area)
      + (a number × bedrooms)
      + (a number × bathrooms)
      + (a number × age)
      + (a number × distance)
```

The computer's only job is to **find the best numbers**. Finding them is called **training**.

---

## 4. Let's run it!

### Step 1: Install Python

Python is the language these files are written in.

1. Go to **https://www.python.org/downloads/**
2. Download it and open the installer.
3. **Windows:** tick the box that says **"Add Python to PATH"** before you click Install.

### Step 2: Unzip the folder

Right-click the ZIP file and choose **Extract All** (Windows), or double-click it (Mac). Do not run the files from inside the ZIP.

### Step 3: Open a terminal in the folder

A terminal is a window where you type orders to the computer.

- **Windows:** open the `house_price_project` folder, click the address bar at the top, type `cmd`, press **Enter**.
- **Mac:** open the **Terminal** app, type `cd ` (with a space after it), drag the folder into the window, press **Enter**.

### Step 4: Install the helpers

Type this and press **Enter**. You need the internet, and you only do it once.

```
python -m pip install pandas scikit-learn joblib
```

| Helper | Its job |
|---|---|
| `pandas` | Reads tables |
| `scikit-learn` | Knows how to do linear regression |
| `joblib` | Saves and opens the brain |

> **On Mac or Linux:** if `python` does not work, type `python3` instead, everywhere in this guide.

### Step 5: Teach the computer

```
python train.py
```

It ends with something like this:

```
STEP 6: Exam results
  Average mistake : 4.25 lakhs
  R2 score        : 0.989   (1.0 is perfect)
...
STEP 8: Saved the model as house_model.pkl
```

### Step 6: Ask for a guess

```
python predict.py
```

The computer asks five questions. Type a number and press **Enter** after each one:

```
Size of the house in square feet (500 to 3500): 1500
How many bedrooms (1 to 5): 3
How many bathrooms (1 to 4): 2
How old is the house in years (0 to 30): 5
Distance from city centre in km (1 to 25): 8

>>> My guess: 97.12 lakhs (Rs 9,711,605)

Try another house? (yes/no):
```

Type `yes` to try another house, or `no` to stop.

🎉 **You just used machine learning!**

---

## 5. File 1: `house_data.csv`

CSV means **Comma Separated Values**. It is a plain table, with commas between the boxes. You can open it in Excel.

```
area_sqft,bedrooms,bathrooms,age_years,distance_km,price_lakhs
3340,3,2,9,12.4,160.8
```

The first line has the **column names**. Every line after it is **one house**.

| Column | Meaning | First house |
|---|---|---|
| `area_sqft` | Size in square feet | 3340 |
| `bedrooms` | Number of bedrooms | 3 |
| `bathrooms` | Number of bathrooms | 2 |
| `age_years` | How old it is | 9 |
| `distance_km` | Distance from the city centre | 12.4 |
| `price_lakhs` | Price (1 lakh = 100,000 rupees) | 160.8 |

The first five columns are **clues**. The last one is the **answer**.

---

## 6. File 2: `train.py`, step by step

Open the file beside this page. Any line starting with `#` is a **comment**: a note for humans that the computer skips.

**Step 1: Bring in the tools**

```python
import pandas as pd
```

Like taking crayons out of the box before drawing. `as pd` is a short nickname.

**Step 2: Open the book**

```python
data = pd.read_csv(FOLDER / "house_data.csv")
```

Read the CSV and keep it in a box called `data`. `FOLDER` means "the folder this file is in".

**Step 3: Separate clues and answer**

```python
X = data[FEATURES]
y = data["price_lakhs"]
```

`X` holds the clues. `y` holds the answers. Like a question paper and its answer sheet.

**Step 4: Keep some houses for the exam**

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

- **160 houses** are for studying.
- **40 houses** are hidden for the exam.

Why hide some? If a teacher puts the exact homework questions in the exam, a child can just **memorise** them. New questions show whether the child really **understood**.

**Step 5: Learn!**

```python
model = LinearRegression()
model.fit(X_train, y_train)
```

The first line makes an empty brain. The second line, `fit`, means **"study!"** All the learning happens in this one line.

**Step 6: The exam**

```python
guesses = model.predict(X_test)
```

The model guesses the 40 hidden houses, and we compare with the real prices.

- **Average mistake: 4.25 lakhs.** Its guesses are wrong by about 4.25 lakhs on average. Smaller is better.
- **R2 score: 0.989.** This is like a school mark where 1.0 is perfect. Ours is very high because our made-up data is neat. Real houses are messier, so real scores are usually lower.

**Step 7: Look inside the brain**

| Clue | Number learned | In plain words |
|---|---|---|
| Starting price | 25.20 | Every guess begins here |
| `area_sqft` | +0.0390 | Each extra square foot adds 0.039 lakhs |
| `bedrooms` | +5.7496 | Each extra bedroom adds about 5.75 lakhs |
| `bathrooms` | +4.1498 | Each extra bathroom adds about 4.15 lakhs |
| `age_years` | −0.6164 | Each year older takes away about 0.62 lakhs |
| `distance_km` | −1.1374 | Each km further away takes away about 1.14 lakhs |

**Plus** pushes the price up. **Minus** pulls it down. Each line means "if everything else stays the same".

**Step 8: Save the brain**

```python
joblib.dump(model, FOLDER / "house_model.pkl")
```

Now we do not need to teach it again every time.

---

## 7. File 3: `predict.py`, step by step

**Step 1: Bring in the tools**, and remember where the brain is saved.

**Step 2: The list of questions.** Each has a smallest and biggest allowed answer. The model only saw houses in this range, so it should not guess about a palace of 99,999 square feet.

**Step 3: Ask until the answer is good**

```python
text = input("...")
number = float(text)
```

`input` waits for you to type. `float` turns your typing into a number. If you type `abc`, it says "Oops!" and asks again. It does not crash.

**Step 4: Guess**

```python
model = joblib.load(MODEL_FILE)
price = model.predict(table)[0]
```

Open the brain, hand it your house, get the price. The `[0]` means "give me the first answer". Python starts counting from 0.

### Let's check its maths by hand

For our house (1500 sq ft, 3 bedrooms, 2 bathrooms, 5 years old, 8 km away):

| Part | Sum | Result |
|---|---|---|
| Starting price | | 25.20 |
| Area | 0.03904 × 1500 | +58.55 |
| Bedrooms | 5.7496 × 3 | +17.25 |
| Bathrooms | 4.1498 × 2 | +8.30 |
| Age | −0.6164 × 5 | −3.08 |
| Distance | −1.1374 × 8 | −9.10 |
| **Total** | | **97.12 lakhs** ✅ |

The same as the computer's guess! No magic, just multiplying and adding.

---

## 8. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named pandas` (or `sklearn`, `joblib`) | Do Step 4 of section 4 again. |
| `can't open file 'train.py'` | Your terminal is in the wrong folder. Do Step 3 of section 4 again. |
| `I have not learned yet!` | Run `python train.py` first. |
| `No such file ... house_data.csv` | Keep all the files together in one folder. |

---

## 9. Play and learn

1. Guess a house, then change **only** the distance. What happens to the price?
2. Guess the same house at 0 years old and at 30 years old. How big is the difference?
3. Add your own house as a new line in `house_data.csv`, save it, and run `train.py` again. Did the numbers change?

**Remember:** if you change the CSV, run `train.py` again. Otherwise the brain only remembers the old houses.

---

## 10. Words you learned

| Word | Baby meaning |
|---|---|
| **Data** | The examples |
| **Feature** | A clue, like the number of bedrooms |
| **Target** | The answer we want, here the price |
| **Model** | The computer's brain |
| **Training** | Studying the examples |
| **Prediction** | A guess for something new |
| **Linear regression** | Finding the best straight-line rule |

**The whole project in one line:** the CSV is the book, `train.py` studies it, and `predict.py` answers your questions. Well done! 🎈
