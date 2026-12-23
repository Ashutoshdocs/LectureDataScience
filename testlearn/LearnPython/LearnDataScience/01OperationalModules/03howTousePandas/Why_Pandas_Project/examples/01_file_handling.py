
"""
Approach 1: Built-in file handling + csv module.  # This approach uses normal Python features instead of a data analysis library.
Notice how much work we do manually for conversions, calculations,  # We have to write our own code for data conversion and calculations.
filtering, and grouping.  # We also manually filter records and group similar data together.
"""

import csv  # Imports Python's built-in CSV module to read CSV files.
from pathlib import Path  # Imports Path to easily work with file and folder locations.

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # Finds the project folder by moving one directory up from the current Python file.
CSV_FILE = PROJECT_ROOT / "data" / "sales.csv"  # Builds the complete path to the sales.csv file inside the data folder.

orders = []  # Creates an empty list to store all order records read from the CSV file.

# Read the CSV file. CSV values initially arrive as strings.
with CSV_FILE.open("r", newline="", encoding="utf-8") as file:  # Opens the CSV file in read mode; UTF-8 supports different characters.
    reader = csv.DictReader(file)  # Reads each CSV row as a dictionary, using column headings as dictionary keys.

    for row in reader:  # Goes through the CSV file one order at a time.
        # Convert numeric text into Python numbers.
        row["quantity"] = int(row["quantity"])  # Converts the quantity from text (string) into a whole number (integer).
        row["unit_price"] = float(row["unit_price"])  # Converts the unit price from text into a decimal number (float).

        # Calculate a new value manually for every row.
        row["sales"] = row["quantity"] * row["unit_price"]  # Multiplies quantity by unit price to calculate the total sales for this order.
        orders.append(row)  # Adds the completed order dictionary to the orders list.

print("\n--- FILE HANDLING + CSV ---")  # Prints a heading for the traditional CSV analysis report.
print("Number of orders:", len(orders))  # Counts and displays how many order records are stored in the list.

# Calculate total sales using a loop.
total_sales = 0  # Creates a variable starting at zero to store the overall sales amount.
for order in orders:  # Goes through every order stored in the orders list.
    total_sales += order["sales"]  # Adds the current order's sales amount to the running total.
print("Total sales:", total_sales)  # Displays the final total sales amount.

# Filter orders from East using a loop.
print("\nOrders from East:")  # Prints a heading for orders belonging to the East region.
for order in orders:  # Checks every order one by one.
    if order["region"] == "East":  # Checks whether the current order belongs to the East region.
        print(order["order_id"], order["product"], order["sales"])  # Displays the order ID, product name, and sales amount only if the condition is True.

# Group sales by region manually using a dictionary.
sales_by_region = {}  # Creates an empty dictionary to store total sales separately for each region.
for order in orders:  # Goes through every order in the list.
    region = order["region"]  # Gets the region name from the current order.
    sales_by_region[region] = sales_by_region.get(region, 0) + order["sales"]  # Gets the existing regional total (or zero if new) and adds the current order's sales.

print("\nSales by region (manual grouping):")  # Prints a heading for the regional sales summary.
for region, amount in sales_by_region.items():  # Goes through each region and its calculated total sales in the dictionary.
    print(region, amount)  # Displays the region name and its total sales amount.

# Missing salesperson values need explicit handling.
missing_count = 0  # Creates a counter starting at zero to count orders without a salesperson.
for order in orders:  # Checks every order in the list.
    if not order["salesperson"]:  # Checks whether the salesperson field is empty or contains a falsy value.
        missing_count += 1  # Increases the missing salesperson counter by one.
print("\nMissing salesperson values:", missing_count)  # Displays how many orders do not have a salesperson assigned.
