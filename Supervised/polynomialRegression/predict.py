# ============================================================
# predict.py  -  THE GUESSER
# Asks YOU for the age of a house, then guesses its price.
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

print("=== HOUSE PRICE GUESSER (CURVE) ===")

# STEP 3: Keep asking until the user types q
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

    # STEP 4: Guess the price (the model makes "age x age" by itself)
    house = pd.DataFrame({"age_years": [age]})    # a tiny table with one house
    price = model.predict(house)[0]
    print(f">>> My guess: {price:.2f} lakhs (Rs {price * 100000:,.0f})")
