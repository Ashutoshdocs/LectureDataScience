# Lecture Speech: Logistic Regression for Beginners

A ready-to-read script for teaching Logistic Regression with one small example: will a student pass or fail, based on hours studied?

**Audience:** complete beginners. No maths or machine learning background needed.

**Length:** about 30 minutes, including the demo and questions.

## How to use this script

- Normal text is what you **say**.
- Boxes marked **DO** are what you **do**. Do not read them aloud.
- Boxes marked **ASK** are questions for the class. Wait a few seconds before you continue.

| Part | Topic | Time |
|---:|---|---:|
| 1 | [Opening](#part-1-opening) | 3 min |
| 2 | [The big idea](#part-2-the-big-idea) | 3 min |
| 3 | [How it works](#part-3-how-it-works) | 6 min |
| 4 | [The code](#part-4-the-code) | 8 min |
| 5 | [Live demo](#part-5-live-demo) | 5 min |
| 6 | [Be honest about the result](#part-6-be-honest-about-the-result) | 2 min |
| 7 | [Closing and questions](#part-7-closing-and-questions) | 3 min |

## Before the lecture

- [ ] Install the libraries: `python -m pip install numpy matplotlib scikit-learn`
- [ ] Run `python logistic_demo.py` once and check that it works.
- [ ] Open the picture it creates, `logistic_curve.png`.
- [ ] Open `logistic_demo.py` in your editor with a large font.
- [ ] Leave the program waiting at the `Hours studied` question.

---

## Part 1: Opening

Good morning, everyone. Let me start with a question.

> **ASK:** A student studied for 9 hours. Will they pass the exam?

Most of you say yes.

> **ASK:** Another student studied for 2 hours. Pass or fail?

Most of you say fail.

> **ASK:** Now, a student studied for 5 hours. Pass or fail?

This time you are not so sure. Some say pass and some say fail.

Notice what you just did. Nobody gave you a rule or a formula. You used your experience, you judged the chance, and then you gave an answer.

Today we will teach a computer to do the same thing. The method is called **Logistic Regression**. By the end of this session, you will know how it works, and you will have seen a working program that uses it.

---

## Part 2: The big idea

Logistic Regression does two things. First, it calculates a **chance**. Second, it turns that chance into a **yes or no**.

That is the whole idea. Everything else today is detail.

You already meet this kind of question every day. Is this email spam or not? Will this customer leave or stay? Will this loan be repaid or not? Each one has two possible answers. We call this **binary classification**. "Binary" means two, and "classification" means choosing a category.

Now, a warning about the name. It says "regression", and regression usually means predicting a number, such as the price of a house. But we use Logistic Regression to choose a category. It gets its name because it works out a number first, the chance, and then we use that number to choose.

Let me give you three words that we will use today.

> **DO:** Write these three words on the board.

| Word | Meaning | In our example |
|---|---|---|
| **Feature** | The information we give the computer | Hours studied |
| **Label** | The answer we want it to learn | 1 for pass, 0 for fail |
| **Model** | The rule the computer learns | Our S-shaped curve |

---

## Part 3: How it works

There are three steps: score, chance, answer.

### Step 1: Score

The computer takes the hours, multiplies them by one number, and adds another number.

> **DO:** Write this on the board.

```math
z = wx + b
```

Here, $x$ is the hours studied, and $z$ is the score.

The letter $w$ is the **weight**. It tells us how much each extra hour helps.

The letter $b$ is the **bias**. It is the starting point, the score of someone who studied zero hours.

Do we choose these two numbers? No. The computer finds them from the examples. That is the "learning" in machine learning.

### Step 2: Chance

Now we have a problem. The score can be any number. It can be minus 4, or it can be 12. But a chance cannot be minus 4. A chance must be between 0 and 1.

So we need something that squeezes any number into that range. That is the job of the **sigmoid function**.

> **DO:** Write this on the board. Then draw a large letter S, stretched sideways.

```math
P(\text{PASS}) = \frac{1}{1 + e^{-z}}
```

Please do not be afraid of this formula, and you do not need to memorise it. Remember three things:

| If the score is... | The chance is... |
|---|---|
| Very negative | Close to 0% |
| Exactly zero | Exactly 50% |
| Very positive | Close to 100% |

Look at the shape. It is flat at the bottom, it climbs in the middle, and it is flat at the top. That matches real life. Going from 1 hour to 2 hours hardly changes your chance. Going from 9 to 10 hardly changes it either. But in the middle, one extra hour makes a big difference.

### Step 3: Answer

The last step is easy. If the chance is 50% or more, we say pass. If it is less, we say fail. This cut-off point is called the **threshold**.

### Let us do one together

A student studies for 6 hours. Our computer has already learned a weight of 0.88 and a bias of minus 4.42.

> **DO:** Work through this slowly on the board.

First, the score:

```math
z = (0.88 \times 6) - 4.42 = 0.86
```

Then, the chance:

```math
P(\text{PASS}) = \frac{1}{1 + e^{-0.86}} \approx 0.70
```

> **ASK:** The chance is 70%. So what is our answer, pass or fail?

Pass, because 70% is above 50%. You have just done Logistic Regression by hand.

### How does the computer find the weight and bias?

Think of tuning an old radio. You turn the knob and listen. If it sounds worse, you turn it back. If it sounds better, you keep going, until the sound is clear.

The computer does something similar. It tries some values, measures how wrong its predictions are, and adjusts. It repeats this until it cannot improve any more. The measure of how wrong it is has a name: the **loss**.

---

## Part 4: The code

Now let us see this in Python. The whole program is only about 60 lines, and most of the hard work is done for us by a library called scikit-learn.

> **DO:** Show `logistic_demo.py` on the screen. Scroll to each step as you explain it.

### The data

```python
hours = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0,
                  5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0])
passed = np.array([0, 0, 0, 0, 0, 0, 0, 1, 0, 0,
                   1, 0, 1, 1, 1, 1, 1, 1, 1, 1])
```

We have 20 students. The first list is the hours they studied. The second list is what happened: 1 means pass and 0 means fail. The lists match by position, so the first student studied half an hour and failed.

> **ASK:** Can you find a student whose result is surprising?

One student passed with only 4 hours. Another failed with 6 hours. I left these in on purpose, because real life is messy. This is why we predict a chance and not a perfect rule.

### Preparing the data

```python
X = hours.reshape(-1, 1)
y = passed
```

The library wants its input as a table, with one row for each student and one column for each feature. So `reshape` turns our flat list into a table with 20 rows and 1 column.

Remember it this way: `X` is the question, and `y` is the answer.

### Splitting the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

> **ASK:** If I give you the exact exam questions the night before and you score 100%, does that prove you understand the subject?

No. You may have only memorised the answers. It is the same for the computer. So we hide 5 students and let it learn from the other 15. Later, we use the 5 hidden students as its exam.

Two small details. `random_state=42` gives us the same split every time we run the program. The number 42 is not special. And `stratify=y` keeps a similar mix of passes and fails in both groups.

### Training

```python
model = LogisticRegression()
model.fit(X_train, y_train)
```

These two lines are the heart of the program. The first line creates a model that knows nothing yet, like an empty notebook. The second line says `fit`, which means "learn from these examples". This is where it finds the weight and the bias.

### Testing

```python
predictions = model.predict(X_test)
print("Accuracy      :", accuracy_score(y_test, predictions))
print(confusion_matrix(y_test, predictions))
```

Now the exam. We give the model the hours of the 5 hidden students, but not their results, and we ask for its answers. Then we mark them.

> **DO:** Show the program's output in the terminal.

```text
Hours studied : [2.5 4.5 9.  7.5 2. ]
Real answers  : [0 0 1 1 0]
Model guesses : [0 0 1 1 0]
Accuracy      : 1.0
Confusion matrix:
[[3 0]
 [0 2]]
Weight = 0.88, Bias = -4.42
50-50 point = 5.04 hours
```

Compare the second and third lines. They are the same, so all 5 answers are correct. The accuracy is 1.0, which means 100%.

The small table is the **confusion matrix**. It shows us not only how many mistakes there were, but which kind.

| | Model said fail | Model said pass |
|---|---:|---:|
| **Really failed** | 3 correct | 0 mistakes |
| **Really passed** | 0 mistakes | 2 correct |

Now look at the last line: the 50-50 point is about 5 hours. Below that, the model says fail. Above it, the model says pass. This is called the **decision boundary**.

Do you remember my first question, about the student with 5 hours? You were not sure. The computer is not sure at the same place.

---

## Part 5: Live demo

> **DO:** Show `logistic_curve.png`.

Each blue dot is one student. The dots at the bottom failed, and the dots at the top passed. The red curve is what the computer learned. The dashed line is 50%. Where the red curve crosses the dashed line, that is our 50-50 point.

Now let us talk to the model.

> **DO:** Go to the waiting program. Type each number, and ask the class to guess before you press Enter.

| Type | The program shows | Say |
|---:|---|---|
| `2` | 7% -> FAIL | "Little study, little chance." |
| `9` | 97% -> PASS | "Very confident, but still not completely certain." |
| `5` | 49% -> FAIL | "Almost a coin toss. It says fail, but only just." |
| `6` | 70% -> PASS | "Only one more hour, and the chance jumps by about 20 points." |

> **ASK:** Who wants to give me a number?

> **DO:** Take two or three numbers from the class. Then type `abc` to show that the program asks politely for a number and does not crash.

### What if we change the threshold?

We said that 50% or more means pass. But who decided on 50%? We did. It is a choice.

Imagine we want to be very careful, and we only say pass when the model is at least 80% sure.

> **DO:** Type `q` to stop. In Step 8 of the code, change `0.5` to `0.8`. Save, run the program again, and type `6`.

The chance is still 70%, but now the answer is fail. The model did not change. Our decision changed.

This matters in real life. For a serious disease, you may want a warning even when the chance is small. For a spam filter, you want to be very sure before you hide someone's email. The computer gives the chance, but people choose the threshold.

> **DO:** Change `0.8` back to `0.5` after the lecture.

---

## Part 6: Be honest about the result

Our model scored 100%. Should we celebrate?

> **ASK:** Why should we not trust this 100% too much?

Because the exam had only 5 students. If it got one wrong, the score would fall straight to 80%.

And remember our two surprising students? The model gets both of them wrong. It says fail for the one who passed with 4 hours, and pass for the one who failed with 6. They were in the training group, so the exam score never showed us this.

There are three more limits to remember:

1. **We used only one feature.** Real results also depend on sleep, attendance, earlier knowledge, and how hard the exam is.
2. **Do not trust it far outside the data.** If I type 100 hours, it shows 100%. But it never saw anyone who studied more than 10 hours.
3. **A pattern is not proof of a cause.** The model finds what goes together. It does not prove why.

So this is a good example for learning, but we should never use it to make real decisions about students.

---

## Part 7: Closing and questions

Let us finish with what we learned.

1. Logistic Regression answers **yes or no** questions.
2. It calculates a **score**, turns it into a **chance**, and then gives an **answer**.
3. The **sigmoid** creates the S-shaped curve.
4. We **train** on some examples and **test** on others.
5. The **threshold** is our choice.

If you remember only one sentence, let it be this one:

> **Logistic Regression turns information into a chance, and the chance into a yes or no.**

Thank you for listening. What questions do you have?

---

## Answers to likely questions

**How is it different from Linear Regression?**
Linear Regression predicts an amount, such as a price or a temperature. Logistic Regression predicts a chance, and we use that chance to choose a category.

**Can we use more than one feature?**
Yes. We could add sleep and attendance. Each feature gets its own weight, and everything is added into one score.

**Can it handle more than two answers?**
Yes. scikit-learn's version also works with three or more categories, such as low, medium and high.

**Why is the curve S-shaped?**
Because the sigmoid function squeezes every score into the range from 0 to 1. It flattens out at both ends.

**Why is accuracy not enough?**
Imagine that 99 out of 100 emails are normal. A model that always says "normal" is 99% accurate, but it never catches any spam. The confusion matrix shows this problem.

**Why does the model say fail for 5 hours?**
Because the chance is 49%, just below the threshold of 50%. The tipping point is 5.04 hours.

## If your time changes

- **Only 15 minutes:** do Parts 1, 2, 5 and 7. In Part 4, show only the training lines.
- **A longer class:** ask students to calculate the chance for 7 hours by hand, then check it with the program. The answer is 85%.
