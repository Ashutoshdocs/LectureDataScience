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
| `predict.py` | 🔮 The guesser | Asks you about a house, guesses its price and draws graphs |
| `example_graph.png` | 🖼️ A photo | The graphs shown on this page |
| `README.md` | 🗺️ The map | The page you are reading now |

When you run `train.py`, a new file appears: `house_model.pkl`. That is the computer's **saved brain** 🧠. You cannot read it by opening it, and that is normal.

When you run `predict.py`, another file appears: `graph.png`, a picture of your latest guess.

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

- **Windows:** open the `02multipleLinearRegression` folder, click the address bar at the top, type `cmd`, press **Enter**.
- **Mac:** open the **Terminal** app, type `cd ` (with a space after it), drag the folder into the window, press **Enter**.

### Step 4: Install the helpers

Type this and press **Enter**. You need the internet, and you only do it once.

```
python -m pip install pandas scikit-learn joblib matplotlib
```

| Helper | Its job |
|---|---|
| `pandas` | Reads tables |
| `scikit-learn` | Knows how to do linear regression |
| `joblib` | Saves and opens the brain |
| `matplotlib` | Draws the graphs |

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
Graph saved as graph.png. Close the graph window to continue.

Try another house? (yes/no):
```

A window with 6 small graphs opens. Look at it, then **close it** to continue.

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

## 6. File 2: `train.py`, explained slowly

Open the file beside this page and follow along.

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

**Step 1: Bring in the tools**

```python
from pathlib import Path
import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
```

| Tool | Its job |
|---|---|
| `Path` | Finds files on your computer |
| `joblib` | Saves the brain |
| `pandas` (nickname `pd`) | Reads tables |
| `LinearRegression` | Learns the rule |
| `mean_absolute_error`, `r2_score` | Mark the exam |
| `train_test_split` | Hides some houses for the exam |

```python
FOLDER = Path(__file__).resolve().parent
```

"Remember which folder I am in", so Python can find the CSV next to this file.

**Step 2: Open the book**

```python
data = pd.read_csv(FOLDER / "house_data.csv")
print("STEP 2: I opened the data. Number of houses:", len(data))
print(data.head())
```

Read the table into a box called `data`. `len` counts the houses. `head` shows only the first 5, so your screen does not fill up.

**Step 3: Separate clues and answer**

```python
FEATURES = ["area_sqft", "bedrooms", "bathrooms", "age_years", "distance_km"]
X = data[FEATURES]
y = data["price_lakhs"]
```

`FEATURES` is a list of the five clue names. `X` holds the clues. `y` holds the answers. Like a question paper and its answer sheet.

**This is what makes it "multiple" regression: five clues instead of one.**

**Step 4: Keep some houses for the exam**

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

One line fills **four** boxes:

| Box | What is inside |
|---|---|
| `X_train` | Clues of 160 houses, for studying |
| `y_train` | Prices of those 160 houses |
| `X_test` | Clues of 40 hidden houses, for the exam |
| `y_test` | Prices of those 40 houses |

`test_size=0.2` hides 20%. `random_state=42` shuffles the same way each time, so you get the same results as this page. The 42 is not special; any number works.

Why hide some? If a teacher puts the exact homework questions in the exam, a child can just **memorise** them. New questions show whether the child really **understood**.

**Step 5: Learn!**

```python
model = LinearRegression()
model.fit(X_train, y_train)
```

The first line makes an empty brain. The second line, `fit`, means **"study!"** The computer finds the numbers that make the total mistake as small as possible. (It squares each mistake first, so big mistakes hurt much more than small ones.)

**Step 6: The exam**

```python
guesses = model.predict(X_test)
average_mistake = mean_absolute_error(y_test, guesses)
score = r2_score(y_test, guesses)
```

The model guesses the 40 hidden houses. We give it the clues but **not** the prices. Then we compare.

- **Average mistake: 4.25 lakhs.** Its guesses are wrong by about 4.25 lakhs on average. Smaller is better.
- **R2 score: 0.989.** Like a school mark where 1.0 is perfect. Ours is very high because our made-up data is neat. Real houses are messier, so real scores are usually lower.

**Step 7: Look inside the brain**

```python
for name, number in zip(FEATURES, model.coef_):
    print(f"  {name:<12} : {number:+.4f} lakhs for each 1 extra")
```

`for` means "do this once for each thing in the list". `zip` walks through two lists together, like a zipper: first name with first number, second name with second number. `:<12` leaves space so the lines match up. `:+.4f` shows a plus or minus sign.

| Clue | Number learned | In plain words |
|---|---|---|
| Starting price (`intercept_`) | 25.20 | Every guess begins here |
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

`dump` means "put it in a file". Now we do not need to teach it again every time.

---

## 7. File 3: `predict.py`, explained slowly

**Step 1: Bring in the tools.** One is new: `matplotlib.pyplot`, nickname `plt`. It draws graphs.

**Step 2: The list of questions**

```python
    ("area_sqft",   "Size of the house in square feet", 500, 3500),
```

Each question has four parts: the column name, the words to show you, the smallest allowed answer and the biggest. The model only saw houses in this range, so it should not guess about a palace of 99,999 square feet.

**Step 3: Ask until the answer is good**

```python
def ask_number(name, question, smallest, biggest):
    while True:
        text = input(f"{question} ({smallest} to {biggest}): ")
```

`def` teaches a new trick called `ask_number`. We need it five times, so we write it once. `while True` means "do this again and again". `input` waits for you to type.

```python
        try:
            number = float(text)
        except ValueError:
            print("  Oops! Please type a number only, like 3")
            continue
