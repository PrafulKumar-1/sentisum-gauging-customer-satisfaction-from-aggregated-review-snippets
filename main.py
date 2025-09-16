import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
import numpy as np

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample Data (Snippet, Sentiment Score)
data = {
    'snippet': [
        "The screen is vibrant and clear.",
        "Battery life is terrible.",
        "Camera takes amazing photos.",
        "The phone is very slow and laggy.",
        "Great value for the price.",
        "I am extremely disappointed with the product.",
        "The sound quality is excellent.",
        "It's a complete waste of money.",
        "I love the sleek design.",
        "The software is buggy and unreliable."
    ],
    'overall_satisfaction': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1: Satisfied, 0: Not Satisfied
}

df = pd.DataFrame(data)

# Sentiment Analysis using VADER
analyzer = SentimentIntensityAnalyzer()

def get_sentiment_score(text):
    scores = analyzer.polarity_scores(text)
    return scores['compound']

df['sentiment_score'] = df['snippet'].apply(get_sentiment_score)

# Feature Engineering (you can add more features if needed)
X = df[['sentiment_score']]
y = df['overall_satisfaction']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Logistic Regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print(f"Accuracy: {accuracy}")
print(f"Classification Report:\n{report}")

# Example prediction on new data
new_snippet = "The phone is okay, but not great."
new_sentiment_score = get_sentiment_score(new_snippet)
prediction = model.predict([[new_sentiment_score]])[0]

if prediction == 1:
    print(f"The predicted overall satisfaction for '{new_snippet}' is: Satisfied")
else:
    print(f"The predicted overall satisfaction for '{new_snippet}' is: Not Satisfied")