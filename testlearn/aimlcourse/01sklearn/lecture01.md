# Scikit-learn (sklearn) – Complete Beginner to Advanced Guide

## Learn Machine Learning from Zero Using Python

**Target Audience:** Absolute Beginners  
**Level:** Zero to Advanced  
**Programming Language:** Python  
**Library:** Scikit-learn  
**Approach:** Learn slowly, understand every step, and practice with real examples.

---

# PART 1: Before Starting – What Are We Learning?

## 1. What is Machine Learning?

Imagine you own a school.

Every year, students take examinations. You have information about previous students:

- How many hours they studied.
- How many classes they attended.
- How many assignments they completed.
- What marks they received in previous examinations.
- What marks they received in the final examination.

Now imagine someone gives you information about a new student.

They ask:

**Can you predict how many marks this student might get in the final examination?**

You might look at previous students and try to understand a pattern.

For example:

| Student | Study Hours | Attendance | Final Marks |
|---|---:|---:|---:|
| A | 2 | 50% | 35 |
| B | 4 | 65% | 50 |
| C | 6 | 80% | 70 |
| D | 8 | 90% | 88 |
| E | 10 | 95% | 95 |

You notice something interesting:

Students who study more and attend more classes generally receive better marks.

Can a computer learn this pattern?

**Yes! This is the basic idea behind Machine Learning.**

Instead of manually writing every possible condition, we provide examples to the computer. It learns patterns from those examples and uses them to make predictions.

## 2. What is Scikit-learn?

Scikit-learn is a Python library that helps us build Machine Learning programs.

Think of it this way:

- Python is the language we use.
- Scikit-learn provides ready-made tools.
- Our data contains examples.
- A Machine Learning model learns patterns from those examples.
- We use the trained model to make predictions.

Scikit-learn is commonly written as `sklearn` in Python programs.

We use it for:

1. Predicting house prices.
2. Predicting student marks.
3. Detecting spam emails.
4. Predicting whether a customer will leave a company.
5. Grouping similar customers.
6. Detecting unusual transactions.

## 3. What Will We Build?

Throughout this course, we will create a Student Marks Prediction project.

Our goal is simple:

Give the computer information about a student and predict their final examination marks.

Our input information will be:

- Study hours.
- Attendance percentage.
- Previous examination marks.
- Assignments completed.
- Sleep hours.

Our expected output:

Predicted final marks.

---

# PART 2: Prepare Your Python Environment

## 4. What Do We Need?

Before learning Scikit-learn, we need Python installed.

We will use:

- Python: To write programs.
- VS Code: To write and execute programs.
- Jupyter Notebook: To experiment with Machine Learning.
- Scikit-learn: To build Machine Learning models.
- Pandas: To work with tabular data.
- NumPy: To perform numerical calculations.

Don't worry about understanding all these libraries now. We will introduce them when required.

## 5. Check Python Installation

Open your terminal.

Execute:

```bash
python3 --version
```

Expected output:

```text
Python 3.x.x
```

If Python is not installed, install it from:

https://www.python.org/downloads/

## 6. Create a Learning Folder

Create a project directory:

```bash
mkdir sklearn-learning
cd sklearn-learning
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

What is a virtual environment?

Imagine you have two different Python projects.

One project requires one version of a library, while another project requires a different version.

A virtual environment keeps the libraries for each project separate.

You do not need to worry about this much. Just activate it before starting your practicals.

## 7. Install Required Libraries

Execute:

```bash
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

Check Scikit-learn:

```bash
python -c "import sklearn; print(sklearn.__version__)"
```

If you see a version number, Scikit-learn is installed.

Start Jupyter:

```bash
jupyter notebook
```

---

# PART 3: Understand Data Before Machine Learning

## 8. What Is Data?

Data means information.

Consider this example:

| Name | Age | Study Hours | Marks |
|---|---:|---:|---:|
| Rahul | 20 | 3 | 45 |
| Amit | 21 | 5 | 60 |
| Priya | 20 | 7 | 78 |
| Neha | 22 | 9 | 90 |

Each horizontal line represents one student.

Each vertical column represents one type of information.

We need to understand two important ideas.

### Rows

A row represents one record or one example.

For example, Rahul's complete information is one row.

### Columns

A column represents one type of information.

For example, Study Hours is a column.

## 9. What Are Features?

Features are the information we give to a Machine Learning model to help it make a prediction.

In our example:

- Age.
- Study Hours.

These are features.

## 10. What Is a Target?

The target is the information we want the computer to predict.

In our example:

- Marks.

Marks is the target.

Remember:

