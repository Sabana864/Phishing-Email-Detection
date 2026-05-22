import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


df = pd.read_csv("emails.csv")


df['label'] = df['label'].map({'safe': 0, 'phishing': 1})


vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['text'])

y = df['label']


X_train, X_test, y_train, y_test = train_test_split(X, y)


model = RandomForestClassifier()
model.fit(X_train, y_train)


email = input("Enter email: ")

email_vec = vectorizer.transform([email])
result = model.predict(email_vec)

if result[0] == 1:
    print("Phishing Email")
else:
    print("Safe Email")