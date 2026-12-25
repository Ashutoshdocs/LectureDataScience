# Lecture Speech: Decision Trees for Beginners

A ready-to-read script for teaching Decision Trees with one small example: should we play outside or stay home?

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
- [ ] Run `python tree_demo.py` once and check that it works.
- [ ] Open the picture it creates, `decision_tree.png`.
- [ ] Open `tree_demo.py` in your editor with a large font.
- [ ] Leave the program waiting at the `Temperature and rain` question.

---

## Part 1: Opening

Good morning, everyone. Let us start with a game.

> **DO:** Choose one student.

Please think of an animal, but do not tell us. We will ask you questions, and you can only say yes or no.

> **ASK:** Class, what should we ask first?

> **DO:** Take four or five questions from the class, such as "Does it fly?" or "Is it bigger than a cat?" Then let them guess.

Think about what just happened. Every question removed some possibilities, until only a few were left.

> **ASK:** Which is the better first question: "Does it live in water?" or "Is it a goldfish?"

The first one. "Is it a goldfish?" removes only one animal if the answer is no. "Does it live in water?" removes many animals, whatever the answer is.

So there are good questions and bad questions. Today's algorithm is very good at finding the good ones. It is called a **Decision Tree**.

---

## Part 2: The big idea

A Decision Tree is a list of simple questions that leads to an answer.

You use one every day. Should I go outside to play? First, is it raining? If yes, I stay home. If no, I ask another question: is it too hot? If yes, I stay home. If no, I go and play.

> **DO:** Draw this tree on the board.

```mermaid
flowchart TD
    A{"Is it raining?"} -->|No| B{"Is it too hot?"}
    A -->|Yes| C["STAY HOME"]
    B -->|No| D["PLAY"]
    B -->|Yes| E["STAY HOME"]
```

Now, here is the clever part. **We will not give the computer these questions.** We will only show it past days and what we did. It must find the questions by itself.

Let me give you three words.

> **DO:** Point to each part of your drawing as you say its name.

| Word | Meaning | In our example |
|---|---|---|
| **Root** | The first question, at the top | Is it raining? |
| **Branch** | The path we follow after an answer | Yes or no |
| **Leaf** | A final answer | Play or stay home |

Yes, this tree is upside down. The root is at the top, and the leaves are at the bottom.

Where is this used in real life? A bank can use it to help decide about a loan. A support team can use it to find a fault. A company can use it to predict which customers may leave.

---

## Part 3: How it works

How does the computer know which question is good?

Imagine a box full of red and blue balls, all mixed together. A perfect question gives you two boxes: one with only red balls and one with only blue. A useless question gives you two boxes that are just as mixed as before.

So the computer tries different questions, and it keeps the one that leaves the least mess.

### Measuring the mess

To compare questions, it needs a number. That number is called **Gini impurity**. You can think of it as a mess score.

> **DO:** Write this on the board.

```math
\text{Gini} = 1 - (\text{share of play})^2 - (\text{share of stay home})^2
```

You do not need to memorise this. Remember two things:

| Gini | Meaning |
|---:|---|
| 0 | Perfectly tidy. Everybody has the same answer |
| 0.5 | As messy as possible with two answers. Half and half |

### Let us calculate one together

Our computer learns from 15 days. On 6 days we played, and on 9 days we stayed home.

> **DO:** Work through this slowly on the board.

```math
\text{Gini} = 1 - \left(\frac{6}{15}\right)^2 - \left(\frac{9}{15}\right)^2 = 1 - 0.16 - 0.36 = 0.48
```

> **ASK:** The score is 0.48. Is that tidy or messy?

Very messy. It is almost 0.5.

### Asking the first question

Now we ask: "Is it raining?" The days split into two groups.

> **DO:** Write this table on the board.

| Group | Play | Stay home |
|---|---:|---:|
| Raining | 0 | 6 |
| Dry | 6 | 3 |

> **ASK:** Which group is perfectly tidy?