**Features = Information given to the model.**

**Target = Information we want the model to predict.**

## 11. Understand X and y

In Scikit-learn, you will frequently see two variables:

```python
X = student information
y = student marks
```

Usually:

- `X` contains features.
- `y` contains the target.

Example:

```python
X = [
    [20, 3],
    [21, 5],
    [20, 7],
    [22, 9]
]

y = [45, 60, 78, 90]
```

Why is X written using double square brackets?

Because X contains multiple rows and multiple columns.

Why is y written using single square brackets?

Because it contains one target value for each student.

---

# PART 4: Your First Python Program with Scikit-learn

## 12. Create Your First Dataset

Create a file:

```text
first_model.py
```

Write:

```python
X = [
    [2],
    [4],
    [6],
    [8],
    [10]
]

y = [20, 40, 60, 80, 100]

print(X)
print(y)
```

Run:

```bash
python first_model.py
```

What does this data tell us?

- 2 hours of study gives 20 marks.
- 4 hours of study gives 40 marks.
- 6 hours of study gives 60 marks.
- 8 hours of study gives 80 marks.
- 10 hours of study gives 100 marks.

There is a simple relationship between study hours and marks.

Can we teach a computer to understand this relationship?

Let's try!

## 13. Build Your First Machine Learning Model

Update `first_model.py`:

```python
from sklearn.linear_model import LinearRegression

X = [
    [2],
    [4],
    [6],
    [8],
    [10]
]

y = [20, 40, 60, 80, 100]

# Create the model
model = LinearRegression()

# Teach the model using our data
model.fit(X, y)

# Give a new value
prediction = model.predict([[5]])

print("Predicted Marks:", prediction)
```

Run:

```bash
python first_model.py
```

Expected result:

```text
Predicted Marks: [50.]
```

Congratulations!

You have trained your first Machine Learning model.

Let's understand what happened.

### What is LinearRegression?

It is a Machine Learning method that tries to understand the relationship between numbers.

### What is model = LinearRegression()?

We are creating an empty model that is ready to learn.

### What is fit()?

`fit()` teaches the model using our existing examples.

Think of it as a teacher explaining previous examples to a student.

### What is predict()?

`predict()` asks the trained model to make a prediction using new information.

In our example, we provided 5 study hours.

The model predicted 50 marks.

---

# PART 5: Understand the Machine Learning Process

## 14. The Complete Learning Process

Almost every supervised Machine Learning project follows this general process:

```text
Collect Data
     |
     v
Understand Data
     |
     v
Separate Features and Target
     |
     v
Split Data
     |
     v
Choose a Model
     |
     v
Train the Model
     |
     v
Make Predictions
     |
     v
Check Performance
     |
     v
Improve the Model
```

Let's understand every step.

## 15. What Is Training Data?

Training data is the information we provide to the computer so it can learn patterns.

For example, we give the model information about 80 students.

It studies their information and learns the relationship between study hours and marks.

## 16. What Is Testing Data?

Suppose we have information about 100 students.

We use:

- 80 students to teach the model.
- 20 students to test the model.

Why?

Because we want to check whether the model can make predictions for students it has not already learned from.

This is important.

If we only test the model using information it has already seen, we may get a misleading idea of its performance.

## 17. What Is train_test_split()?

Before training a Machine Learning model, we need to understand how to divide our dataset.

Imagine we have information about 10 students:

- How many hours they studied.
- How many marks they received.

We want to teach a computer to understand the relationship between study hours and marks.

But how will we know whether the computer has learned properly?

We need to test it using information it has not seen during training.

This is why we use `train_test_split()`.

---

## 2. Imagine You Are a Teacher

You have 10 students.

| Student | Study Hours (X) | Marks (y) |
|---|---:|---:|
| A | 2 | 20 |
| B | 3 | 30 |
| C | 4 | 40 |
| D | 5 | 50 |
| E | 6 | 60 |
| F | 7 | 70 |
| G | 8 | 80 |
| H | 9 | 90 |
| I | 10 | 100 |
| J | 11 | 110 |

You want to teach a computer how study hours relate to marks.

But instead of giving all 10 students to the computer for learning, we divide them into two groups.

## 3. Divide the Dataset into Two Groups

**Group 1: Training Data**

We give 80% of the information to the computer.

The computer studies this information and learns patterns.

**Group 2: Testing Data**

We keep 20% of the information aside.

After training, we use this information to check whether the computer can predict correctly.

For our 10 students:

| Group | Percentage | Number of Students |
|---|---:|---:|
| Training | 80% | 8 |
| Testing | 20% | 2 |
| Total | 100% | 10 |

