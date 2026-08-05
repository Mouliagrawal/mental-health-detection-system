# 🧠 Mental Health Detection System

## 📌 Overview

The Mental Health Detection System is a Machine Learning-based web application that predicts a user's mental health condition from text input. It uses Natural Language Processing (NLP) techniques to preprocess text and a trained Logistic Regression model to classify it into different mental health categories. The application is built using Streamlit, providing a simple and interactive interface for users.

---

## ✨ Features

* Predicts mental health conditions from text input
* Text preprocessing using NLP techniques
* TF-IDF vectorization for feature extraction
* Displays prediction confidence
* Maintains prediction history
* Interactive web interface built with Streamlit

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Scikit-learn
* Pandas
* NumPy
* NLTK
* Joblib

---

## 🤖 Machine Learning Workflow

* Collected the Kaggle Twitter Mental Health Dataset
* Cleaned and preprocessed text data
* Removed stop words and unwanted characters
* Converted text into numerical features using TF-IDF Vectorizer
* Trained a Logistic Regression model
* Saved the trained model and vectorizer using Joblib
* Built a Streamlit application for real-time predictions

---

## 📊 Predicted Categories

The model classifies text into one of the following categories:

* Anxiety
* Bipolar
* Depression
* Normal
* Personality Disorder
* Stress
* Suicidal

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Mouliagrawal/mental-health-detection-system.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
mental-health-detection-system/
│
├── app.py
├── mental_health_model.pkl
├── vectorizer.pkl
├── prediction_history.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔮 Future Enhancements

* Improve prediction accuracy using advanced NLP models
* Deploy the application on a cloud platform
* Add user authentication
* Visualize prediction statistics and trends
* Support multiple languages

---

## 👩‍💻 Author

**Mouli Agrawal**

GitHub: https://github.com/Mouliagrawal