The rainy group. On all 6 rainy days we stayed home. Its Gini is 0, and we are finished there.

The dry group is still mixed: 6 days of play and 3 days at home. So we need another question for that group.

The computer also tried temperature as the first question. But that left more mess, so rain won and became the root.

### Asking the second question

For the dry days, the computer asks: "Is it 34 degrees or cooler?"

| Dry days | Play | Stay home |
|---|---:|---:|
| 34 or cooler | 6 | 0 |
| Hotter than 34 | 0 | 3 |

Now every group is tidy, so the tree stops.

> **ASK:** Where did the number 34 come from?

Nobody typed it. Among the dry days it learned from, the hottest day we played was 30 degrees. The coolest day we stayed home was 38. The computer put its line exactly in the middle: 34.

### The big danger

There is one danger. If we let a tree ask as many questions as it wants, it may memorise every single example.

It is like a student who memorises last year's exam answers, word for word. When the questions change, that student fails. We call this **overfitting**.

The solution is simple: we limit how many questions the tree can ask.

---

## Part 4: The code

Now let us see it in Python. The program is about 55 lines, and a library called scikit-learn does the hard work.

> **DO:** Show `tree_demo.py` on the screen. Scroll to each step as you explain it.

### The data

```python
X = np.array([
    [22, 0], [25, 0], [28, 0], [24, 0], [30, 0], [26, 0], [21, 0], [27, 0],
    [38, 0], [40, 0], [37, 0], [41, 0],
    [22, 1], [25, 1], [28, 1], [24, 1], [30, 1], [39, 1], [26, 1], [21, 1],
])
y = np.array(["play"] * 8 + ["stay home"] * 12)
```

We have 20 days. Each pair of numbers is one day: first the temperature, then the rain. For rain, 1 means yes and 0 means no.

> **ASK:** Look at the three rows. How are they different?

The first row is dry and pleasant, and we played. The second row is dry but very hot, and we stayed home. The third row is raining, and we stayed home.

You found the pattern in a few seconds. But look: nowhere in the code did we write the reason. The computer must find it, just like you did.

