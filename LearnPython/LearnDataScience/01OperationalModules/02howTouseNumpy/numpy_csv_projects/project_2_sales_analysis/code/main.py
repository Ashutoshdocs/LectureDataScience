
import csv  # Imports Python's built-in CSV module to read data from a CSV file.
from pathlib import Path  # Imports Path to work with file and folder locations.
import numpy as np  # Imports NumPy and gives it the short name np for mathematical operations.

# Locate the CSV file in this project's data folder.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sales.csv"  # Finds sales.csv by moving two folders up and entering the data folder.

products = []  # Creates an empty list to store product names.
sales_rows = []  # Creates an empty list to store monthly sales numbers for each product.

# Read product names and monthly unit sales from CSV.
with DATA_FILE.open("r", newline="", encoding="utf-8") as file:  # Opens the CSV file in read mode; UTF-8 supports different characters.
    reader = csv.DictReader(file)  # Reads CSV data as dictionaries, using column headings as keys.
    month_names = reader.fieldnames[1:]  # Gets all column headings except the first one (Product).

    for row in reader:  # Goes through the CSV file one row at a time.
        products.append(row["Product"])  # Takes the product name from the current row and adds it to the products list.
        sales_rows.append([int(row[month]) for month in month_names])  # Takes each month's sales, converts text into integers, and stores them in a list.

products = np.array(products)  # Converts the product list into a NumPy array for easier data handling.
months = np.array(month_names)  # Converts the month names into a NumPy array.
sales = np.array(sales_rows)  # Converts the sales list into a NumPy array (a table of rows and columns).

print("Products:")  # Displays a heading for product names.
print(products)  # Displays all product names.
print("\nMonths:")  # Prints a new line and displays the Months heading.
print(months)  # Displays all month names.
print("\nSales data (units):")  # Displays a heading for the sales table.
print(sales)  # Displays the complete sales data stored in the NumPy array.

# Total sales for each product and each month.
product_totals = np.sum(sales, axis=1)  # Adds sales across columns (months) to calculate the total for each product.
monthly_totals = np.sum(sales, axis=0)  # Adds sales down rows (products) to calculate the total for each month.

print("\nProduct totals:")  # Displays a heading for total sales of each product.
for product, total in zip(products, product_totals):  # Takes one product name and its corresponding total at a time.
    print(product, ":", total)  # Displays the product name and its total sales.

print("\nMonthly totals:")  # Displays a heading for total sales of each month.
for month, total in zip(months, monthly_totals):  # Takes one month name and its corresponding total at a time.
    print(month, ":", total)  # Displays the month name and its total sales.

# Best-selling product and best/lowest-performing months.
best_product_index = np.argmax(product_totals)  # Finds the position (index) of the product having the highest total sales.
best_month_index = np.argmax(monthly_totals)  # Finds the position of the month having the highest sales.
lowest_month_index = np.argmin(monthly_totals)  # Finds the position of the month having the lowest sales.

print("\nBest-selling product:", products[best_product_index])  # Uses the index to display the name of the best-selling product.
print("Units sold:", product_totals[best_product_index])  # Displays the total units sold by that product.
print("Best month:", months[best_month_index], monthly_totals[best_month_index])  # Displays the month with the highest sales and its total.
print("Lowest month:", months[lowest_month_index], monthly_totals[lowest_month_index])  # Displays the month with the lowest sales and its total.

# Average monthly sales for each product.
product_averages = np.mean(sales, axis=1)  # Calculates the average monthly sales for each product by averaging across its months.
print("\nAverage monthly sales per product:")  # Displays a heading for average sales.
for product, average in zip(products, product_averages):  # Takes each product and its calculated average together.
    print(product, ":", round(average, 2))  # Displays the product name and average rounded to two decimal places.

# Find product-month combinations with more than 150 units sold.
high_sales_mask = sales > 150  # Checks every sales value and returns True if it is greater than 150, otherwise False.
print("\nValues above 150 units:")  # Displays a heading for sales greater than 150.
print(sales[high_sales_mask])  # Displays only those sales values where the condition is True.

row_indices, column_indices = np.where(sales > 150)  # Finds the row and column positions of all sales values greater than 150.
for row, column in zip(row_indices, column_indices):  # Goes through each matching row and column position.
    print(products[row], months[column], sales[row, column])  # Displays the product, month, and sales value for each matching result.

# Month-over-month unit change and percentage change.
monthly_change = np.diff(sales, axis=1)  # Subtracts each month's sales from the next month's sales for every product.
print("\nMonth-over-month unit change:")  # Displays a heading for the difference in monthly sales.
print(monthly_change)  # Displays how much sales increased or decreased between consecutive months.

previous_month = sales[:, :-1]  # Selects all product rows and all months except the last month (previous-month values).
current_month = sales[:, 1:]  # Selects all product rows and all months except the first month (current-month values).

percentage_change = np.divide(  # Divides the sales difference by the previous month's sales to calculate percentage change.
    (current_month - previous_month) * 100,  # Calculates the difference between current and previous sales and multiplies it by 100.
    previous_month,  # Uses previous month's sales as the denominator.
    out=np.full(current_month.shape, np.nan, dtype=float),  # Creates an output array filled with NaN for cases where division is not possible.
    where=previous_month != 0  # Performs division only when previous month's sales are not zero.
)  # Finishes the percentage calculation.
print("\nPercentage change:")  # Displays a heading for percentage changes.
print(np.round(percentage_change, 2))  # Displays percentage changes rounded to two decimal places.

# Product contribution to all units sold.
grand_total = np.sum(sales)  # Adds every number in the sales table to calculate total sales across all products and months.
product_contribution = (product_totals / grand_total) * 100  # Calculates what percentage of total sales each product contributed.

print("\nProduct contribution:")  # Displays a heading for product contribution.
for product, contribution in zip(products, product_contribution):  # Takes each product and its contribution percentage together.
    print(product, ":", round(contribution, 2), "%")  # Displays each product's contribution rounded to two decimal places.

# Monthly target analysis.
monthly_target = 500  # Sets the monthly sales target to 500 units.
target_met = monthly_totals >= monthly_target  # Checks whether each month's total sales reached or exceeded 500 units.

print("\nMonthly target analysis:")  # Displays a heading for monthly target results.
for month, total, achieved in zip(months, monthly_totals, target_met):  # Takes each month, its total sales, and its target result together.
    print(month, "Sales:", total, "Target:", "Met" if achieved else "Not Met")  # Displays the month, sales, and whether the target was achieved.

print("\n========== MONTHLY SALES REPORT ==========")  # Prints a title to make the final report easier to read.
print("Grand total units sold:", grand_total)  # Displays the total number of units sold across all months and products.
print("Monthly target:", monthly_target)  # Displays the sales target used for the analysis.
print("Months meeting target:", np.count_nonzero(target_met))  # Counts how many months achieved the monthly sales target.
