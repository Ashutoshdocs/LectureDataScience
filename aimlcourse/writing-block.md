# Scikit-learn – Lesson 2
# Saving, Loading, Reusing, Versioning and Deploying Machine Learning Models

**Level:** Absolute Beginner  
**Prerequisite:** Completed Lesson 1 – First Machine Learning Model  
**Technology:** Python, Scikit-learn, Pickle, Joblib, Flask

---

# 1. What Are We Learning Today?

In our previous lesson, we created a Student Marks Prediction model.

We gave information to the computer:

- Study hours.
- Attendance percentage.
- Previous marks.
- Assignments completed.
- Sleep hours.

The computer learned patterns and predicted final examination marks.

We used:

```python
model.fit(X_train, y_train)
```

And:

```python
model.predict(X_test)
```

But now imagine something.

Today, we train our model successfully.

Tomorrow, we start our Python program again.

Do we need to train the model again?

What if training takes 30 minutes?

What if we want another application to use our trained model?

What if we want to maintain an old model and a new model?

What if we want to make predictions through a website?

These are the problems we will solve in this lesson.

# PART 1: Understand Why We Save Models

## 2. What Happens When We Train a Model?

Consider this program:

```python
from sklearn.linear_model import LinearRegression

X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

model = LinearRegression()

model.fit(X, y)

print(model.predict([[5]]))
```

Output:

```text
[50.]
```

The model learned the relationship between study hours and marks.

But there is one problem.

When the Python program finishes, the model object created in that program is no longer available to the next execution.

We need a way to preserve the trained model.

That is why we save it.

## 3. Real-Life Example

Imagine a teacher.

1. The teacher studies previous student results.
2. The teacher understands the relationship between study hours and marks.
3. The teacher remembers what was learned.
4. The teacher uses that knowledge to predict marks for new students.

In Machine Learning:

| Real Life | Machine Learning |
|---|---|
| Teacher learns | Model training |
| Teacher's learned knowledge | Trained model |
| Preserve learned knowledge | Save model |
| Recall learned knowledge | Load model |
| Predict for a new student | model.predict() |

The saved model contains what the algorithm learned during training.

# PART 2: Understand Pickle

## 4. What Is Pickle?

Pickle is a Python library used to save Python objects into files and load them later.

Think of it as saving your work into a file so that you can continue using it tomorrow.

We can use Pickle to save our trained Scikit-learn model.

For example:

```text
student_model.pkl
```

The `.pkl` file stores the serialized model object.

You do not need to understand serialization deeply right now.

Just remember:

**Pickle converts a Python object into a file that can be loaded again.**

## 5. Save Your First Machine Learning Model

Create a file:

```text
save_model.py
```

Code:

```python
from sklearn.linear_model import LinearRegression
import pickle

# Training information
X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Save trained model
with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
```

Run:

```bash
python save_model.py
```

Expected output:

```text
Model saved successfully!
```

Now check your folder:

```bash
ls
```

You should see:

```text
save_model.py
student_model.pkl
```

Congratulations!

You have saved your first trained Machine Learning model.

## 6. Understand the Code Slowly

Let's understand the important lines.

### Step 1: Import Pickle

```python
import pickle
```

We are importing the library that helps us save and load Python objects.

### Step 2: Open a File

```python
with open("student_model.pkl", "wb") as file:
```

What does `open()` do?

It opens a file.

What does `wb` mean?

- `w` means write.
- `b` means binary.

Why binary?

Because the trained model is stored as serialized binary data, not as an ordinary readable text document.

### Step 3: Save the Model

```python
pickle.dump(model, file)
```

This saves the trained model into the file.

Think of it as putting the trained model into a storage box.

# PART 3: Load a Previously Saved Model

## 7. Why Do We Need to Load a Model?

Yesterday, we trained and saved the model.

Today, we want to predict marks for another student.

Do we need to repeat the training?

No!

We can directly load the saved model.

Create:

```text
load_model.py
```

Code:

```python
import pickle

# Open previously saved model
with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

print("Model loaded successfully!")

# Predict marks for a new student
result = model.predict([[7]])

print("Predicted Marks:", result[0])
```

Run:

```bash
python load_model.py
```

Expected output:

```text
Model loaded successfully!
Predicted Marks: 70.0
```

Notice something important.

We did not write:

```python
model.fit(X, y)
```

Why?

