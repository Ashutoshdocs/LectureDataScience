
import csv  # Import csv to create and write CSV files
import logging  # Import logging to record program activities and errors
from pathlib import Path  # Import Path to handle file and folder locations

from dask import compute  # Import compute to execute multiple Dask tasks together
from dask.distributed import Client, LocalCluster  # Import tools to create and manage a local Dask cluster

from tasks import square, cube, summarize  # Import the delayed calculation functions from tasks.py


BASE_DIR = Path(__file__).resolve().parent  # Get the absolute path of the folder containing this Python file
INPUT_FILE = BASE_DIR / "data" / "input" / "numbers.txt"  # Define the location of the input text file
OUTPUT_DIR = BASE_DIR / "output"  # Define the folder where results will be saved
LOG_DIR = BASE_DIR / "logs"  # Define the folder where log files will be stored


def configure_logging():  # Define a function to configure logging
    LOG_DIR.mkdir(parents=True, exist_ok=True)  # Create the logs folder if it does not already exist

    logging.basicConfig(  # Configure how log messages should be stored
        filename=LOG_DIR / "parallel_processing.log",  # Save log messages in this file
        level=logging.INFO,  # Record INFO messages and more serious messages
        format="%(asctime)s | %(levelname)s | %(message)s",  # Define the format of each log entry
    )


def load_numbers():  # Define a function to read numbers from the input file
    numbers = []  # Create an empty list to store valid numbers

    for line_number, line in enumerate(  # Read each line and also keep track of its line number
        INPUT_FILE.read_text(encoding="utf-8").splitlines(),  # Read the complete file and split it into individual lines
        start=1  # Start line numbering from 1 instead of 0
    ):
        stripped = line.strip()  # Remove unnecessary spaces and newline characters from the line

        if not stripped:  # Check whether the line is empty
            continue  # Skip empty lines and move to the next line

        try:  # Start a block that handles possible conversion errors
            numbers.append(int(stripped))  # Convert the text into an integer and add it to the list

        except ValueError as error:  # Catch the error if the text cannot be converted into an integer
            raise ValueError(f"Invalid integer on line {line_number}: {stripped}") from error  # Show which line contains invalid data

    return numbers  # Return the list containing all valid integers


def main():  # Define the main function that controls the complete program

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  # Create the output folder if it does not already exist
    configure_logging()  # Configure logging before starting the processing

    numbers = load_numbers()  # Read numbers from the input text file

    if not numbers:  # Check whether the input file contains any valid numbers
        raise ValueError("No numbers found in input file.")  # Stop the program if the list is empty

    cluster = LocalCluster(  # Create a local Dask cluster on this computer
        n_workers=2,  # Start two worker processes to perform calculations
        threads_per_worker=1,  # Allow each worker to use one thread
        processes=True,  # Run workers as separate operating-system processes
        dashboard_address=":8787",  # Start the Dask dashboard on port 8787
    )

    client = Client(cluster)  # Connect the Python program to the Dask cluster

    try:  # Start a try block to ensure the cluster is closed even if an error occurs

        print("Dask dashboard:", client.dashboard_link)  # Display the dashboard URL in the terminal

        square_tasks = [square(number) for number in numbers]  # Create square calculation tasks for every number
        cube_tasks = [cube(number) for number in numbers]  # Create cube calculation tasks for every number

        # Compute related delayed tasks together.
        squares, cubes = compute(square_tasks, cube_tasks)  # Execute square and cube calculations together using Dask

        summary_task = summarize(squares)  # Create a task to calculate summary statistics from the square results
        summary = summary_task.compute()  # Execute the summary task and retrieve its actual result

        output_file = OUTPUT_DIR / "parallel_results.csv"  # Define the output CSV file location

        with output_file.open("w", encoding="utf-8", newline="") as file:  # Open the output file in write mode
            writer = csv.DictWriter(  # Create a CSV writer that writes data using dictionaries
                file,  # Specify the file where CSV data will be written
                fieldnames=["number", "square", "cube"],  # Define the CSV column names
            )

            writer.writeheader()  # Write the column names as the first row of the CSV file

            for number, squared, cubed in zip(numbers, squares, cubes):  # Process the original numbers and their calculated results together
                writer.writerow({  # Write one result as a dictionary into the CSV file
                    "number": number,  # Store the original number
                    "square": squared,  # Store the square of the number
                    "cube": cubed,  # Store the cube of the number
                })

        logging.info("Processed %d numbers", len(numbers))  # Record how many numbers were processed
        logging.info("Summary: %s", summary)  # Record the calculated summary in the log file

        print("\nSummary:", summary)  # Display the summary results in the terminal
        print("Results saved to:", output_file)  # Display the location of the generated CSV file
        print("Keep the dashboard open while the cluster is running.")  # Remind the user that the dashboard is available while the cluster runs

    finally:  # This block runs whether processing succeeds or an error occurs
        client.close()  # Close the connection between Python and the Dask cluster
        cluster.close()  # Shut down the local Dask cluster and its workers


if __name__ == "__main__":  # Check whether this Python file is being executed directly
    main()  # Execute the main function
