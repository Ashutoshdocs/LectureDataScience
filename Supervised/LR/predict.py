# ============================================================
# predict.py  -  THE GUESSER
# This file asks YOU about a house, then guesses its price.
# Run train.py once before this:   python predict.py
# ============================================================

# ---------- STEP 1: Bring in our tools ----------
from pathlib import Path

import joblib          # opens the saved model
import pandas as pd    # makes a tiny table for your house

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


# ---------- STEP 4: The main program ----------
def main():
    if not MODEL_FILE.exists():
        print("I have not learned yet! Please run this first:  python train.py")
        return

    model = joblib.load(MODEL_FILE)       # wake up the saved brain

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

        again = input("\nTry another house? (yes/no): ").strip().lower()
        if again not in ("y", "yes"):
            print("Bye bye!")
            break


# ---------- STEP 5: Start! ----------
if __name__ == "__main__":
    main()
