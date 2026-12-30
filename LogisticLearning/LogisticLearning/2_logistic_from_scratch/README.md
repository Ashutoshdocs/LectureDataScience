# Lesson 2: Logistic Regression from Scratch

**Goal:** predict a *probability* ("91% likely to be placed") instead of only yes or no, and see every calculation behind it.

Despite its name, logistic **regression** is used here for **classification**: choosing between two classes.

## Run it first

```bash
python logistic_regression_scratch.py
```

1. It trains on three students and shows a graph. Close the graph.
2. It asks if you want to add a student. Type `n` for now.
3. It asks for a new student. Try CGPA `6.5` and IQ `105`. You should get **90.7%**.

![Probability map on the left, falling loss on the right](../images/scratch_result.png)

**How to read the graph**

- **Left:** blue areas mean "probably placed" and orange areas mean "probably not placed". The black line is the boundary, where the probability is 0.5.
- **Right:** the loss, meaning how wrong the model is. It falls as the model learns.

## 1. Score, as in Lesson 1

```math
z = w_0 + w_1 x_1 + w_2 x_2
```

`z` can be any number, such as -8 or 25, so it is not a probability yet.

## 2. Sigmoid: turn the score into a probability

```math
p = \frac{1}{1 + e^{-z}}
```

![S-shaped sigmoid curve](../images/sigmoid.png)

| `z` | -5 | -2 | 0 | 2 | 5 |
|---|---:|---:|---:|---:|---:|
| probability | 0.007 | 0.119 | 0.500 | 0.881 | 0.993 |

A very negative score gives almost 0. A very positive score gives almost 1. A score of 0 gives exactly 0.5, which means "not sure".

## 3. Threshold: turn the probability into a class

If the probability is 0.5 or more, predict placed. Otherwise predict not placed. You can choose a different threshold.

## 4. Loss: how wrong are we?

The loss used here is called **binary cross-entropy**. For a student who **was** placed:

| Model said | Loss | Meaning |
|---:|---:|---|
| 0.99 | 0.01 | Sure and right: almost no penalty |
| 0.50 | 0.69 | Not sure: medium penalty |
| 0.01 | 4.61 | Sure but wrong: big penalty |

The formula averages this over all `m` students:

```math
L = -\frac{1}{m} \sum_{i=1}^{m} \left[ y_i \log(p_i) + (1 - y_i) \log(1 - p_i) \right]
```

It looks scary, but only one half is ever used for each student. If `y` is 1, the second half becomes 0. If `y` is 0, the first half becomes 0.

## 5. Gradient descent: make the loss smaller

Imagine walking down a hill in fog. You cannot see the bottom, but you can feel which way is down, so you take a small step that way and repeat.

The **gradient** tells us which way is up, so we step the opposite way:

```math
\text{gradient} = \frac{1}{m} X^T (p - y)
\qquad
w_{new} = w_{old} - \text{learning rate} \times \text{gradient}
```

In the code, the whole of learning is these few lines, repeated 5000 times:

```python
z = X_ready @ weights                                # 1. score every student
probabilities = sigmoid(z)                           # 2. score -> probability
losses.append(calculate_loss(y, probabilities))      # 3. how wrong are we?
gradient = X_ready.T @ (probabilities - y) / len(y)  # 4. which way?
weights = weights - LEARNING_RATE * gradient         # 5. small step
```

`@` multiplies a table of numbers by the weights, so all students are scored at once. You do not need to derive the gradient formula to follow the lesson.

The first loss is always 0.6931. All weights start at 0, so the model says 0.5 for everyone: "not sure".

## 6. Why do we scale the data?

CGPA goes up to 10, but IQ is around 100. With such different sizes, gradient descent struggles. So we put both on a similar scale first:

```math
x_{scaled} = \frac{x - \text{mean}}{\text{standard deviation}}
```

You still type normal CGPA and IQ values. The code scales them for you.

## 7. Perceptron or logistic regression?

| | Perceptron | Logistic regression |
|---|---|---|
| Starts with | Score `z` | Score `z` |
| Output | 0 or 1 | Probability from 0 to 1 |
| Learns from | Only its mistakes | Every student, every time |
| Boundary | Straight line | Straight line |

## 8. Experiments

For A and B, restart the program each time and type `y` to add the student.

**A.** Add CGPA `4`, IQ `80`, placed `0`. This fits the pattern. How do the predictions change?

<details><summary>Answer</summary>

Very little. All four students are still predicted correctly with high confidence.
</details>

**B.** Add CGPA `9`, IQ `130`, placed `0`. A very strong student who was **not** placed.

<details><summary>Answer</summary>

The model becomes unsure. The probabilities move close to 0.5 (between about 0.37 and 0.60), and two of the four students are now predicted wrongly. One surprising example matters a lot when you have so little data.
</details>

**C.** Set `THRESHOLD = 0.95` at the top of the file, train on the three starting students, and predict CGPA `6.5`, IQ `105` again.

<details><summary>Answer</summary>

The probability is still 90.7%, but the answer is now NOT PLACED. The threshold changes the decision, not what the model learned.
</details>

**D.** Set the threshold back to `0.5` and try `EPOCHS = 100`, then `EPOCHS = 50000`. Predict the same student each time.

<details><summary>Answer</summary>

You get about 61%, then about 97%. When a line separates the groups perfectly, more training keeps making the model more confident, even though it has seen only three students. **A high probability does not mean the model is reliable.** Lesson 3 shows a fix called regularization.
</details>

## Check yourself

1. What does the sigmoid do?
2. What does a low loss mean?
3. Why can we not trust this model for real students?

<details><summary>Answers</summary>

1. It turns any score into a probability between 0 and 1.
2. The predicted probabilities are close to the correct answers for the training data.
3. It learned from a few made-up examples and was never tested on students it had not seen.
</details>

**Back:** [Lesson 1](../1_perceptron/) | **Next:** [Lesson 3: Logistic regression with scikit-learn](../3_logistic_sklearn/)
