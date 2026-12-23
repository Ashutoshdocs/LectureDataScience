
import dask.dataframe as dd  # Imports Dask DataFrame and gives it the short name dd.


def load_sales(input_pattern: str) -> dd.DataFrame:  # Defines a function that accepts a CSV file path or pattern and returns a Dask DataFrame.
    return dd.read_csv(  # Reads one or more matching CSV files and creates a Dask DataFrame without immediately loading all data into memory.
        input_pattern,  # Specifies the location or wildcard pattern of the sales CSV files.
        dtype={  # Specifies the expected data type for each column while reading the CSV files.
            "order_id": "int64",  # Reads order IDs as 64-bit whole numbers.
            "order_date": "object",  # Reads order dates as text initially.
            "region_id": "int64",  # Reads region IDs as 64-bit whole numbers.
            "product": "object",  # Reads product names as text.
            "quantity": "int64",  # Reads quantities as 64-bit whole numbers.
            "unit_price": "float64",  # Reads unit prices as decimal numbers.
        },  # Finishes defining the column data types.
    )  # Finishes reading the sales CSV data.


def prepare_sales(sales: dd.DataFrame) -> dd.DataFrame:  # Defines a function that accepts sales data and returns cleaned and calculated sales data.
    sales = sales[sales["quantity"] > 0]  # Keeps only orders where the quantity is greater than zero.
    sales = sales[sales["unit_price"] >= 0]  # Keeps only orders where the unit price is zero or greater.
    sales["revenue"] = sales["quantity"] * sales["unit_price"]  # Multiplies quantity by unit price for every order and creates a new revenue column.
    return sales  # Returns the filtered sales data with the calculated revenue column.


def add_region_names(sales: dd.DataFrame, regions: dd.DataFrame) -> dd.DataFrame:  # Defines a function that accepts sales and region datasets and returns them combined.
    return sales.merge(regions, on="region_id", how="left")  # Joins region information to sales by matching region_id and keeps all sales records.


def summarize_by_region(sales: dd.DataFrame) -> dd.DataFrame:  # Defines a function that accepts sales data and returns a region-wise summary.
    return (  # Starts building and returning the final grouped summary.
        sales.groupby("region_name")["revenue"]  # Groups sales by region name and selects the revenue column for analysis.
        .agg(["sum", "mean", "count"])  # Calculates total revenue, average revenue, and number of records for each region.
        .reset_index()  # Converts the grouped region names back into a normal DataFrame column instead of keeping them as an index.
    )  # Finishes and returns the regional sales summary.
