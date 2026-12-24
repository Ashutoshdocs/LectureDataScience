# ============================================================
# predict.py  -  THE GUESSER
# Asks YOU for the size of a house, then guesses its price
# and draws a GRAPH.
# Run train.py once before this:   python predict.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path

import joblib                      # opens the saved brain
import matplotlib.pyplot as plt    # draws graphs
import pandas as pd                # reads tables

FOLDER = Path(__file__).resolve().parent
MODEL_FILE = FOLDER / "house_model.pkl"

# STEP 2: Check that the brain exists, then open it
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
model = joblib.load(MODEL_FILE)
data = pd.read_csv(FOLDER / "house_data.csv")    # the 50 houses, for the graph


# STEP 3: How to draw the graph (used later, in step 6)
def draw_graph(area, price):
    plt.figure(figsize=(9, 6))     # a new, empty sheet of paper

    # The blue dots: every house in the CSV file
    plt.scatter(data["area_sqft"], data["price_lakhs"],
                color="#257de0", label="Houses in the CSV")

    # The orange line: the rule the model learned
    # A straight line needs only two points: one at each end
    ends = pd.DataFrame({"area_sqft": [500, 3500]})
    plt.plot(ends["area_sqft"], model.predict(ends),
             color="#f47230", linewidth=2, label="The line it learned")

    # The black star: YOUR house
    plt.scatter([area], [price], color="black", marker="*", s=300,
                zorder=3, label=f"Your house: {price:.2f} lakhs")

    # Names, so people can understand the picture
    plt.title("Bigger house, higher price")
    plt.xlabel("House size (square feet)")
    plt.ylabel("Price (lakhs)")
    plt.grid(alpha=0.3)
    plt.legend()

    plt.savefig(FOLDER / "graph.png", dpi=120)    # save the picture
    print("Graph saved as graph.png. Close the graph window to continue.")
    plt.show()                                    # show it on the screen
    plt.close()                                   # throw the paper away

print("=== HOUSE PRICE GUESSER ===")

# STEP 4: Keep asking until the user types q
while True:
    text = input("\nHouse size in square feet, 500 to 3500 (or q to quit): ").strip()

    if text.lower() == "q":
        print("Bye bye!")
        break

    try:
        area = float(text)               # turn the typed text into a number
    except ValueError:
        print("Oops! Please type a number only, like 1500")
        continue                         # go back and ask again

    if not 500 <= area <= 3500:
        print("Oops! Please type a number from 500 to 3500")
        continue

    # STEP 5: Guess the price
    house = pd.DataFrame({"area_sqft": [area]})   # a tiny table with one house
    price = model.predict(house)[0]
    print(f">>> My guess:  (Rs {price * 100000:,.0f})")

    # STEP 6: Draw the graph
    draw_graph(area, price)