Because we already trained the model yesterday.

Today, we simply loaded the trained model and reused it.

## 8. Understand rb

```python
with open("student_model.pkl", "rb") as file:
```

- `r` means read.
- `b` means binary.

We are opening the previously saved model in reading mode.

## 9. Understand pickle.load()

```python
model = pickle.load(file)
```

This retrieves the previously saved model object.

After loading, we can use:

```python
model.predict([[7]])
```

Just like we used the original trained model.

# PART 4: Understand the Complete Workflow

## 10. Training and Prediction Are Different Activities

This is one of the most important concepts in Machine Learning.

Training:

```text
Training Dataset
       |
       v
Create Model
       |
       v
model.fit()
       |
       v
Trained Model
       |
       v
Save as student_model.pkl
```

Prediction:

```text
student_model.pkl
       |
       v
Load Saved Model
       |
       v
model.predict()
       |
       v
Predicted Marks
```

Training and prediction do not need to happen in the same program.

In real companies, training may happen separately from the application that makes predictions.

# PART 5: Use Joblib to Save Models

## 11. What Is Joblib?

Joblib is another Python library commonly used to save and load Scikit-learn models.

It is particularly convenient for models containing large numerical arrays.

Install it:

```bash
pip install joblib
```

Save a model:

```python
from sklearn.linear_model import LinearRegression
import joblib

X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

model = LinearRegression()

model.fit(X, y)

joblib.dump(model, "student_model.joblib")

print("Model saved!")
```

Load the model:

```python
import joblib

model = joblib.load("student_model.joblib")

result = model.predict([[5]])

print("Predicted Marks:", result[0])
```

## 12. Pickle vs Joblib

| Pickle | Joblib |
|---|---|
| Python standard library | External Python package |
| Saves Python objects | Saves Python objects |
| Works with Scikit-learn models | Commonly used with Scikit-learn models |
| Uses dump() and load() | Uses dump() and load() |

Both are useful.

For this lesson, we will continue using Joblib.

**Important security rule:** Only load model files from trusted sources. Pickle and Joblib files can execute malicious code during loading. Also, load models using compatible library versions.

# PART 6: Reuse a Trained Model in Another Application

## 13. Understand Model Reusability

Imagine your company has trained a student marks prediction model.

Now three different applications want to use it:

1. A school website.
2. A student mobile application.
3. An internal school management system.

Do all three applications need to train the model separately?

No!

They can all use the same saved model through an appropriate shared service or deployment.

For our practical, we will create two separate Python programs.

```text
student-project/
│
├── train.py
├── predict.py
└── student_model.joblib
```

### train.py

```python
from sklearn.linear_model import LinearRegression
import joblib

X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

model = LinearRegression()

model.fit(X, y)

joblib.dump(model, "student_model.joblib")

print("Training completed and model saved!")
```

### predict.py

```python
import joblib

model = joblib.load("student_model.joblib")

study_hours = 7

result = model.predict([[study_hours]])

print("Study Hours:", study_hours)
print("Predicted Marks:", result[0])
```

Run the training program:

```bash
python train.py
```

Now run the prediction program:

```bash
python predict.py
```

Notice that the prediction program does not need the original training dataset.

It only needs the saved trained model and the correctly formatted input.

# PART 7: Model Versioning

## 14. What Is Model Versioning?

Imagine you work for a company.

You trained your first model last month.

You named it:

```text
student_model.pkl
```

After collecting more student data, you trained another model.

The new model may perform better.

What should you do?

Should you overwrite the old model?

Not necessarily.

What if the new model performs worse?

What if you need to return to the old model?

This is why we maintain model versions.

Model versioning means keeping track of different trained versions of a model.

## 15. Example of Model Versions

Consider:

```text
models/
│
├── student_model_v1.joblib
├── student_model_v2.joblib
├── student_model_v3.joblib
└── current_model.joblib
```

Explanation:

| Model | Meaning |
|---|---|
| v1 | First trained model |
| v2 | Model trained with updated data |
| v3 | Another improved version |
| current_model | Model currently selected for use |

Suppose:

- Version 1 has an MAE of 8.
- Version 2 has an MAE of 5.
- Version 3 has an MAE of 3.

Lower MAE is better in this comparison.

We might choose version 3 if it also performs well on appropriate validation and test data.

## 16. Practical: Save Multiple Model Versions

Create:

