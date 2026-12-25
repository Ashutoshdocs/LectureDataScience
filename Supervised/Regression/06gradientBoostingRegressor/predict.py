# ============================================================
# predict.py  -  THE GUESSER
# Asks YOU how far a house is from the city, guesses its price
# in TWO ways and draws 2 GRAPHS.
# Run train.py once before this:   python predict.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path

import joblib                                         # opens the saved brains
import matplotlib.pyplot as plt                       # draws graphs
import pandas as pd                                   # reads tables
from sklearn.metrics import mean_absolute_error       # measures the mistakes
from sklearn.model_selection import train_test_split  # study houses + exam houses

FOLDER = Path(__file__).resolve().parent
MODEL_FILE = FOLDER / "house_model.pkl"

# STEP 2: Check that the brains exist, then open them
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
brains = joblib.load(MODEL_FILE)
beginner = brains["beginner"]
expert = brains["expert"]

# Open the houses and split them exactly like train.py did
data = pd.read_csv(FOLDER / "house_data.csv")
X = data[["distance_km"]]
y = data["price_lakhs"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# STEP 3: How to draw ONE graph (we use it twice, in step 4)
def draw_one(box, name, model, color, distance):
    guesses = model.predict(X_test)                  # guess the hidden exam houses
    mistake = mean_absolute_error(y_test, guesses)   # average mistake
    score = model.score(X_test, y_test)              # 1.0 is perfect

    # Pale dots: the houses it studied
    box.scatter(X_train["distance_km"], y_train, color="#9dc8f7", s=20,
                label="Study houses")

    # Grey sticks: the MISTAKE for each exam house (real price to guessed price)
    box.vlines(X_test["distance_km"], y_test, guesses, color="#808080", label="Mistake")

    # Dark blue dots: the hidden exam houses
    box.scatter(X_test["distance_km"], y_test, color="#1757ac", s=35, zorder=2,
                label="Exam houses")

    # The line: the guess for every distance from 0.5 to 30 km
    road = pd.DataFrame({"distance_km": [step / 10 for step in range(5, 301)]})
    box.plot(road["distance_km"], model.predict(road), color=color,
             linewidth=2.5, label=name)

    # Black star: YOUR house
    price = model.predict(pd.DataFrame({"distance_km": [distance]}))[0]
    box.scatter([distance], [price], color="black", marker="*", s=300,
                zorder=3, label=f"Your house: {price:.2f} lakhs")

    box.set_title(f"{name}\nExam score: {score:.3f}   Average mistake: {mistake:.2f} lakhs")
    box.set_xlabel("Distance from the city centre (km)")
    box.set_ylabel("Price (lakhs)")
    box.grid(alpha=0.3)
    box.legend(loc="upper right")


# STEP 4: Draw the 2 graphs side by side
def draw_graphs(distance):
    # sharey=True gives both graphs the same price ruler, so it is a fair fight
    figure, (left, right) = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    draw_one(left, "Only 5 trees", beginner, "#f47230", distance)
    draw_one(right, "All 100 trees", expert, "#00b894", distance)
    left.set_ylim(0, 280)                         # leave room for the legend

    figure.tight_layout()                         # stop the words from overlapping
    figure.savefig(FOLDER / "graph.png", dpi=120) # save the picture
    print("Graph saved as graph.png. Close the graph window to continue.")
    plt.show()                                    # show it on the screen
    plt.close()                                   # throw the paper away


print("=== HOUSE PRICE GUESSER (GRADIENT BOOSTING) ===")

# STEP 5: Keep asking until the user types q
while True:
    text = input("\nHow far is the house from the city centre in km, 0.5 to 30 (or q to quit): ").strip()

    if text.lower() == "q":
        print("Bye bye!")
        break

    try:
        distance = float(text)           # turn the typed text into a number
    except ValueError:
        print("Oops! Please type a number only, like 12")
        continue                         # go back and ask again

    if not 0.5 <= distance <= 30:
        print("Oops! Please type a number from 0.5 to 30")
        continue

    # STEP 6: Guess the price in both ways
    house = pd.DataFrame({"distance_km": [distance]})   # a tiny table with one house
    beginner_price = beginner.predict(house)[0]
    expert_price = expert.predict(house)[0]
    print(f">>> Only 5 trees : {beginner_price:.2f} lakhs (Rs {beginner_price * 100000:,.0f})")
    print(f">>> All 100 trees: {expert_price:.2f} lakhs (Rs {expert_price * 100000:,.0f})   <- trust this one")

    # STEP 7: Watch the guess get better, tree by tree
    print(f"    Start (average price): {y_train.mean():.2f} lakhs")
    steps = list(expert.staged_predict(house))         # the guess after every tree
    for number in [1, 5, 20, 50, 100]:
        print(f"    After tree {number:>3}: {steps[number - 1][0]:.2f} lakhs")

    # STEP 8: Draw the 2 graphs
    draw_graphs(distance)
