# ============================================================
# predict.py  -  THE GUESSER
# Asks YOU for the size of a house, then guesses its price.
# Run train.py once before this:   python predict.py
# ============================================================

# STEP 1: Bring in our tools
from pathlib import Path

import joblib
import pandas as pd

MODEL_FILE = Path(__file__).resolve().parent / "house_model.pkl"

# STEP 2: Check that the brain exists, then open it
if not MODEL_FILE.exists():
    raise SystemExit("I have not learned yet! Please run first:  python train.py")
model = joblib.load(MODEL_FILE)

print("=== HOUSE PRICE GUESSER ===")

# STEP 3: Keep asking until the user types q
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

    # STEP 4: Guess the price
    house = pd.DataFrame({"area_sqft": [area]})   # a tiny table with one house
    price = model.predict(house)[0]
    print(f">>> My guess: {price:.2f} lakhs (Rs {price * 100000:,.0f})")
