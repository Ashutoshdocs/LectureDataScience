
from pathlib import Path  # Imports Path to easily locate files and create folder paths.
import polars as pl  # Imports the Polars library and gives it the short name pl.

from pipeline import build_sales_query, build_sales_summary  # Imports two reusable functions from pipeline.py to build the detailed sales query and summary query.

BASE_DIR = Path(__file__).resolve().parent  # Finds the folder where the current Python file is located.
INPUT_DIR = BASE_DIR / "data" / "input"  # Creates the path to the input folder containing sales CSV files.
PRODUCTS_FILE = BASE_DIR / "data" / "reference" / "products.csv"  # Creates the path to the reference products CSV file containing product information.
REPORTS_DIR = BASE_DIR / "output" / "reports"  # Creates the path where CSV reports will be saved.
PARQUET_DIR = BASE_DIR / "output" / "parquet"  # Creates the path where Parquet files will be saved.
LOGS_DIR = BASE_DIR / "logs"  # Creates the path to the folder reserved for application log files.


def main():  # Defines the main function that controls the complete sales data processing workflow.
    for folder in [REPORTS_DIR, PARQUET_DIR, LOGS_DIR]:  # Goes through the three required output and log folder paths one by one.
        folder.mkdir(parents=True, exist_ok=True)  # Creates each folder if it does not exist; also creates parent folders when necessary and avoids errors if a folder already exists.

    sales_query = build_sales_query(INPUT_DIR, PRODUCTS_FILE)  # Calls the function that builds a lazy query for reading, transforming, and enriching sales data.
    summary_query = build_sales_summary(sales_query)  # Calls the function that builds another lazy query to calculate sales summaries from the detailed sales query.

    print("Lazy query plan:")  # Prints a heading for the query execution plan.
    print(summary_query.explain())  # Displays how Polars plans to execute the query, including possible optimizations.

    # collect() triggers execution and returns an eager DataFrame.
    detailed_sales = sales_query.collect()  # Executes the detailed sales query and collects the final results into an ordinary Polars DataFrame.
    summary = summary_query.collect()  # Executes the summary query and collects the summary results into another Polars DataFrame.

    print("\nDetailed sales:")  # Prints a heading for the detailed sales results.
    print(detailed_sales)  # Displays the processed sales records, including calculated and joined information.

    print("\nSales summary:")  # Prints a heading for the final sales summary.
    print(summary)  # Displays the summarized sales information.

    detailed_sales.write_parquet(PARQUET_DIR / "detailed_sales.parquet")  # Saves the detailed sales DataFrame in Parquet format inside the Parquet output folder.
    summary.write_parquet(PARQUET_DIR / "sales_summary.parquet")  # Saves the sales summary DataFrame in Parquet format.
    summary.write_csv(REPORTS_DIR / "sales_summary.csv")  # Saves the sales summary as a CSV report that can be opened in Excel.

    print("\nOutputs saved under:", BASE_DIR / "output")  # Displays the main output folder location where the generated reports and Parquet files are stored.


if __name__ == "__main__":  # Checks whether this Python file is being executed directly rather than imported into another Python file.
    main()  # Calls the main function and starts the complete sales data pipeline.