### Splitting the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
```

We hide 5 days for an exam, and the tree learns from the other 15. If we tested it on days it already knows, a full score would prove nothing.

### Growing the tree

```python
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
```

These two lines do everything we calculated on the board. `max_depth=3` is our limit: never more than 3 questions in a row. And `fit` means "learn from these examples".

### Testing

```python
predictions = model.predict(X_test)
print("Accuracy     :", accuracy_score(y_test, predictions))
```

Now the exam. Each hidden day starts at the root, follows the answers, and arrives at a leaf.

> **DO:** Show the program's output in the terminal.

```text
Real answers : ['play' 'play' 'stay home' 'stay home' 'stay home']
Model guesses: ['play' 'play' 'stay home' 'stay home' 'stay home']
Accuracy     : 1.0
```

All 5 answers are correct. The accuracy is 1.0, which means 100%.

### Reading the rules

This is my favourite part. The tree can tell us how it thinks.

> **DO:** Point to the rules in the terminal.

```text
|--- raining <= 0.50
|   |--- temperature <= 34.00
|   |   |--- class: play
|   |--- temperature >  34.00
|   |   |--- class: stay home
|--- raining >  0.50
|   |--- class: stay home
```

> **ASK:** It says "raining, 0.5 or less". How can it rain half?

It cannot. Rain is only 0 or 1, and 0.5 is the middle. So "0.5 or less" simply means "not raining".

Now let us read the whole thing in plain English: if it is dry, and 34 degrees or cooler, play. Otherwise, stay home.

The computer discovered that rule by itself. And we can read it, check it, and explain it to anybody. Many machine learning models cannot do that.

---

## Part 5: Live demo

> **DO:** Show `decision_tree.png`.

This is the tree the computer drew. Orange means play, and blue means stay home. A stronger color means a tidier group. If the question is true, go left. If it is false, go right.

Let us send some days through the tree.

> **DO:** For each day, ask the class to follow the path on the picture before you press Enter.

| Type | Final answer | Say |
|---|---|---|
| `25 0` | play | "Dry, and not too hot. We arrive at play." |
| `25 1` | stay home | "The same temperature, but raining. It never even asks about the temperature." |
| `40 0` | stay home | "Dry, but too hot." |
| `34 0` | play | "Exactly on the line. The rule says 34 or below, so we play." |
| `34.1 0` | stay home | "Only a tiny bit hotter, and the answer flips. Trees have sharp edges." |

> **ASK:** Who wants to give me a day?

> **DO:** Take two or three days from the class. Then type `abc` to show that the program asks politely for numbers and does not crash.

### Can we fool it?

> **ASK:** It is dry, but minus 10 degrees. Should we go out and play?

> **DO:** Type `-10 0`.

It says play! Bring your coat.

> **ASK:** Why did it make this mistake?

Because it never saw a cold day. The coolest day in our data was 21 degrees. It learned "too hot", but nobody showed it "too cold". A model only knows what its data shows. Please remember this, because it is true for every machine learning model, not only trees.

### What if the tree is too small?

> **DO:** Type `q` to stop. In Step 3 of the code, change `max_depth=3` to `max_depth=1`. Save, run the program again, and type `40 0`.

Now it can ask only one question. It asks about rain, and then it must stop. The accuracy falls to 80%, and at 40 degrees it tells us to go and play.

This tree is too simple to see the full pattern. We call this **underfitting**. So a tree can be too small, and it can also be too big. We look for the size in between.

> **DO:** Change `1` back to `3` after the lecture.

---

## Part 6: Be honest about the result

Our tree scored 100%. Is it perfect?

> **ASK:** You have already seen one reason why not. What was it?

Minus 10 degrees. The exam did not find that problem, because the exam had no cold days either.

Also, the exam had only 5 days, and we made this data with a very clear pattern. Real data is messier, and scores are usually lower.

Decision Trees have some weaknesses:

1. **They can overfit** if we let them grow without a limit.
2. **They can be unstable.** With real data, a few changed examples can give a quite different tree.
3. **They have sharp edges.** At 34 degrees we play, and at 34.1 we stay home.

But they have real strengths too. We can read every decision. We do not need to scale the data. And they can combine rules, such as "dry **and** not too hot".

---

## Part 7: Closing and questions

Let us finish with what we learned.

1. A Decision Tree asks **simple questions**, one after another.
2. A **good question** leaves the groups less mixed.
3. **Gini** measures the mess. Zero means tidy.
4. We **limit the depth**, so that the tree does not memorise.
5. A model only knows what its **data** shows.

If you remember only one sentence, let it be this one:

> **A Decision Tree is a flowchart that the computer draws for itself.**

Thank you for listening. What questions do you have?

---

## Answers to likely questions

**What is a Random Forest?**
Many slightly different trees that vote together. One tree can make its own mistakes, but a group of trees is usually more reliable.

**Can a tree predict a number, such as a price?**
Yes. In scikit-learn this is called `DecisionTreeRegressor`. Each leaf gives an average value.

**Can it handle more than two answers?**
Yes. We could add "go shopping" as a third answer. The method stays the same.

**How do I choose the best depth?**
Try several values, such as 2, 3, 4 and 5. Keep the one that works best on data the tree has not seen.

**Why is temperature more important (0.56) than rain (0.44), if rain is the first question?**
The importance score measures how much mess each question removed, not which came first. Rain removed 0.213 of the starting 0.48, and temperature removed the remaining 0.267.

**How is it different from KNN?**
KNN keeps all the examples and compares each new item with them. A tree turns the examples into a few questions, and then no longer needs them. A tree also does not need scaling.

## If your time changes

- **Only 15 minutes:** do Parts 1, 2, 5 and 7. Before the demo, show the printed rules from Part 4.
- **A longer class:** ask students to calculate the Gini of the dry group, with 6 play and 3 stay home. The answer is about 0.44.
