# Student Marks Prediction – Beginner Project

This small project teaches the Machine Learning steps covered so far:

1. Read information from a CSV file.
2. Separate the input information (`X`) from the answer (`y`).
3. Split the data into training and testing sets.
4. Create and train a Linear Regression model.
5. Check the model using Mean Absolute Error (MAE).
6. Ask the user what they want to predict.
7. Take the user's values and display a prediction.

## Files in this project

```text
student_marks_prediction/
├── students.csv
├── predict_marks.py
└── README.md
```

- `students.csv` contains example student information and their final marks.
- `predict_marks.py` reads the CSV, trains the model, asks you for a student's details, and predicts final marks.
- `README.md` explains how to run everything.

## 1. What information is in the CSV?

Open `students.csv`. Each row represents one student.

| Column | Meaning |
|---|---|
| `study_hours` | Hours the student studies |
| `attendance_percent` | Attendance percentage |
| `previous_marks` | Marks in a previous examination |
| `assignments_completed` | Number of completed assignments |
| `sleep_hours` | Average hours of sleep |
| `final_marks` | Actual final examination marks |

The first five columns are the **features** (the information we give to the model).

The `final_marks` column is the **target** (the value we want the model to learn to predict).

The CSV contains made-up teaching data. It is not a real student dataset, and its predictions should not be used for real academic decisions.

## 2. Install Python libraries

Open a terminal in this project folder.

Create and activate a virtual environment if you want to keep this project's libraries separate.

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
python -m pip install pandas scikit-learn
```

## 3. Run the program

Make sure the terminal is in the same folder as `students.csv` and `predict_marks.py`.

```bash
python predict_marks.py
```

On some Linux systems, use:

```bash
python3 predict_marks.py
```

## 4. Answer the questions

The program will ask for:

- Study hours
- Attendance percentage
- Previous marks
- Assignments completed
- Sleep hours

Enter values when prompted. For example:

```text
How many hours does the student study per day? 6
What is the student's attendance percentage? 80
What were the student's previous marks? 65
How many assignments has the student completed? 8
How many hours does the student sleep per day? 7
```

The program displays the predicted final marks.

You can run the program again and enter different values to try another student.

## 5. Understand what the Python program does

### Step A – Read the CSV file

```python
df = pd.read_csv("students.csv")
```

Pandas reads the CSV and puts its rows and columns into a table called a DataFrame.

### Step B – Choose the features and target

```python
X = df[feature_columns]
y = df["final_marks"]
```

`X` contains the five pieces of student information. `y` contains the actual final marks.

### Step C – Split the examples

```python
train_test_split(X, y, test_size=0.25, random_state=42)
```

The program uses 75% of the rows to train the model and keeps 25% aside to test it.

### Step D – Train the model

```python
model.fit(X_train, y_train)
```

The model studies the examples in the training data and learns relationships between the features and final marks.

### Step E – Check its predictions

```python
predictions = model.predict(X_test)
```

The program predicts marks for the examples held aside for testing. It compares these predictions with the actual marks using Mean Absolute Error.

### Step F – Ask for a new prediction

The program asks you to enter a new student's information. It arranges those answers in the same five-column order used during training and passes them to:

```python
model.predict(new_student)
```

The result is the model's estimate of final marks.

## 6. Important things to understand

- The program reads the CSV and trains the model each time you run it.
- This beginner version does **not** save a model file. We are focusing on reading data, training, testing, and making an interactive prediction.
- A prediction is an estimate, not a guaranteed result.
- The small dataset is only for learning. A real project needs much more representative data and careful evaluation.

## 7. Try it yourself

1. Run the program and enter different student details.
2. Open `students.csv` and inspect the rows.
3. Add a new student row with all six values.
4. Run the program again. The new row will be included in training/testing.
5. Change one input at a time and observe how the prediction changes.

**Learning goal:** Understand how a CSV file becomes training data, how Scikit-learn learns from it, and how a Python program can ask a user for new information and return a prediction.
