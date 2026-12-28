# Logistic Regression for Beginners

Learn how a computer can answer a yes/no question, in three small lessons with Python.

The question we use everywhere: **will this student get a placement (a job offer from campus)?** We look at two numbers, CGPA and IQ, and the model learns to answer yes (`1`) or no (`0`).

![A probability map learned by the model, next to a graph of its falling error](images/scratch_result.png)

*What you will build in Lesson 2. Left: the model's probability of placement for every CGPA and IQ. Right: its error going down as it learns.*

## Before you start

- **You need:** basic Python (variables, loops, functions) and Python 3.10 or newer.
- **You do not need:** any machine-learning knowledge. Every new word is explained when it first appears.

## Lessons

Do them in order. Each folder has a guide that opens when you click it.

| Lesson | You will learn | Code |
|---|---|---|
| [1. Perceptron](1_perceptron/) | How a line can separate two groups, and how it moves to fix mistakes | `perceptron_demo.py` |
| [2. Logistic regression from scratch](2_logistic_from_scratch/) | How to get a probability instead of only yes or no, and how the model learns | `logistic_regression_scratch.py` |
| [3. Logistic regression with scikit-learn](3_logistic_sklearn/) | How to do the same thing with a real library in a few lines | `logistic_regression_basic.py`, `logistic_regression_interactive.py` |

## Setup

**1. Get the code.** Click the green **Code** button on GitHub, choose **Download ZIP** and unzip it. If you use Git, clone the repository instead.

**2. Open a terminal in the project folder** (the one that contains `requirements.txt`).

**3. Create a virtual environment.** This keeps the project's libraries separate from the rest of your computer.

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**4. Install the libraries:**

```bash
python -m pip install -r requirements.txt
```

**5. Run the first lesson:**

```bash
cd 1_perceptron
python perceptron_demo.py
```

A graph opens. **Close the graph window to let the program continue.**

## The whole idea in one picture

```text
CGPA and IQ
    |
    v
Score:        z = w0 + w1 * CGPA + w2 * IQ
    |
    v
Sigmoid:      turns z into a probability from 0 to 1     (Lessons 2 and 3)
    |
    v
Threshold:    0.5 or more -> placed (1), less -> not placed (0)
```

"Learning" means finding good values for the weights `w0`, `w1` and `w2`.

## Words you will meet

| Word | Simple meaning |
|---|---|
| Feature | An input number, such as CGPA |
| Label | The known correct answer, `1` or `0` |
| Weight | A number that says how strongly a feature affects the score |
| Bias (`w0`) | A weight that is not tied to any feature; it shifts the line |
| Decision boundary | The line where the model switches from "no" to "yes" |
| Epoch | One full pass over the training data |
| Learning rate | How big each correction is |
| Loss | One number that says how wrong the model is; lower is better |

## Something not working?

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | Activate the virtual environment, then do step 4 again |
| `python` is not recognized or not found | Try `python3` (Mac/Linux) or `py` (Windows) |
| The program looks frozen | A graph window is open, maybe behind other windows. Close it |
| `can't open file ... No such file or directory` | Use `cd` to enter the lesson's folder first |
| PowerShell says running scripts is disabled | Use Command Prompt and run `.venv\Scripts\activate.bat` |
| No graph appears | Run it on your own computer, not on a remote server without a screen |

## Please note

The students in this project are made up, and there are only three or four of them. That is enough to see how the method works, but not to predict anything about real people.
