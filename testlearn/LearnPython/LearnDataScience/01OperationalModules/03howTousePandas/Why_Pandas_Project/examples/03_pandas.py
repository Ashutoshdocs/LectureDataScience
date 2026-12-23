
"""
Approach 3: Pandas.  # This approach uses the Pandas library for data analysis.
A DataFrame keeps mixed columns together and provides convenient  # A DataFrame can store numbers, text, dates, and other data together.
operations for inspection, cleaning, filtering, grouping, and sorting.  # Pandas provides ready-made functions for common data analysis tasks.
"""

from pathlib import Path  # Imports Path to easily locate files and folders.
import pandas as pd  # Imports Pandas and gives it the short name pd.

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # Finds the main project folder by moving one directory up from the current Python file.
CSV_FILE = PROJECT_ROOT / "data" / "sales.csv"  # Builds the complete path to sales.csv inside the data folder.

# Read the CSV directly into a labeled table.
df = pd.read_csv(CSV_FILE)  # Reads the CSV file and automatically converts it into a Pandas DataFrame.

print("\n--- PANDAS ---")  # Prints a heading for the Pandas sales analysis report.
print("\nComplete table:")  # Prints a heading for the complete dataset.
print(df)  # Displays all rows and columns of the DataFrame.

print("\nTable information:")  # Prints a heading for information about the dataset.
df.info()  # Displays column names, data types, number of non-empty values, and memory usage.

print("\nMissing values per column:")  # Prints a heading for missing-value information.
print(df.isna().sum())  # Checks every cell for missing values and counts missing entries separately for each column.

# Create a new column for calculated sales.
df["sales"] = df["quantity"] * df["unit_price"]  # Multiplies quantity by unit price for every row and stores the result in a new sales column.

print("\nOrders from East:")  # Prints a heading for orders belonging to the East region.
print(df.loc[df["region"] == "East", ["order_id", "product", "sales"]])  # Filters East region orders and displays only the order ID, product name, and sales columns.

print("\nSales by region:")  # Prints a heading for the regional sales summary.
print(df.groupby("region")["sales"].sum().sort_values(ascending=False))  # Groups orders by region, adds their sales, and sorts the totals from highest to lowest.

print("\nAverage, minimum, and maximum sales:")  # Prints a heading for sales statistics.
print(df["sales"].agg(["mean", "min", "max"]))  # Calculates the average, smallest, and largest sales values together.

print("\nTop 3 orders:")  # Prints a heading for the three highest-value orders.
print(df.nlargest(3, "sales")[["order_id", "product", "region", "sales"]])  # Finds the three rows with the highest sales and displays selected columns.

# Replace missing salesperson values without writing a manual loop.
df["salesperson"] = df["salesperson"].fillna("Unknown")  # Replaces missing salesperson values with the text Unknown.

# Save the transformed table to a new CSV file.
output_file = PROJECT_ROOT / "data" / "sales_with_analysis.csv"  # Creates the file path where the processed sales report will be saved.
df.to_csv(output_file, index=False)  # Saves the updated DataFrame as a CSV file without adding an extra index column.
print(f"\nCleaned and calculated data saved to: {output_file}")  # Displays the location of the newly created CSV file.