The important idea:

**Training data teaches the computer. Testing data checks the computer.**

---

## 4. Why Do We Need This Split?

Imagine you give all 10 students to the computer.

The computer learns from all 10 students.

Then you ask it to predict marks for those same 10 students.

It may perform very well because it has already seen their information.

But what happens when a completely new student comes?

Will the computer predict correctly?

We need to check whether the model can make predictions for information it has not seen before.

Therefore, we keep some data separate for testing.

---

## 5. What Is train_test_split()?

Scikit-learn provides a ready-made function called `train_test_split()`.

It helps us divide our dataset into training and testing groups.

Import it:

```python
from sklearn.model_selection import train_test_split
```

Let's create our dataset:

```python
X = [
    [2], [3], [4], [5], [6],
    [7], [8], [9], [10], [11]
]

y = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
```

Remember:

- `X` contains study hours.
- `y` contains actual marks.

Now divide the dataset:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

---

## 6. Understand test_size=0.2

```python
test_size=0.2
```

This means 20% of the dataset is reserved for testing.

We have 10 students.

Calculation:

```text
Total Students = 10

Testing = 10 × 0.20 = 2

Training = 10 - 2 = 8
```

Therefore:

- 8 students are used for training.
- 2 students are used for testing.

You can also use:

```python
test_size=0.3
```

This means:

- 30% testing.
- 70% training.

Or:

```python
test_size=0.1
```

This means:

- 10% testing.
- 90% training.

---

## 7. Understand random_state=42

```python
random_state=42
```

Imagine you divide the students into two groups today.

Tomorrow, you execute the same program again.

Without a fixed random state, the computer may select different students for training and testing.

`random_state=42` helps us get the same split every time we run the same code with the same dataset and settings.

Why 42?

It is simply an example number.

You can also use:

```python
random_state=10
```

Or:

```python
random_state=100
```

The important point is that we use a fixed integer to make the split reproducible.

---

## 8. Understand the Four Output Variables

Look at this line:

```python
X_train, X_test, y_train, y_test
```

Why are there four variables?

Because we are dividing both the input information and the actual answers.

| Variable | Meaning |
|---|---|
| X_train | Study hours used for learning |
| X_test | Study hours kept for testing |
| y_train | Actual marks used for learning |
| y_test | Actual marks kept for testing |

Let's understand each one.

### X_train

Contains study hours of the students selected for training.

### y_train

Contains the actual marks of those same training students.

### X_test

Contains study hours of the students selected for testing.

### y_test

Contains the actual marks of those same testing students.

**Important:** The function keeps the correct study-hours and marks pairs together while splitting the data.

---

## 9. Visualize the Complete Process

```text
             ORIGINAL DATASET
             10 STUDENTS
                  |
                  |
                  v
          train_test_split()
                  |
          -------------------
          |                 |
          v                 v
    TRAINING DATA       TESTING DATA
       80%                 20%
     8 Students          2 Students
          |                 |
          v                 |
    model.fit()             |
          |                 |
          v                 |
     TRAINED MODEL          |
          |                 |
          v                 v
       model.predict(X_test)
                  |
                  v
          PREDICTED MARKS
                  |
                  v
       COMPARE WITH y_test
                  |
                  v
         CHECK PERFORMANCE
```

---

## 10. Complete Practical

Create a Python file:

```text
train_test_split_demo.py
```

Add this code:

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 1: Create dataset

X = [
    [2], [3], [4], [5], [6],
    [7], [8], [9], [10], [11]
]

y = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]


# Step 2: Divide dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Step 3: Display divided data

print("Training Inputs:", X_train)
print("Training Answers:", y_train)

print("Testing Inputs:", X_test)
print("Testing Answers:", y_test)


# Step 4: Create model

model = LinearRegression()


# Step 5: Train model using training data

model.fit(X_train, y_train)


# Step 6: Predict using testing data

predictions = model.predict(X_test)


# Step 7: Compare actual and predicted marks

print("Actual Marks:", y_test)
print("Predicted Marks:", predictions)
```

Execute:

```bash
python train_test_split_demo.py
```

---

## 11. What Happens After Splitting?

Now we understand the complete Machine Learning process.

### Step 1: Train the model

```python
model.fit(X_train, y_train)
```

The computer learns using the training students.

### Step 2: Predict using testing data

```python
predictions = model.predict(X_test)
```

We give the model the study hours of students it did not see during training.

### Step 3: Compare actual and predicted marks

```python
print("Actual Marks:", y_test)

print("Predicted Marks:", predictions)
```

For example:

```text
Actual Marks: [40, 90]

