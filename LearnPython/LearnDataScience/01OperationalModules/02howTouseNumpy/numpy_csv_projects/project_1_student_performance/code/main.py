
import csv  # Imports Python's built-in CSV module to read data from a CSV file.
from pathlib import Path  # Imports Path to easily locate files and folders.
import numpy as np  # Imports NumPy and gives it the short name np.

# Locate the CSV file in this project's data folder.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.csv"  # Finds students.csv by moving two folders up and entering the data folder.

students = []  # Creates an empty list to store student names.
marks_rows = []  # Creates an empty list to store marks of every student.

# Read student names and marks from CSV.
with DATA_FILE.open("r", newline="", encoding="utf-8") as file:  # Opens the CSV file in read mode.
    reader = csv.DictReader(file)  # Reads the CSV file and treats each row as a dictionary using column names.

    for row in reader:  # Reads the CSV file one student at a time.
        students.append(row["Student"])  # Gets the student's name and adds it to the students list.
        marks_rows.append([  # Starts creating a list containing marks for the current student.
            int(row["Mathematics"]),  # Reads Mathematics marks and converts them from text into an integer.
            int(row["Science"]),  # Reads Science marks and converts them from text into an integer.
            int(row["English"])  # Reads English marks and converts them from text into an integer.
        ])  # Finishes storing the current student's marks.

students = np.array(students)  # Converts the student names list into a NumPy array.
subjects = np.array(["Mathematics", "Science", "English"])  # Creates a NumPy array containing the three subject names.
marks = np.array(marks_rows)  # Converts all student marks into a NumPy 2D array (rows and columns).

print("Student names:")  # Prints a heading for student names.
print(students)  # Displays all student names.
print("\nSubjects:")  # Prints a new line followed by the Subjects heading.
print(subjects)  # Displays all subject names.
print("\nMarks:")  # Prints a new line followed by the Marks heading.
print(marks)  # Displays the complete marks table.

# Total and average marks for each student.
total_marks = np.sum(marks, axis=1)  # Adds all subject marks row-wise to calculate each student's total marks.
average_marks = np.mean(marks, axis=1)  # Calculates the average marks of each student by taking the average across each row.

# Average for each subject.
<<<<<<< HEAD
subject_averages = np.mean(marks, axis=0)
=======
subject_averages = np.mean(marks, axis=0)  # Calculates the average marks of each subject by taking the average down each column.

>>>>>>> 4c774830fe90b8a18deb4ae867109403d7c1f3ef
# Highest and lowest individual marks.
highest_mark = np.max(marks)  # Finds the highest individual mark from the entire marks table.
lowest_mark = np.min(marks)  # Finds the lowest individual mark from the entire marks table.

# Student with the highest average.
top_index = np.argmax(average_marks)  # Finds the position (index) of the student having the highest average marks.

# A student passes only if every subject mark is at least 40.
passed = np.all(marks >= 40, axis=1)  # Checks whether every subject mark is 40 or above for each student; returns True or False.

# Assign grades based on each student's average.
conditions = [  # Creates a list of conditions to decide which grade a student should receive.
    average_marks >= 90,  # Checks which students have an average of 90 or above.
    average_marks >= 75,  # Checks which students have an average of 75 or above.
    average_marks >= 60,  # Checks which students have an average of 60 or above.
    average_marks >= 40  # Checks which students have an average of 40 or above.
]  # Finishes the list of grade conditions.

choices = ["A", "B", "C", "D"]  # Defines the grade to assign when the corresponding condition is True.
grades = np.select(conditions, choices, default="F")  # Assigns A, B, C, or D based on the first matching condition; assigns F if none match.

# Students whose average is below 60 need improvement.
needs_improvement = average_marks < 60  # Checks each student's average and returns True if it is below 60, otherwise False.

# Complete report.
print("\n========== STUDENT PERFORMANCE REPORT ==========")  # Prints the heading for the final student performance report.

for index, name in enumerate(students):  # Goes through every student and gets both their position (index) and name.
    print("\nStudent:", name)  # Displays the current student's name.
    print("Marks:", marks[index])  # Displays the marks of the current student using their row index.
    print("Total:", total_marks[index])  # Displays the current student's total marks.
    print("Average:", round(average_marks[index], 2))  # Displays the student's average rounded to two decimal places.
    print("Grade:", grades[index])  # Displays the grade assigned to the current student.
    print("Result:", "Pass" if passed[index] else "Fail")  # Displays Pass if all subjects have at least 40 marks; otherwise displays Fail.

print("\nSubject-wise average:")  # Prints a heading for average marks in each subject.
for subject, average in zip(subjects, subject_averages):  # Takes one subject name and its corresponding average together.
    print(subject, ":", round(average, 2))  # Displays the subject name and its average rounded to two decimal places.

print("\nTop performer:", students[top_index])  # Uses the highest-average student's index to display their name.
print("Top average:", round(average_marks[top_index], 2))  # Displays the top student's average marks.
print("Highest individual mark:", highest_mark)  # Displays the highest mark scored by any student in any subject.
print("Lowest individual mark:", lowest_mark)  # Displays the lowest mark scored by any student in any subject.
print("Students needing improvement:", students[needs_improvement])  # Uses Boolean filtering to display only students whose average is below 60.
