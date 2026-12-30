# Lesson 1: The Perceptron

**Goal:** see how a straight line can separate two groups, and how a computer moves that line by itself.

The perceptron is not logistic regression. It is a simpler idea that makes logistic regression much easier to understand.

## Run it first

```bash
python perceptron_demo.py
```

Close each graph to go to the next one. Then read on to see what happened.

| Before training | After training |
|---|---|
| ![The line passes through both not-placed students](../images/perceptron_before.png) | ![The line separates the two groups](../images/perceptron_after.png) |

## 1. The data

| Student | CGPA (`x1`) | IQ score (`x2`) | Placed? (`y`) |
|---|---:|---:|---:|
| 1 | 6 | 7 | 1 |
| 2 | 7 | 8 | 1 |
| 3 | 2 | 3 | 0 |
| 4 | 3 | 2 | 0 |

In this lesson the IQ score is on a simple 0 to 10 scale, to keep the arithmetic easy. Lessons 2 and 3 use normal IQ values such as 110.

## 2. How it predicts

First it calculates a score called `z`:

```math
z = w_0 + w_1 x_1 + w_2 x_2
```

- If `z` is 0 or more, predict `1` (placed).
- If `z` is less than 0, predict `0` (not placed).

The **decision boundary** is the line where `z` is exactly 0. Different weights give a different line.

## 3. How it learns

It looks at one student at a time. If the prediction is correct, it changes nothing. If it is wrong, it moves the line a little:

```math
w_{new} = w_{old} + \text{learning rate} \times (\text{actual} - \text{predicted}) \times x
```

| Actual | Predicted | Error | What happens |
|---:|---:|---:|---|
| 1 | 1 | 0 | Nothing |
| 0 | 0 | 0 | Nothing |
| 1 | 0 | +1 | Weights go up, so this student's score goes up |
| 0 | 1 | -1 | Weights go down, so this student's score goes down |

(The weights go up or down like this because our features are positive numbers.)

**Why do we add a 1 to each student?** The code turns `[2, 3]` into `[1, 2, 3]`. The extra 1 belongs to `w0`, so one formula can update all three weights.

## 4. Follow one update by hand

The program starts with weights `[-5, 1, 1]`. Students 1 and 2 are already correct. Student 3 is the first mistake:

```text
Student 3:  x = [1, 2, 3]     actual = 0

z = (-5 * 1) + (1 * 2) + (1 * 3) = 0
z is 0 or more, so predicted = 1       WRONG

error = actual - predicted = 0 - 1 = -1

w0 = -5 + 0.1 * (-1) * 1 = -5.1
w1 =  1 + 0.1 * (-1) * 2 =  0.8
w2 =  1 + 0.1 * (-1) * 3 =  0.7
```

Check it again with the new weights:

```text
z = -5.1 + (0.8 * 2) + (0.7 * 3) = -1.4
z is less than 0, so predicted = 0     CORRECT
```

Find the same numbers in your terminal output.

## 5. When does it stop?

It stops when it goes through all the students without a mistake. This is called **convergence**.

If a straight line can separate the groups, the perceptron always gets there in the end. If no straight line can, it would go on forever, so the code has a limit called `MAX_EPOCHS`.

## 6. Experiments

Change the values at the top of `perceptron_demo.py`. Guess what will happen **before** you run it.

**A.** Set `LEARNING_RATE = 0.5`. What changes?

<details><summary>Answer</summary>

Each correction is bigger. It now needs 3 epochs instead of 2, and ends at `[-6, 0.5, 0.5]`. That is a different line, but it also separates the groups. More than one line can be correct.
</details>

**B.** Set the learning rate back to `0.1` and use `START_WEIGHTS = [5.0, -1.0, -1.0]`. This starts with the opposite idea: low marks mean placed.

<details><summary>Answer</summary>

It still finds a line, but needs 66 epochs. A bad start costs time. Graphs appear only for the first 5 updates, so you do not have to close dozens of windows.
</details>

**C.** Undo B. Add a student who breaks the pattern: `[6.5, 7.5]` with label `0`. Add the row to `X` and the label to `y`.

<details><summary>Answer</summary>

This student sits exactly between two placed students, so no straight line works. The program stops at 100 epochs, still making mistakes.
</details>

## 7. What is missing?

The perceptron only says yes or no. A student just over the line and a student far beyond it get the same answer. We would like to know **how sure** the model is.

## Check yourself

1. What is the decision boundary?
2. Why did students 1 and 2 not change the weights?
3. What does the learning rate control?

<details><summary>Answers</summary>

1. The line where `z = 0`, where the prediction switches between 0 and 1.
2. They were predicted correctly, so the error was 0.
3. How big each correction to the weights is.
</details>

**Next:** [Lesson 2: Logistic regression from scratch](../2_logistic_from_scratch/)
