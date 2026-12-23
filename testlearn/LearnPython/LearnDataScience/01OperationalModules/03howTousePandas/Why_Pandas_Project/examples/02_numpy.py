
"""
Approach 2: NumPy.  # This approach uses NumPy to perform numerical calculations.
NumPy is excellent for numerical calculations. Here we create arrays  # NumPy allows us to perform calculations on many values together.
for numeric columns. Text columns are still handled separately.  # Product and region names are stored separately from numerical data.
"""

import csv  # Imports Python's built-in CSV module to read CSV files.
from pathlib import Path  # Imports Path to easily locate files and folders.
import numpy as np  # Imports NumPy and gives it the short name np.

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # Finds the main project folder by moving one directory up from the current Python file.
CSV_FILE = PROJECT_ROOT / "data" / "sales.csv"  # Builds the complete path to the sales.csv file inside the data folder.

quantities = []  # Creates an empty list to store the quantity of products sold in each order.
unit_prices = []  # Creates an empty list to store the price of one unit in each order.
regions = []  # Creates an empty list to store the region associated with each order.
products = []  # Creates an empty list to store product names for each order.

with CSV_FILE.open("r", newline="", encoding="utf-8") as file:  # Opens the CSV file in read mode.
    reader = csv.DictReader(file)  # Reads the CSV file as dictionaries using the column headings as keys.
    for row in reader:  # Goes through the CSV file one order at a time.
        quantities.append(int(row["quantity"]))  # Reads the quantity, converts it from text into an integer, and adds it to the list.
        unit_prices.append(float(row["unit_price"]))  # Reads the unit price, converts it into a decimal number, and adds it to the list.
        regions.append(row["region"])  # Reads the region name and adds it to the regions list.
        products.append(row["product"])  # Reads the product name and adds it to the products list.

# Convert numeric Python lists into NumPy arrays.
quantity_array = np.array(quantities)  # Converts the quantities list into a NumPy array for faster numerical operations.
price_array = np.array(unit_prices)  # Converts the unit prices list into a NumPy array.

# Vectorized multiplication: no explicit Python loop needed.
sales_array = quantity_array * price_array  # Multiplies corresponding quantity and price values together to calculate sales for every order at once.

print("\n--- NUMPY ---")  # Prints a heading for the NumPy sales analysis report.
print("Sales for each order:", sales_array)  # Displays the sales amount calculated for every order.
print("Total sales:", np.sum(sales_array))  # Adds all order sales values and displays the overall sales amount.
print("Average order value:", np.mean(sales_array))  # Calculates the average sales amount per order.
print("Largest order:", np.max(sales_array))  # Finds and displays the highest sales amount among all orders.
print("Total quantity:", np.sum(quantity_array))  # Adds all quantities to calculate the total number of units sold.

# Boolean masking works well for numeric arrays.
high_value_mask = sales_array > 10000  # Checks every order's sales and creates True for values above 10000 and False for the remaining values.
print("\nHigh-value order sales:", sales_array[high_value_mask])  # Uses the True/False mask to display only sales amounts greater than 10000.

# We can filter a separate text list with the same mask,
# but we must remember to keep all arrays aligned.
product_array = np.array(products)  # Converts the product names list into a NumPy array.
print("Products in high-value orders:", product_array[high_value_mask])  # Uses the same mask to display product names belonging to high-value orders.

# Grouping by a text category takes additional steps.
region_array = np.array(regions)  # Converts the region names list into a NumPy array.
print("\nSales by region (manual NumPy approach):")  # Prints a heading for the regional sales summary.
for region in np.unique(region_array):  # Finds all unique region names and processes each region only once.
    region_total = np.sum(sales_array[region_array == region])  # Selects sales belonging to the current region and adds them together.
    print(region, region_total)  # Displays the region name and its total sales amount.
