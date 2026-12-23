
from pathlib import Path  # Imports Path to work with file and folder locations.
import polars as pl  # Imports the Polars library and gives it the short name pl.


def build_sales_query(input_dir: Path, products_file: Path) -> pl.LazyFrame:  # Defines a function that accepts the sales folder and product CSV path and returns a Polars LazyFrame.
    """
    Build a lazy sales query.  # This function prepares the complete sales data processing plan.
    
    Execution is deferred until collect() is called by the caller.  # The actual data processing will happen later when another function calls collect().
    """
    sales_files = str(input_dir / "sales_*.csv")  # Creates a file pattern to find all CSV files whose names start with sales_ and end with .csv.

    sales = pl.scan_csv(  # Reads the matching CSV files as a LazyFrame without immediately loading all their data into memory.
        sales_files,  # Tells Polars which sales CSV files should be read.
        schema_overrides={  # Specifies the expected data type for selected CSV columns instead of relying only on automatic type detection.
            "order_id": pl.Int64,  # Reads order IDs as 64-bit whole numbers.
            "order_date": pl.String,  # Reads order dates as text initially.
            "product_id": pl.String,  # Reads product IDs as text.
            "region": pl.String,  # Reads region names as text.
            "quantity": pl.Int64,  # Reads quantities as 64-bit whole numbers.
            "unit_price": pl.Float64,  # Reads unit prices as 64-bit decimal numbers.
        },  # Finishes defining the sales column data types.
    )  # Finishes building the lazy sales file-reading query.

    products = pl.scan_csv(  # Reads the product reference CSV as another LazyFrame without immediately executing the query.
        products_file,  # Specifies the location of the products.csv file.
        schema_overrides={  # Defines the expected data types for product reference columns.
            "product_id": pl.String,  # Reads product IDs as text so they match the sales product IDs.
            "product_name": pl.String,  # Reads product names as text.
            "category": pl.String,  # Reads product categories as text.
        },  # Finishes defining the product column data types.
    )  # Finishes building the lazy product file-reading query.

    return (  # Starts building and returning the complete sales processing query.
        sales  # Uses the sales LazyFrame as the starting point for all the following operations.
        .filter(  # Filters out sales records that do not satisfy the required conditions.
            pl.col("quantity").is_not_null()  # Checks that the quantity column is not empty.
            & (pl.col("quantity") > 0)  # Keeps only records where the quantity is greater than zero.
            & pl.col("unit_price").is_not_null()  # Checks that the unit price column is not empty.
            & (pl.col("unit_price") >= 0)  # Keeps only records where the unit price is zero or greater.
        )  # Finishes filtering the invalid sales records.
        .join(products, on="product_id", how="left")  # Combines sales records with product information by matching product_id; keeps every valid sales record even if product details are missing.
        .with_columns(  # Creates or updates columns in the resulting sales DataFrame.
            pl.col("order_date").str.to_date("%Y-%m-%d", strict=False),  # Converts order dates from text into actual date values using Year-Month-Day format; invalid dates become null.
            (pl.col("quantity") * pl.col("unit_price")).alias("revenue"),  # Multiplies quantity by unit price and stores the calculated amount in a new column called revenue.
        )  # Finishes creating the converted date and calculated revenue columns.
        .select(  # Selects only the columns required in the final detailed sales dataset.
            "order_id",  # Includes the order ID.
            "order_date",  # Includes the converted order date.
            "product_id",  # Includes the product ID.
            "product_name",  # Includes the product name obtained from the product reference file.
            "category",  # Includes the product category.
            "region",  # Includes the sales region.
            "quantity",  # Includes the quantity sold.
            "unit_price",  # Includes the price of one unit.
            "revenue",  # Includes the calculated revenue for the order.
        )  # Finishes selecting the required columns.
    )  # Returns the complete lazy sales query.


def build_sales_summary(sales_query: pl.LazyFrame) -> pl.LazyFrame:  # Defines a function that accepts the detailed sales LazyFrame and returns a summarized LazyFrame.
    return (  # Starts building and returning the sales summary query.
        sales_query  # Uses the detailed sales query as the input for summary calculations.
        .group_by(["region", "product_name", "category"])  # Groups sales records by region, product name, and category so each unique combination gets its own summary.
        .agg(  # Performs multiple calculations separately for each group.
            pl.col("quantity").sum().alias("units_sold"),  # Adds all quantities in each group and stores the result as units_sold.
            pl.col("revenue").sum().round(2).alias("total_revenue"),  # Adds revenue in each group, rounds the result to two decimal places, and names the column total_revenue.
            pl.len().alias("order_line_count"),  # Counts how many sales records exist in each group and names the result order_line_count.
        )  # Finishes calculating the group-wise sales statistics.
        .sort("total_revenue", descending=True)  # Sorts the summary so the highest-revenue groups appear first.
    )  # Returns the final lazy sales summary query.
