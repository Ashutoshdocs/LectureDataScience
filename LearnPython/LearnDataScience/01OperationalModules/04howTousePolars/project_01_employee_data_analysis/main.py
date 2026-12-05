
from pathlib import Path  # Imports Path to easily locate files and create folder paths.
import polars as pl  # Imports the Polars library and gives it the short name pl.

from analysis import clean_employees, join_departments, department_summary  # Imports three reusable functions from analysis.py for cleaning, joining, and summarizing employee data.

BASE_DIR = Path(__file__).resolve().parent  # Finds the folder where the current Python file is located.
INPUT_DIR = BASE_DIR / "data" / "input"  # Creates the path to the input folder containing the original CSV files.
OUTPUT_DIR = BASE_DIR / "output"  # Creates the path to the output folder where processed reports will be saved.

EMPLOYEES_FILE = INPUT_DIR / "employees.csv"  # Creates the complete path to the employees.csv file.
DEPARTMENTS_FILE = INPUT_DIR / "departments.csv"  # Creates the complete path to the departments.csv file.


def main():  # Defines the main function that controls the complete employee data processing workflow.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  # Creates the output folder if it does not exist; parents=True creates missing parent folders and exist_ok=True avoids errors if the folder already exists.

    employees = pl.read_csv(EMPLOYEES_FILE)  # Reads employee records from the CSV file and converts them into a Polars DataFrame.
    departments = pl.read_csv(DEPARTMENTS_FILE)  # Reads department records from the CSV file and converts them into another Polars DataFrame.

    print("Original employee schema:")  # Displays a heading for the employee dataset's original structure.
    print(employees.schema)  # Displays each employee column name and its detected data type.

    print("\nNull counts before cleaning:")  # Displays a heading for checking missing values before cleaning.
    print(employees.null_count())  # Counts how many missing (null) values exist in each employee column.

    cleaned = clean_employees(employees)  # Sends employee data to the cleaning function to convert data types, handle missing salaries, parse dates, and create additional columns.
    enriched = join_departments(cleaned, departments)  # Combines cleaned employee records with department information using department_id.
    summary = department_summary(enriched)  # Groups the combined employee data by department and calculates employee counts and salary statistics.

    print("\nCleaned and enriched employees:")  # Displays a heading for the final processed employee records.
    print(enriched)  # Displays employee records after cleaning and adding department information.

    print("\nDepartment summary:")  # Displays a heading for the department-wise summary report.
    print(summary)  # Displays employee counts, average salaries, maximum salaries, and total annual salary expenses for each department.

    enriched.write_csv(OUTPUT_DIR / "cleaned_employees.csv")  # Saves the processed employee dataset as a CSV file that can be opened in Excel or other tools.
    summary.write_csv(OUTPUT_DIR / "department_summary.csv")  # Saves the department-wise summary as a separate CSV report.
    enriched.write_parquet(OUTPUT_DIR / "cleaned_employees.parquet")  # Saves the processed employee dataset in Parquet format, which is useful for analytical workloads.

    print("\nReports saved in:", OUTPUT_DIR)  # Displays the output folder location where all generated reports have been saved.


if __name__ == "__main__":  # Checks whether this Python file is being executed directly rather than imported into another Python file.
    main()  # Calls the main function and starts the complete employee data processing workflow.
