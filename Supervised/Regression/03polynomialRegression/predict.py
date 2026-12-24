# ============================================================
# predict.py  -  THE GUESSER
# Asks YOU for the age of a house, then guesses its price
# in TWO ways (straight line and curve) and draws 2 GRAPHS.
# Run train.py once before this:   python predict.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path

import joblib                                         # opens the saved brain
import matplotlib.pyplot as plt                       # draws graphs
import pandas as pd                                   # reads tables
from sklearn.linear_model import LinearRegression     # for the straight line
from sklearn.metrics import mean_absolute_error       # measures the mistakes

FOLDER = Path(__file__).resolve().parent
MODEL_FILE = FOLDER / "house_model.pkl"

# STEP 2: Check that the brain exists, then open it
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
curve = joblib.load(MODEL_FILE)          # the CURVE (polynomial), from train.py

# STEP 3: Also learn a STRAIGHT LINE, so we can compare the two
data = pd.read_csv(FOLDER / "house_data.csv")
X = data[["age_years"]]
y = data["price_lakhs"]
line = LinearRegression()
line.fit(X, y)


# STEP 4: How to draw ONE graph (we use it twice, in step 5)
def draw_one(box, name, model, color, age):
    guesses = model.predict(X)                       # guess all 60 houses
    mistake = mean_absolute_error(y, guesses)        # average mistake
    score = model.score(X, y)                        # 1.0 is perfect

    # Grey sticks: the MISTAKE for each house (real price to guessed price)
    box.vlines(data["age_years"], y, guesses, color="#b0b0b0", label="Mistake")

    # Blue dots: the real houses
    box.scatter(data["age_years"], y, color="#257de0", zorder=2, label="Real houses")

    # The line or curve: the model's guess for every age from 0 to 100
    ages = pd.DataFrame({"age_years": range(0, 101)})
    box.plot(ages["age_years"], model.predict(ages), color=color,
             linewidth=3, label=name)

    # Black star: YOUR house
    price = model.predict(pd.DataFrame({"age_years": [age]}))[0]
    box.scatter([age], [price], color="black", marker="*", s=300,
                zorder=3, label=f"Your house: {price:.2f} lakhs")

    box.set_title(f"{name}\nScore: {score:.3f}   Average mistake: {mistake:.2f} lakhs")
    box.set_xlabel("Age of the house (years)")
    box.set_ylabel("Price (lakhs)")
    box.grid(alpha=0.3)
    box.legend(loc="upper center")


# STEP 5: Draw the 2 graphs side by side
def draw_graphs(age):
    # sharey=True gives both graphs the same price ruler, so it is a fair fight
    figure, (left, right) = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    draw_one(left, "Straight line (linear)", line, "#f47230", age)
    draw_one(right, "Curve (polynomial)", curve, "#00b894", age)
    left.set_ylim(0, 160)                         # leave room for the legend

    figure.tight_layout()                         # stop the words from overlapping
    figure.savefig(FOLDER / "graph.png", dpi=120) # save the picture
    print("Graph saved as graph.png. Close the graph window to continue.")
    plt.show()                                    # show it on the screen
    plt.close()                                   # throw the paper away

print("=== HOUSE PRICE GUESSER (LINE vs CURVE) ===")

# STEP 6: Keep asking until the user types q
while True:
    text = input("\nHow old is the house in years, 0 to 100 (or q to quit): ").strip()

    if text.lower() == "q":
        print("Bye bye!")
        break

    try:
        age = float(text)                # turn the typed text into a number
    except ValueError:
        print("Oops! Please type a number only, like 20")
        continue                         # go back and ask again

    if not 0 <= age <= 100:
        print("Oops! Please type a number from 0 to 100")
        continue

    # STEP 7: Guess the price in both ways
    house = pd.DataFrame({"age_years": [age]})    # a tiny table with one house
    line_price = line.predict(house)[0]
    curve_price = curve.predict(house)[0]         # it makes "age x age" by itself
    print(f">>> Straight line guess: {line_price:.2f} lakhs (Rs {line_price * 100000:,.0f})")
    print(f">>> Curve guess:         {curve_price:.2f} lakhs (Rs {curve_price * 100000:,.0f})   <- trust this one")
    print(f"    They disagree by {abs(curve_price - line_price):.2f} lakhs")

    # STEP 8: Draw the 2 graphs
    draw_graphs(age)
