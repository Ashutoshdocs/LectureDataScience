# Lecture Speech: K-Nearest Neighbors (KNN) for Beginners

A ready-to-read script for teaching KNN with one small example: is this fruit an apple or a lemon?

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
| 3 | [How it works](#part-3-how-it-works) | 7 min |
| 4 | [The code](#part-4-the-code) | 7 min |
| 5 | [Live demo](#part-5-live-demo) | 5 min |
| 6 | [Be honest about the result](#part-6-be-honest-about-the-result) | 2 min |
| 7 | [Closing and questions](#part-7-closing-and-questions) | 3 min |

## Before the lecture

- [ ] Install the libraries: `python -m pip install numpy matplotlib scikit-learn`
- [ ] Run `python knn_demo.py` once and check that it works.
- [ ] Open the picture it creates, `knn_fruits.png`.
- [ ] Open `knn_demo.py` in your editor with a large font.
- [ ] Leave the program waiting at the `Weight and sweetness` question.

---

## Part 1: Opening

Good morning, everyone. Let us begin with a small game.

> **DO:** Choose one student. Ask them not to speak yet.

I want to guess whether our friend here prefers tea or coffee. But I will not ask them. I will ask the three people sitting nearest to them.

> **ASK:** You three, tea or coffee?

> **DO:** Count the three answers aloud. Guess whatever the majority said, then ask the chosen student for the real answer.

*If the guess was right, say:* It worked! The neighbors gave us the answer.

*If the guess was wrong, say:* It was wrong this time, and that is a useful lesson. Neighbors give us a good guess, not a guarantee.

You have just seen a real machine learning algorithm. It is called **K-Nearest Neighbors**, or **KNN**. We asked 3 neighbors, so our K was 3.

---

## Part 2: The big idea

Here is the whole idea in one sentence: to decide what a new thing is, look at the most similar things you already know, and let them vote.

The letter **K** is simply how many neighbors you ask.

Where can this be used? A shop can suggest products that similar customers liked. A computer can read a handwritten number by comparing it with numbers it has already seen. A bank can notice a card payment that looks unlike your usual ones.

Today our example is fruit. We will give the computer a fruit's weight and its sweetness, and it will tell us whether it is an apple or a lemon.

> **DO:** Write these three words on the board.

| Word | Meaning | In our example |
|---|---|---|
| **Feature** | The information we give the computer | Weight and sweetness |
| **Label** | The answer we want | Apple or lemon |
| **Distance** | How different two things are | How far apart two dots are |

---

## Part 3: How it works

> **DO:** Show `knn_fruits.png`.

Each dot is one fruit. Further right means heavier. Further up means sweeter. The red dots are apples, and the gold dots are lemons.

> **ASK:** What do you notice about the red dots and the gold dots?

They sit in two separate groups. Similar fruits are close together. That is what makes KNN possible.

Now imagine a mystery fruit lands somewhere on this picture. KNN follows four steps:

1. **Measure** the distance to every fruit it knows.
2. **Sort** them from nearest to farthest.
3. **Pick** the nearest K. For us, that is 3.
4. **Vote.** The most common name wins.

### Measuring distance

How do we measure distance? Imagine putting a ruler on the picture, from one dot to another. The formula is this.

> **DO:** Write this on the board.

```math
\text{distance} = \sqrt{(\text{weight difference})^2 + (\text{sweetness difference})^2}
```

If you remember Pythagoras from school, this is the same idea.

### Something goes wrong

Let us try it. Our mystery fruit weighs 125 grams and has a sweetness of 8.

> **ASK:** Sweetness 8 out of 10. Does that sound like an apple or a lemon?

An apple, of course. All our lemons have a sweetness of 3 or less. Now let us see what the ruler says.

> **DO:** Work through both sums slowly on the board.

First, the distance to a lemon that weighs 115 grams with sweetness 3:

```math
\sqrt{10^2 + 5^2} = \sqrt{125} \approx 11.2
```

Next, the distance to an apple that weighs 150 grams with sweetness 7:

```math
\sqrt{25^2 + 1^2} = \sqrt{626} \approx 25.0
```

> **ASK:** Which one is nearer?

The lemon! The ruler says that our very sweet fruit is a lemon. Something is wrong.

> **ASK:** Can anyone see why this happened?

Look at the numbers. Weight is measured in tens and hundreds of grams, but sweetness only goes up to 10. Weight is shouting, and sweetness is whispering. We cannot hear it.

### The fix: scaling

The solution is called **scaling**. We change both features so that they have a similar range. Instead of saying "125 grams", we say "a little lighter than average". Instead of "sweetness 8", we say "much sweeter than average". Now both features speak at the same volume.

After scaling, the distance to the apple is 0.84, and the distance to the lemon is 1.90. The apple is nearer, and that makes sense.

Please remember this point. In KNN, forgetting to scale is one of the most common mistakes.

### How do we choose K?

> **ASK:** What could go wrong if we ask only one neighbor?

That one neighbor may be unusual. It is like believing a single rumour. When the model trusts odd examples too much, we call it **overfitting**.

> **ASK:** And if we ask the whole town?

Then we are asking people who live far away and know nothing about our street. That is called **underfitting**.

So we want something in between. A good habit is to start with 3 or 5, then try a few values. And when there are two possible answers, choose an odd number, so the vote cannot be a tie.

---

## Part 4: The code

Now let us see it in Python. The program is about 60 lines, and a library called scikit-learn does most of the hard work.

> **DO:** Show `knn_demo.py` on the screen. Scroll to each step as you explain it.

### The data

```python
X = np.array([
    [150, 7], [160, 8], [170, 7], [155, 6], [165, 7], [175, 8], [145, 7], [180, 6],
    [100, 2], [110, 3], [95, 1], [105, 2], [115, 3], [90, 2], [120, 1], [108, 2],
])
y = np.array(["apple"] * 8 + ["lemon"] * 8)
```

We have 16 fruits. Each pair of numbers is one fruit: first its weight, then its sweetness. The first fruit is 150 grams with sweetness 7.

The `y` list holds the names: 8 apples, then 8 lemons.

### Splitting the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

We hide 4 fruits and keep them for an exam. The model will remember only the other 12.

> **ASK:** Why do we not test it on the fruits it already knows?

Because that would be like giving students the exam answers the night before. A full score would prove nothing.

### Scaling

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

This is the fix we just talked about.

Look carefully at the two lines at the bottom. For the training fruits we use `fit_transform`: learn the averages, then convert. For the test fruits we use only `transform`: just convert, with the averages we already have. If we learned from the test fruits, we would be peeking at the exam.

### Creating the model

```python
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train_scaled, y_train)
```

Here is our K: `n_neighbors=3`.

Usually, the word `fit` means "learn a rule". But KNN does something funny here. It mostly just stores the fruits in its memory. It waits until you ask a question, and only then does it do the work.

It is like a student who does not study at all, but brings the whole book into the exam. For this reason, KNN has a nickname: the **lazy learner**.

### Testing

```python
predictions = model.predict(X_test_scaled)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

Now the exam. For each hidden fruit, the model finds the 3 nearest neighbors and takes a vote.

> **DO:** Show the program's output in the terminal.

```text
Real answers : ['apple' 'lemon' 'apple' 'lemon']
Model guesses: ['apple' 'lemon' 'apple' 'lemon']
Accuracy     : 1.0
```

The two lines are the same. All 4 answers are correct, so the accuracy is 1.0, which means 100%.

---

## Part 5: Live demo

Now you will see the neighbors vote.

> **DO:** Keep `knn_fruits.png` visible if you can. For each fruit, ask the class to point to its place on the picture before you press Enter.

| Type | Final answer | The vote | Say |
|---|---|---|---|
| `160 7` | apple | 3 apples | "An easy one. Everybody agrees." |
| `100 2` | lemon | 3 lemons | "The first distance is 0.00, because it already knows an identical fruit." |
| `130 4` | lemon | 3 lemons | "This one is in the gap, but the lemons are nearer." |
| `135 5` | apple | 2 apples, 1 lemon | "Now the vote is split. A small change gave us a different answer." |
| `125 8` | apple | 3 apples | "Our mystery fruit from the board. With scaling, the answer is right." |

> **ASK:** Who wants to invent a fruit?

> **DO:** Take two or three fruits from the class. Then type `abc` to show that the program asks politely for numbers and does not crash.

### Can we fool it?

> **DO:** Type `5000 10`.

I have just given it a fruit that weighs 5 kilograms. That is more like a watermelon. And the answer is... apple!

> **ASK:** Why did it not say "I don't know"?

Because it knows only two names, apple and lemon. It must choose one of them. A model can only answer with what we taught it.

### What if K is too big?

> **DO:** Type `q` to stop. In Step 4 of the code, change `n_neighbors=3` to `n_neighbors=12`. Save and run the program again.

Look at the accuracy. It fell from 100% to 50%, and now the model calls every fruit an apple.

> **ASK:** We have 12 training fruits, 6 apples and 6 lemons. What happens when all 12 vote?

It is always a tie, 6 against 6. The library has to pick something, so it takes the first name in alphabetical order: apple. The model is no longer looking at the fruit at all.

> **DO:** Change `12` back to `3` after the lecture.

---

## Part 6: Be honest about the result

Our model scored 100%. Is it perfect?

> **ASK:** Why should we not trust this 100% too much?

Because the exam had only 4 fruits, and our apples and lemons are very easy to separate. In real life, groups overlap, and scores are usually lower.

KNN also has some weaknesses:

1. **It can be slow with a lot of data.** The work happens when you ask, and there may be millions of examples to compare.
2. **It needs a lot of memory.** It must keep all the examples.
3. **It struggles with too many features.** When there are hundreds of them, everything starts to seem equally far away.

But it has real strengths too. It is easy to understand, it needs almost no training time, and it can show you exactly which neighbors made the decision.

---

## Part 7: Closing and questions

Let us finish with what we learned.

1. KNN finds the **most similar** examples and lets them **vote**.
2. **K** is the number of neighbors we ask.
3. We must **scale** the features, so that each one gets a fair say.
4. A very small K trusts odd examples. A very large K stops looking at the details.
5. KNN does not learn a rule. It **remembers** examples.

If you remember only one sentence, let it be this one:

> **Tell me who your neighbors are, and I will tell you what you are.**

Thank you for listening. What questions do you have?

---

## Answers to likely questions

**Is KNN the same as K-Means?**
No. KNN uses examples with known names to label something new. K-Means has no names and makes groups by itself.

**Can we use more than two features?**
Yes. We could add color and size. The distance formula simply gets more parts.

**Can KNN predict a number, such as a price?**
Yes. It takes the average of the neighbors' values instead of a vote. In scikit-learn this is called `KNeighborsRegressor`.

**What is the best value for K?**
There is no single best value. Try several and keep the one that works best on data the model has not seen.

**How is it different from Logistic Regression?**
Logistic Regression learns a rule, a weight and a bias, and can then forget the examples. KNN learns no rule and must keep all the examples.

**Why are the distances small numbers like 0.88?**
Because they are measured after scaling, not in grams.

## If your time changes

- **Only 15 minutes:** do Parts 1, 2, 5 and 7. Before the demo, show the picture and explain the four steps from Part 3.
- **A longer class:** give students the fruit `130 4` and ask them to calculate its distance, without scaling, to the lemon `115 3` and the apple `150 7`. The answers are 15.0 and 20.2.
