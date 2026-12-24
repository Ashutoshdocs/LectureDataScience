# ============================================================
# predict.py  -  THE GUESSER
# This file asks YOU about a house, then guesses its price
# and draws a GRAPH.
# Run train.py once before this:   python predict.py
# ============================================================

# ---------- STEP 1: Bring in our tools ----------
from pathlib import Path

import joblib                      # opens the saved model
import matplotlib.pyplot as plt    # draws graphs
import pandas as pd                # reads tables

FOLDER = Path(__file__).resolve().parent
MODEL_FILE = FOLDER / "house_model.pkl"

# ---------- STEP 2: The questions we will ask ----------
# Each line: column name, question, smallest allowed, biggest allowed
# The limits match the houses in house_data.csv.
QUESTIONS = [
    ("area_sqft",   "Size of the house in square feet", 500, 3500),
    ("bedrooms",    "How many bedrooms",                1,   5),
    ("bathrooms",   "How many bathrooms",               1,   4),
    ("age_years",   "How old is the house in years",    0,   30),
    ("distance_km", "Distance from city centre in km",  1,   25),
]
WHOLE_NUMBERS = ["bedrooms", "bathrooms"]   # nobody has 2.5 bedrooms here


# ---------- STEP 3: Ask one question until the answer is OK ----------
def ask_number(name, question, smallest, biggest):
    while True:   # keep asking again and again until we "return"
        text = input(f"{question} ({smallest} to {biggest}): ")
        try:
            number = float(text)          # turn typed text into a number
        except ValueError:
            print("  Oops! Please type a number only, like 3")
            continue
        if not smallest <= number <= biggest:
            print(f"  Oops! Please type a number from {smallest} to {biggest}")
            continue
        if name in WHOLE_NUMBERS and number != int(number):
            print("  Oops! Please type a whole number, like 2")
            continue
        return number                     # good answer, stop asking


# ---------- STEP 4: Draw the graph ----------
def draw_graph(model, data, house, price):
    # One sheet of paper with 6 small graphs: 2 rows, 3 in each row
    figure, boxes = plt.subplots(2, 3, figsize=(14, 8))
    boxes = boxes.flatten()               # put the 6 graphs in one simple list

    # Graphs 1 to 5: one graph for each clue
    for box, (name, question, smallest, biggest) in zip(boxes, QUESTIONS):
        box.scatter(data[name], data["price_lakhs"],
                    color="#257de0", s=15, alpha=0.6)            # all the houses
        box.scatter([house[name]], [price],
                    color="black", marker="*", s=250, zorder=3)  # YOUR house
        box.set_title(f"{name} and price")
        box.set_xlabel(name)
        if name in WHOLE_NUMBERS:
            box.set_xticks(range(smallest, biggest + 1))         # show 1, 2, 3...
        box.set_ylabel("Price (lakhs)")
        box.grid(alpha=0.3)

    # Graph 6: real price against guessed price
    last = boxes[5]
    clues = [question[0] for question in QUESTIONS]
    guesses = model.predict(data[clues])
    last.scatter(data["price_lakhs"], guesses, color="#257de0", s=15, alpha=0.6)
    low, high = data["price_lakhs"].min(), data["price_lakhs"].max()
    last.plot([low, high], [low, high], color="#f47230", linewidth=2,
              label="Perfect guess line")
    last.set_title("How good are the guesses?")
    last.set_xlabel("Real price (lakhs)")
    last.set_ylabel("Guessed price (lakhs)")
    last.grid(alpha=0.3)
    last.legend()

    figure.suptitle(f"Blue dots = houses in the CSV.  Black star = your house: {price:.2f} lakhs")
    figure.tight_layout()                            # stop the words from overlapping
    figure.savefig(FOLDER / "graph.png", dpi=120)    # save the picture
    print("Graph saved as graph.png. Close the graph window to continue.")
    plt.show()                                       # show it on the screen
    plt.close()                                      # throw the paper away


# ---------- STEP 5: The main program ----------
def main():
    if not MODEL_FILE.exists():
        print("I have not learned yet! Please run this first:  python train.py")
        return

    model = joblib.load(MODEL_FILE)       # wake up the saved brain
    data = pd.read_csv(FOLDER / "house_data.csv")   # the 200 houses, for the graph

    print("=" * 45)
    print("       HOUSE PRICE GUESSER")
    print("=" * 45)

    while True:
        print("\nTell me about the house:\n")
        house = {}
        for name, question, smallest, biggest in QUESTIONS:
            house[name] = ask_number(name, question, smallest, biggest)

        # Put the answers in a one-row table, then ask the model to guess
        table = pd.DataFrame([house])
        price = model.predict(table)[0]

        if price <= 0:
            print("\n>>> This house is too unusual for me to guess.")
        else:
            print(f"\n>>> My guess: {price:.2f} lakhs (Rs {price * 100000:,.0f})")
            draw_graph(model, data, house, price)

        again = input("\nTry another house? (yes/no): ").strip().lower()
        if again not in ("y", "yes"):
            print("Bye bye!")
            break


# ---------- STEP 6: Start! ----------
if __name__ == "__main__":
    main()
