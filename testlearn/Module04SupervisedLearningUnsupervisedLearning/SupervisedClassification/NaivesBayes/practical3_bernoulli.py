from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import BernoulliNB

# Product reviews with labels
reviews = [
    "good product loved it",
    "very good quality",
    "loved the fast delivery",
    "bad product broke fast",
    "very bad quality",
    "waste of money",
]
labels = ["Positive", "Positive", "Positive", "Negative", "Negative", "Negative"]

# binary=True -> 1 if the word APPEARS, 0 if not (counts are ignored)
vectorizer = CountVectorizer(binary=True)
X = vectorizer.fit_transform(reviews)

model = BernoulliNB()
model.fit(X, labels)

new_review = ["good quality loved it"]
X_new = vectorizer.transform(new_review)

print("New review    :", new_review[0])
print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(X_new)[0].round(3))
print("Prediction    :", model.predict(X_new)[0])
