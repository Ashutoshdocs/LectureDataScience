
import polars as pl  # Imports the Polars library and gives it the short name pl.


REQUIRED_EMPLOYEE_COLUMNS = {  # Creates a set containing all columns that must exist in the employee dataset.
    "employee_id",  # Stores the employee's unique ID.
    "name",  # Stores the employee's name.
    "department_id",  # Stores the ID of the department where the employee works.
    "location",  # Stores the employee's working location.
    "salary",  # Stores the employee's salary.
    "joining_date",  # Stores the date when the employee joined the company.
}  # Finishes the set of required column names.


def validate_employee_columns(df: pl.DataFrame) -> None:  # Defines a function that checks whether the employee DataFrame has all required columns.
    missing = REQUIRED_EMPLOYEE_COLUMNS - set(df.columns)  # Finds required column names that are not present in the DataFrame.
    if missing:  # Checks whether any required columns are missing.
        raise ValueError(f"Employee file is missing columns: {sorted(missing)}")  # Stops execution and displays an error showing which columns are missing.


def clean_employees(df: pl.DataFrame) -> pl.DataFrame:  # Defines a function that cleans employee data and returns an updated Polars DataFrame.
    validate_employee_columns(df)  # Checks that all required employee columns exist before starting the cleaning process.

    # Convert salary to a numeric type; unparseable values become null.
    df = df.with_columns(  # Creates an updated DataFrame with the specified column transformation.
        pl.col("salary").cast(pl.Float64, strict=False)  # Converts salary values into decimal numbers; invalid values become null instead of causing an error.
    )  # Finishes the salary conversion operation.

    # Teaching rule: fill missing salaries with the overall median.
    median_salary = df.select(pl.col("salary").median()).item()  # Calculates the middle salary value (median) and extracts it as a normal Python value.
    if median_salary is None:  # Checks whether the median could not be calculated because all salary values are missing.
        raise ValueError("Cannot fill salary: all salary values are missing.")  # Stops execution because there is no valid salary value available for filling missing data.

    df = df.with_columns(  # Creates an updated DataFrame after handling missing salary values.
        pl.col("salary").fill_null(median_salary)  # Replaces every missing salary value with the calculated median salary.
    )  # Finishes the missing salary replacement operation.

    # Parse date strings using the known input format.
    df = df.with_columns(  # Creates an updated DataFrame containing the converted date column.
        pl.col("joining_date").str.to_date("%Y-%m-%d", strict=False)  # Converts joining dates from text into actual date values using the Year-Month-Day format; invalid dates become null.
    )  # Finishes the date conversion operation.

    return df.with_columns(  # Returns the cleaned DataFrame with additional calculated columns.
        (pl.col("salary") * 12).alias("annual_salary"),  # Multiplies monthly salary by 12 and stores the result in a new column named annual_salary.
        pl.when(pl.col("salary") >= 75000)  # Checks whether the employee's salary is 75000 or more.
        .then(pl.lit("High"))  # Assigns the text High when the first salary condition is True.
        .when(pl.col("salary") >= 65000)  # If the first condition is False, checks whether the salary is 65000 or more.
        .then(pl.lit("Medium"))  # Assigns the text Medium when the second condition is True.
        .otherwise(pl.lit("Standard"))  # Assigns Standard if neither of the previous conditions is True.
        .alias("salary_band"),  # Stores the result of the conditional logic in a new column named salary_band.
    )  # Finishes creating the annual_salary and salary_band columns.


def join_departments(employees: pl.DataFrame, departments: pl.DataFrame) -> pl.DataFrame:  # Defines a function that combines employee and department information.
    return employees.join(  # Joins the employee DataFrame with the department DataFrame and returns the combined result.
        departments,  # Specifies the department DataFrame that contains additional department information.
        on="department_id",  # Uses department_id as the common column to match records from both DataFrames.
        how="left",  # Keeps every employee record, even if a matching department record is not found.
    )  # Finishes the join operation.


def department_summary(df: pl.DataFrame) -> pl.DataFrame:  # Defines a function that creates a summary of employee salaries department-wise.
    return (  # Returns the final department summary DataFrame.
        df.group_by(["department_id", "department_name"])  # Groups employees together based on their department ID and department name.
        .agg(  # Performs multiple calculations for each department group.
            pl.len().alias("employee_count"),  # Counts the number of employees in each department.
            pl.col("salary").mean().round(2).alias("average_salary"),  # Calculates the average salary and rounds it to two decimal places.
            pl.col("salary").max().alias("maximum_salary"),  # Finds the highest salary in each department.
            pl.col("annual_salary").sum().alias("total_annual_salary"),  # Adds all annual salaries to calculate the department's total annual salary expense.
        )  # Finishes the department-wise calculations.
        .sort("average_salary", descending=True)  # Sorts departments from highest average salary to lowest average salary.
    )  # Finishes and returns the sorted department summary.