```text
train_versions.py
```

Code:

```python
from sklearn.linear_model import LinearRegression
import joblib
import os

os.makedirs("models", exist_ok=True)

X = [[2], [4], [6], [8], [10]]
y = [20, 40, 60, 80, 100]

model = LinearRegression()

model.fit(X, y)

# Save version 1
joblib.dump(model, "models/student_model_v1.joblib")

print("Version 1 saved successfully!")
```

Now imagine we collect additional data.

Update the dataset:

```python
X = [[2], [4], [6], [8], [10], [12]]
y = [20, 40, 60, 80, 100, 120]
```

Train another model:

```python
model = LinearRegression()

model.fit(X, y)

joblib.dump(model, "models/student_model_v2.joblib")

print("Version 2 saved successfully!")
```

Now we have two versions.

In production systems, we also record details such as:

- Training date.
- Dataset version.
- Algorithm.
- Evaluation results.
- Python version.
- Scikit-learn version.
- Model file location.

## 17. Why Do Companies Need Model Versioning?

Imagine an online bank uses a Machine Learning model to identify suspicious transactions.

The company updates its model.

After deployment, the new model starts producing too many incorrect alerts.

What can the company do?

It can investigate the issue and potentially roll back to the previously approved model.

This is one reason model versioning is important.

For larger projects, teams use model registries and experiment tracking tools.

Examples include:

- MLflow.
- Azure Machine Learning.
- Weights & Biases.

We will explore MLflow in a separate practical.

# PART 8: Model Deployment Basics

## 18. What Is Model Deployment?

Until now, we have executed Python programs in a terminal.

But imagine a school principal wants to use our model.

The principal does not know Python.

They do not want to open a terminal and execute:

```bash
python predict.py
```

They want a simple website.

They enter:

```text
Study Hours: 7
```

They click:

```text
Predict Marks
```

The website displays:

```text
Predicted Marks: 70
```

How can we make this happen?

We deploy our trained model.

## 19. Understand Deployment Using a Real-Life Example

Think about a restaurant.

The chef prepares food in the kitchen.

Customers do not enter the kitchen to prepare their own food.

They place an order and receive the prepared food.

Similarly:

- Training is like preparing the model.
- Deployment is like making the model available.
- User input is like placing an order.
- Prediction is like receiving the result.

Deployment allows other applications or users to access the model.

## 20. Understand API

API stands for Application Programming Interface.

For now, understand it as a way for two applications to communicate.

Example:

A website sends student information to a Python application.

The Python application uses our trained model.

It sends the predicted marks back to the website.

```text
Website
   |
   | Student Information
   v
Python API
   |
   v
Loaded ML Model
   |
   v
Prediction
   |
   v
Python API
   |
   v
Website Displays Marks
```

We will use Flask to build a simple API.

# PART 9: Deploy Your Model Using Flask

## 21. Install Flask

Flask is a Python framework used to create web applications and APIs.

Install:

```bash
pip install flask
```

Our project structure:

```text
student-project/
│
├── train.py
├── predict.py
├── app.py
│
└── models/
    └── student_model_v1.joblib
```

First, ensure that you have trained and saved your model.

## 22. Create the API Application

Create:

```text
app.py
```

Code:

```python
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load model once when the application starts
model = joblib.load("models/student_model_v1.joblib")


@app.route("/")
def home():
    return "Student Marks Prediction API is Running!"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    study_hours = data["study_hours"]

    prediction = model.predict([[study_hours]])

    return jsonify({
        "study_hours": study_hours,
        "predicted_marks": float(prediction[0])
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
```

## 23. Start the Application

Execute:

```bash
python app.py
```

Expected output:

```text
Running on http://127.0.0.1:5000
```

Open your browser:

```text
http://127.0.0.1:5000
```

You should see:

```text
Student Marks Prediction API is Running!
```

Congratulations!

Your Machine Learning model is now accessible through a web application.

## 24. Send a Prediction Request

We need to send student information to our API.

Open another terminal and execute:

```bash
curl -X POST http://127.0.0.1:5000/predict \
-H "Content-Type: application/json" \
-d '{"study_hours": 7}'
```

Expected response:

```json
{
    "study_hours": 7,
    "predicted_marks": 70.0
}
```

What happened?

1. We sent 7 study hours.
2. Flask received the information.
3. Flask passed it to the loaded model.
4. The model predicted the marks.
5. Flask returned the result as JSON.