Predicted Marks: [40.0, 90.0]
```

We compare the two outputs to understand whether our model is performing well.

# PART 6: Build a Proper Machine Learning Model

## 18. Complete Example Using Training and Testing Data

Create:

```text
train_test_model.py
```

Code:

```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

X = [
    [2], [3], [4], [5], [6],
    [7], [8], [9], [10], [11]
]

y = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]

# Divide the data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

print("Actual Marks:", y_test)
print("Predicted Marks:", predictions)

# Check prediction errors
error = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", error)
```

Run:

```bash
python train_test_model.py
```

## 19. What Is Mean Absolute Error?

Suppose the actual marks are 80.

Your model predicts 75.

The difference is 5 marks.

Suppose another student actually receives 60 marks, but the model predicts 65.

The difference is also 5 marks.

Mean Absolute Error calculates the average size of these prediction differences.

Smaller errors generally mean better predictions.

---

# PART 7: Understand Different Types of Machine Learning

Before learning more algorithms, understand that Machine Learning problems are not all the same.

## 20. Regression

Regression is used when we want to predict a numerical value.

Examples:

- House price prediction.
- Student marks prediction.
- Monthly sales prediction.
- Temperature prediction.

Example:

```text
Input: House size = 1500 square feet

Output: Predicted price = ₹75,00,000
```

Algorithms to learn:

1. Linear Regression.
2. Decision Tree Regressor.
3. Random Forest Regressor.

## 21. Classification

Classification is used when we want to predict a category.

Examples:

- Email is spam or not spam.
- Customer will leave or stay.
- Loan application approved or rejected.
- Disease category prediction.

Example:

```text
Input: Email information

Output: Spam
```

Algorithms to learn:

1. Logistic Regression.
2. Decision Tree Classifier.
3. Random Forest Classifier.
4. K-Nearest Neighbors.
5. Support Vector Machine.
6. Naive Bayes.

## 22. Clustering

Clustering means grouping similar information together.

Imagine a shopping company has 1,000 customers.

It wants to group customers based on their shopping habits.

The computer can discover groups such as:

- Customers who purchase frequently.
- Customers who spend large amounts.
- Customers who purchase occasionally.

We are not providing predefined groups. The computer tries to discover groups from the data.

Algorithms to learn:

1. K-Means.
2. DBSCAN.
3. Hierarchical Clustering.

---

# PART 8: Learn Important Scikit-learn Tools

Once you understand the basic process, gradually learn these tools.

| Tool | Simple Explanation |
|---|---|
| LinearRegression | Predict numerical values |
| LogisticRegression | Predict categories |
| DecisionTree | Make predictions using decision rules |
| RandomForest | Combine multiple decision trees |
| KNeighbors | Predict using nearby examples |
| StandardScaler | Put numerical features on comparable scales |
| LabelEncoder | Convert categories into numbers |
| OneHotEncoder | Convert categories into separate numerical columns |
| SimpleImputer | Fill missing information |
| train_test_split | Divide data into training and testing |
| cross_val_score | Test a model across multiple data splits |
| GridSearchCV | Search for better model settings |
| Pipeline | Combine preparation and model steps |

Do not try to memorize everything.

We will learn each tool with a practical example.

---

# PART 9: Learn Pandas and NumPy for Machine Learning

## 23. Why Do We Need Pandas?

Imagine you receive an Excel file containing 10,000 students.

It is difficult to manually create Python lists for every student.

Pandas allows us to read and work with tabular data easily.

Example:

```python
import pandas as pd

data = {
    "study_hours": [2, 4, 6, 8],
    "attendance": [50, 60, 80, 90],
    "marks": [30, 45, 75, 90]
}

df = pd.DataFrame(data)

print(df)
```

Useful Pandas operations:

```python
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
```

Understand:

- `head()` displays the first few records.
- `tail()` displays the last few records.
- `shape` tells us how many rows and columns exist.
- `columns` displays column names.
- `info()` shows information about the dataset.
- `describe()` displays numerical summaries.

## 24. Why Do We Need NumPy?

NumPy helps us work with numerical information.

Example:

```python
import numpy as np

marks = np.array([50, 60, 70, 80, 90])

