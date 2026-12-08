from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Small set of emails with labels
emails = [
    "win free money now",
    "free prize win win",
    "claim your free gift",
    "meeting at 10 tomorrow",
    "project report attached",
    "lunch with the team tomorrow",
]
labels = ["Spam", "Spam", "Spam", "Not Spam", "Not Spam", "Not Spam"]

# Turn text into WORD COUNTS
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

new_email = ["free money for the team"]
X_new = vectorizer.transform(new_email)

print("Words learned :", list(vectorizer.get_feature_names_out()))
print("New email     :", new_email[0])
print("Classes       :", model.classes_)
print("Probabilities :", model.predict_proba(X_new)[0].round(3))
print("Prediction    :", model.predict(X_new)[0])