Our model is now being used through an API.

**Note:** This is a local learning demonstration. A production application needs input validation, proper error handling, security, authentication where appropriate, monitoring and a production-ready web server.

# PART 10: Understand Where We Can Deploy Models

## 25. Different Deployment Options

A trained Scikit-learn model can be used in different environments.

| Deployment Option | Simple Explanation |
|---|---|
| Local Python application | Run predictions on your computer |
| Flask API | Allow other applications to request predictions |
| FastAPI | Build a modern Python API |
| Docker | Package the application and its dependencies |
| Azure VM | Run the application on a virtual machine |
| Azure App Service | Host the web application |
| Azure Machine Learning | Manage Machine Learning training and deployment workflows |

## 26. Understand Docker Deployment

Imagine your application works on your laptop.

But when you move it to another computer, it fails because some Python libraries are missing.

Docker helps package the application and its dependencies into a container image.

A simplified architecture:

```text
Trained Model
      |
      v
Python Application
      |
      v
Docker Image
      |
      v
Docker Container
      |
      v
Users Access API
```

We will create a complete Docker deployment practical in a separate lesson.

## 27. Understand Azure Deployment

Since we are learning Machine Learning, let's understand how this fits into Azure.

One possible architecture:

```text
Developer
    |
    v
Train Model Using Scikit-learn
    |
    v
Save Model Artifact
    |
    v
Store Model and Application Files
    |
    v
Deploy Python API
    |
    v
Azure App Service / Azure VM
    |
    v
Users Access Prediction API
```

Azure Machine Learning also provides capabilities for model management, deployment and monitoring.

We will learn this architecture through a separate Azure practical.

---

# PART 11: Complete Project Folder Structure

After completing this lesson, our project should look like:

```text
student-marks-prediction/
│
├── data/
│   └── students.csv
│
├── models/
│   ├── student_model_v1.joblib
│   └── student_model_v2.joblib
│
├── src/
│   ├── train.py
│   ├── predict.py
│   └── app.py
│
├── requirements.txt
│
└── README.md
```

Create `requirements.txt`:

```text
scikit-learn
pandas
numpy
joblib
flask
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

# PART 12: Practical Assignments

Complete these exercises yourself.

## Assignment 1: Save a Model

- Train a Linear Regression model.
- Save it using Joblib.
- Confirm that the file exists.

## Assignment 2: Load a Model

- Create another Python file.
- Load the saved model.
- Predict marks for 5 study hours.
- Do not train the model again.

## Assignment 3: Model Reusability

- Create a training program.
- Create a separate prediction program.
- Make sure the prediction program works without the training dataset.

## Assignment 4: Model Versioning

- Train version 1.
- Train version 2 using additional data.
- Save both models separately.
- Load each model and compare their predictions.

## Assignment 5: Model Deployment

- Create a Flask application.
- Load the saved model.
- Create a `/predict` API.
- Send student information using curl.
- Receive predicted marks.

---

# PART 13: Interview Questions

1. Why do we save a trained Machine Learning model?
2. What is Pickle?
3. What is Joblib?
4. What is the difference between pickle.dump() and pickle.load()?
5. What is the difference between model.fit() and model.predict()?
6. Why do we load a model instead of training it every time?
7. What is model versioning?
8. Why should we maintain different model versions?
9. What is model deployment?
10. What is an API?
11. How does Flask help in Machine Learning deployment?
12. Can multiple applications use one trained model?
13. What is a model artifact?
14. What is the role of Docker in deployment?
15. How can we deploy a Scikit-learn model in Azure?

---

# PART 14: Final Understanding

Let's summarize the complete journey.

| Step | What Happens |
|---|---|
| 1 | Collect student data |
| 2 | Create a Machine Learning model |
| 3 | Train using model.fit() |
| 4 | Save the trained model |
| 5 | Load the model later |
| 6 | Reuse it for new predictions |
| 7 | Maintain multiple model versions |
| 8 | Create an API using Flask |
| 9 | Allow users to access predictions |
| 10 | Deploy the application to a server or cloud |

## Remember This

Training a Machine Learning model is only one part of the complete process.

In real-world applications, we also need to save, maintain, reuse and deploy trained models.

**The goal is not just to train a model. The goal is to make that model useful to real users.**

End of Lesson 2.