
from dask import delayed  # Import delayed to convert normal Python functions into Dask tasks


@delayed  # Tell Dask to schedule this function instead of executing it immediately
def square(number: int) -> int:  # Define a function that accepts an integer and returns an integer
    return number * number  # Multiply the number by itself to calculate its square


@delayed  # Tell Dask to schedule this function as a delayed task
def cube(number: int) -> int:  # Define a function that accepts an integer and returns an integer
    return number * number * number  # Multiply the number three times to calculate its cube


@delayed  # Convert this summary function into a Dask delayed task
def summarize(values):  # Define a function that accepts a collection of values
    return {  # Return the summary information in dictionary format
        "count": len(values),  # Calculate how many values are present
        "minimum": min(values) if values else None,  # Find the smallest value, or return None if the list is empty
        "maximum": max(values) if values else None,  # Find the largest value, or return None if the list is empty
        "total": sum(values),  # Calculate the sum of all values
        "average": sum(values) / len(values) if values else None,  # Calculate the average, or return None if the list is empty
    }
