import joblib
import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression
from datetime import datetime
import re
import os
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
import numpy as np 
from nltk.corpus import stopwords 

label_encoder = LabelEncoder()
label_encoder.classes_ = np.array([
    'Anxiety', 'Bipolar', 'Depression', 'Normal',
    'Personality disorder', 'Stress', 'Suicidal'
])


# Download stopwords if not already
nltk.download('stopwords', quiet=True)
stop_words = set(stopwords.words('english'))

# Load saved model and vectorizer
model = joblib.load('mental_health_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

prediction_history = []
history_file = "prediction_history.csv"

# Clean input text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|https\S+", '', text)
    text = re.sub(r'\@\w+|\#', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    text = text.strip()
    tokens = text.split()
    tokens = [word for word in tokens if word not in stop_words]
    return " ".join(tokens)

# Streamlit UI
st.title(" Mental Health Detection from Tweets")
st.write("Enter a tweet below to detect the user's mental health status:")

tweet = st.text_area("Enter tweet here:")

def save_to_csv():
    if os.path.exists(history_file):
        history_df = pd.read_csv(history_file)
        new_entry = {
            "Text": tweet,
            "Cleaned_Text": cleaned,
            "Prediction": prediction[0],
            "Confidence (%)": confidence,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        history_df = pd.concat([history_df, pd.DataFrame([new_entry])], ignore_index=True)
    else:
        history_df = pd.DataFrame([{
            "Text": tweet,
            "Cleaned_Text": cleaned,
            "Prediction": prediction[0],
            "Confidence (%)": confidence,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }])
    history_df.to_csv(history_file, index=False)

# Display Prediction History
def display_history():
    if os.path.exists(history_file):
        history_df = pd.read_csv(history_file)
        st.subheader("Prediction History")
        st.dataframe(history_df)
    else:
        st.warning("No prediction history found.")

if st.button("Predict"):
    if tweet.strip() == "":
        st.warning(" Please enter some text.")
    else:
        cleaned = clean_text(tweet)
        vectorized = vectorizer.transform([cleaned])
        prediction = model.predict(vectorized)

        probabilities = model.predict_proba(vectorized)[0]

# Calculate the confidence of the predicted class
        confidence = round(max(probabilities) * 100, 2)

        label_map = {0:"Normal", 1: "Depression",
        2: "Suicidal",
        3: "Anxiety",
        4: "Bipolar",
        5: "Stress",
        6: "Personality disorder" }  # Adjust based on your dataset labels
        
        print("Predicted class:", prediction[0])
        predicted_label = label_encoder.inverse_transform(prediction)[0]


        if predicted_label is None:
            st.error(f"Unknown label predicted: {prediction[0]}")
        else:
            st.success(f"Predicted Mental Health Status: **{predicted_label}**")


        prediction_history.append({
            "Text": tweet,
            "Cleaned_Text": cleaned,
            "Prediction": predicted_label,
            "Confidence": f"{confidence}%",
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
         })

        
        st.info(f"Model Confidence: **{confidence}%**")

    if prediction_history:
        st.subheader("Prediction History")
        st.dataframe(prediction_history)

    save_to_csv()
        # Display prediction history in the app
    display_history()