```

What you type is always **words**. `float` turns it into a real number. If you typed `abc`, that fails. `try` and `except` are a safety net: "Try this. If it breaks, do this instead." `continue` jumps back to the question.

```python
        if not smallest <= number <= biggest:
        if name in WHOLE_NUMBERS and number != int(number):
        return number
```

Is it too small or too big? Is it 2.5 bedrooms? Then say Oops and ask again. (`int` chops off everything after the dot, so 2.5 becomes 2, and 2.5 is not equal to 2.) If all is well, `return` hands the number back and stops asking.

**Step 4: Teach the computer to draw**

```python
    figure, boxes = plt.subplots(2, 3, figsize=(14, 8))
    boxes = boxes.flatten()
```

`subplots(2, 3)` folds one sheet of paper into **6 boxes**: 2 rows with 3 in each. `flatten` puts the 6 boxes in one simple line, so we can visit them one by one.

```python
    for box, (name, question, smallest, biggest) in zip(boxes, QUESTIONS):
        box.scatter(data[name], data["price_lakhs"],
                    color="#257de0", s=15, alpha=0.6)
```

Visit each clue and give it its own box. `scatter` draws **dots**: how far right is the clue, how high is the price. `#257de0` is a colour code for blue, `s` is the dot size, and `alpha=0.6` makes the dots a little see-through.

There are 6 boxes but only 5 clues. `zip` stops when the shorter list ends, so the last box stays empty for now.

```python
        box.scatter([house[name]], [price],
                    color="black", marker="*", s=250, zorder=3)
```

Your house, as a big black star. `zorder=3` puts it on top.

```python
    last = boxes[5]
    guesses = model.predict(data[clues])
    last.scatter(data["price_lakhs"], guesses, color="#257de0", s=15, alpha=0.6)
    last.plot([low, high], [low, high], color="#f47230", linewidth=2,
```

The sixth box is number 5, because Python counts from 0. We guess all 200 houses and draw **real price against guessed price**. `plot` draws the orange line where the guess equals the real price.

```python
    figure.savefig(FOLDER / "graph.png", dpi=120)
    plt.show()
    plt.close()
```

- `savefig` saves the picture as `graph.png`. Each new guess replaces the old picture.
- `show` opens the window. **The program waits until you close it.**
- `close` throws the paper away, so the next graph starts clean.

**Step 5: The main program**

```python
    model = joblib.load(MODEL_FILE)
```

Wake up the saved brain.

```python
        house = {}
        for name, question, smallest, biggest in QUESTIONS:
            house[name] = ask_number(name, question, smallest, biggest)
```

`{}` is an empty **dictionary**: a box with labelled drawers. We ask each question and put the answer in the drawer with its name.

```python
        table = pd.DataFrame([house])
        price = model.predict(table)[0]
```

Turn your answers into a table with one row, then guess. `predict` gives back a list, and `[0]` takes the first one.

**Step 6: Start!**

```python
if __name__ == "__main__":
    main()
```

"If someone runs this file, start the main program."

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


## 8. How to read the graphs

![Six small graphs: five clues against price, and real price against guessed price](example_graph.png)

**Graphs 1 to 5: one for each clue.** Blue dots are the 200 houses. The black star is yours.

- **area_sqft:** the dots climb clearly. Size matters a lot!
- **bedrooms, bathrooms:** the dots climb too. They stand in columns because nobody has 2.5 bedrooms.
- **age_years, distance_km:** the dots look like a messy cloud. These clues do matter, but size matters so much more that it hides them.

**So why not use only one clue?** Because each clue alone leaves the dots spread out. The model uses all five **together**.

**Graph 6: how good are the guesses?** Each dot is one house. If a dot is **on the orange line**, the guess was perfect. Far from the line means a big mistake. Our dots hug the line, so the model is good. (This graph shows all 200 houses, including the 160 it studied. The fair exam is in `train.py`, Step 6.)

**Why is there no single line, like in project 01?** One clue and one price fit on flat paper. Five clues and one price would need paper with six directions, and nobody can draw that!

---

## 9. Something went wrong?

| What you see | What to do |
|---|---|
| `python is not recognized` or `command not found` | Try `python3` or `py`. If that fails, install Python again and tick "Add Python to PATH". |
| `No module named pandas` (or `sklearn`, `joblib`) | Do Step 4 of section 4 again. |
| `can't open file 'train.py'` | Your terminal is in the wrong folder. Do Step 3 of section 4 again. |
| `No module named matplotlib` | This is the drawing tool. Do the "install the helpers" step again. |
| The program looks stuck after a guess | It is waiting for you. Close the graph window. |
| No graph window opens | Open `graph.png` in the project folder. The picture is saved there too. |
| `I have not learned yet!` | Run `python train.py` first. |
| `No such file ... house_data.csv` | Keep all the files together in one folder. |

---

## 10. Play and learn

1. Guess a house, then change **only** the distance. What happens to the price?
2. Guess the same house at 0 years old and at 30 years old. How big is the difference?
3. Add your own house as a new line in `house_data.csv`, save it, and run `train.py` again. Did the numbers change?

**Remember:** if you change the CSV, run `train.py` again. Otherwise the brain only remembers the old houses.

---

## 11. Words you learned

| Word | Baby meaning |
|---|---|
| **Data** | The examples |
| **Feature** | A clue, like the number of bedrooms |
| **Target** | The answer we want, here the price |
| **Model** | The computer's brain |
| **Training** | Studying the examples |
| **Prediction** | A guess for something new |
| **Linear regression** | Finding the best straight-line rule |
| **Multiple** | More than one clue. We use five. |

**The whole project in one line:** the CSV is the book, `train.py` studies it, and `predict.py` answers your questions. Well done! 🎈
