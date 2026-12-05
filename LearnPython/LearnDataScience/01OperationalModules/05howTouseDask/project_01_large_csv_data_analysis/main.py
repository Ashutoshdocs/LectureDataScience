
from pathlib import Path  # Import Path to work with file and folder paths
import dask.dataframe as dd  # Import Dask DataFrame for processing large datasets

# Import the functions created in analysis.py
from analysis import load_sales, prepare_sales, add_region_names, summarize_by_region


BASE_DIR = Path(__file__).resolve().parent  # Get the folder location where this Python file exists
INPUT_DIR = BASE_DIR / "data" / "input"  # Define the folder containing sales CSV files
REGIONS_FILE = BASE_DIR / "data" / "reference" / "regions.csv"  # Define the path of the region reference CSV
OUTPUT_DIR = BASE_DIR / "output"  # Define the folder where processed results will be saved


def main():  # Define the main function that runs the complete pipeline

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  # Create the output folder if it does not already exist

    sales_pattern = str(INPUT_DIR / "sales_part_*.csv")  # Create a file pattern to select all matching sales CSV files
    sales = load_sales(sales_pattern)  # Load multiple sales CSV files into a Dask DataFrame

    regions = dd.read_csv(  # Read the region reference CSV using Dask
        REGIONS_FILE,  # Specify the location of the regions CSV file
        dtype={"region_id": "int64", "region_name": "object"}  # Define the expected data types of the columns
    )

    print("Dask DataFrame:", sales)  # Display information about the Dask DataFrame
    print("Columns:", list(sales.columns))  # Display all column names
    print("Dtypes:")  # Print a heading for column data types
    print(sales.dtypes)  # Display the data type of each column
    print("Partitions:", sales.npartitions)  # Display the number of partitions used by Dask

    prepared = prepare_sales(sales)  # Remove invalid records and calculate revenue
    enriched = add_region_names(prepared, regions)  # Join sales data with region names
    summary_query = summarize_by_region(enriched)  # Build a query to summarize revenue by region

    print("\nHigh-value sales preview:")  # Print a heading for high-value sales
    print(enriched[enriched["revenue"] > 10000].head())  # Display the first few records where revenue is greater than 10,000

    # Compute the small summary, not the full detailed dataset.
    summary = summary_query.compute()  # Execute the Dask operations and convert the summary into a Pandas DataFrame
    print("\nRegion summary:")  # Print a heading for the regional summary
    print(summary)  # Display the calculated regional summary

    # Dask writes partitioned output.
    enriched.to_parquet(  # Save the detailed processed sales data in Parquet format
        str(OUTPUT_DIR / "sales_parquet"),  # Specify the output folder for Parquet files
        write_index=False,  # Do not save the DataFrame index as an extra column
        overwrite=True,  # Replace the existing output folder if it already exists
    )

    summary.to_csv(  # Save the regional summary as CSV files
        str(OUTPUT_DIR / "region_summary-*.csv"),  # Use a wildcard pattern for the generated CSV output files
        index=False  # Do not include the DataFrame index in the CSV file
    )

    print("\nOutputs saved in:", OUTPUT_DIR)  # Display the location where output files were saved


if __name__ == "__main__":  # Check whether this file is being run directly
    main()  # Run the main function
