import pandas as pd
import re

# ----------------------------
# Preprocessing function
# ----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    return text

# ----------------------------
# Load data FIRST
# ----------------------------
df = pd.read_csv("../data/spam.csv", encoding='latin-1')

df = df[['v1', 'v2']]
df.columns = ['label', 'text']

# ----------------------------
# THEN apply preprocessing
# ----------------------------
df['text'] = df['text'].apply(clean_text)

# ----------------------------
# Continue pipeline
# ----------------------------
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

vectorizer = CountVectorizer(stop_words='english')
X = vectorizer.fit_transform(df['text'])
y = df['label']

model = MultinomialNB()
model.fit(X, y)

print("Model trained successfully")