print("Average:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
```

We will learn NumPy basics before using it extensively in Machine Learning.

---

# PART 10: Data Preparation

Real-world data is not always clean.

For example:

| Student | Study Hours | Attendance | Marks |
|---|---:|---:|---:|
| A | 4 | 80 | 60 |
| B | 6 | 75 | 70 |
| C | Missing | 90 | 85 |
| D | 8 | Missing | 90 |

What happens when information is missing?

We need to prepare the data before training our model.

Important topics:

1. Missing values.
2. Duplicate records.
3. Incorrect values.
4. Text information.
5. Numerical information.
6. Data scaling.
7. Encoding categories.

## 25. Handling Missing Values

Scikit-learn provides SimpleImputer.

Example:

```python
import numpy as np
from sklearn.impute import SimpleImputer

data = [
    [4],
    [6],
    [np.nan],
    [8]
]

imputer = SimpleImputer(strategy="mean")

clean_data = imputer.fit_transform(data)

print(clean_data)
```

The missing value is replaced with the average of the available values.

## 26. Converting Text into Numbers

Suppose we have:

```text
Gender
Male
Female
Male
Female
```

A Machine Learning algorithm generally needs numerical inputs.

Scikit-learn provides tools such as OneHotEncoder to convert categories into numerical columns.

We will learn this using a practical dataset.

---

# PART 11: Model Evaluation

How do we know whether our model is performing well?

We need to evaluate it.

## 27. Regression Evaluation

For predicting numerical values, learn:

- Mean Absolute Error (MAE).
- Mean Squared Error (MSE).
- Root Mean Squared Error (RMSE).
- R-squared score.

## 28. Classification Evaluation

For predicting categories, learn:

- Accuracy.
- Precision.
- Recall.
- F1 Score.
- Confusion Matrix.

Example:

Suppose our email classifier checks 100 emails.

It identifies which emails are spam and which are genuine.

We compare its predictions against the actual answers to understand its performance.

---

# PART 12: Complete Student Marks Prediction Project

Now we will combine everything we have learned.

## 29. Project Objective

Create a Machine Learning application that predicts student examination marks.

### Input Information

- Study hours.
- Attendance percentage.
- Previous marks.
- Assignments completed.
- Sleep hours.

### Expected Output

Predicted final examination marks.

## 30. Project Folder Structure

```text
student-marks-prediction/
│
├── data/
│   └── students.csv
│
├── notebooks/
│   └── student_analysis.ipynb
│
├── src/
│   ├── train.py
│   └── predict.py
│
├── models/
│   └── student_model.pkl
│
├── requirements.txt
│
└── README.md
```

## 31. Create the Dataset

Create `data/students.csv`:

```csv
study_hours,attendance_percent,previous_marks,assignments_completed,sleep_hours,final_marks
2,50,35,3,5,40
3,55,40,4,6,45
4,60,45,5,6,52
5,65,55,6,7,62
6,70,60,7,7,68
7,75,65,8,8,75
8,80,75,9,8,85
9,90,85,10,8,92
```

This is a small teaching dataset. Real projects need more representative data.

## 32. Train the Model

Create `src/train.py`:

```python
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

import pickle

# Read the dataset
df = pd.read_csv("data/students.csv")

# Separate input information
X = df[
    [
        "study_hours",
        "attendance_percent",
        "previous_marks",
        "assignments_completed",
        "sleep_hours"
    ]
]

# Separate expected output
y = df["final_marks"]

# Divide data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

# Evaluate model
error = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", error)

# Save the trained model
with open("models/student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
```

Before running, create the models folder:

```bash
mkdir -p models
```

Run:

```bash
python src/train.py
```

## 33. Make a New Prediction

Create `src/predict.py`:

```python
import pickle
import pandas as pd

# Load trained model
with open("models/student_model.pkl", "rb") as file:
    model = pickle.load(file)

# New student information
student = pd.DataFrame(
    [[7, 85, 75, 9, 8]],
    columns=[
        "study_hours",
        "attendance_percent",
        "previous_marks",
        "assignments_completed",
        "sleep_hours"
    ]
)

# Make prediction
result = model.predict(student)

print("Predicted Final Marks:", result[0])
```

Run:

```bash
python src/predict.py
```

You have now created a complete basic Machine Learning workflow!

Note: The tiny teaching dataset is only for learning the process. Predictions from it are not reliable real-world estimates.

---

# PART 13: Save and Load Machine Learning Models

## 34. Why Do We Save a Model?

Imagine you spend 10 minutes training a model.

Tomorrow, you want to make another prediction.

Do you need to train it again?

Not necessarily.

We can save the trained model and load it whenever required.

Scikit-learn models can be saved using Python tools such as pickle or joblib.

We will explore:

- Saving models.
- Loading models.
- Reusing trained models.
- Model versioning.
- Model deployment basics.

Only load pickle files from trusted sources because loading an untrusted pickle file can execute malicious code.

---
