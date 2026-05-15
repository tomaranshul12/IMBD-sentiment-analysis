import streamlit as st
import joblib

model = joblib.load("models/sentiment_model.pkl")

st.title("🎬 IMDB Sentiment Analysis")

review = st.text_area("Enter Movie Review")

if st.button("Predict"):

    prediction = model.predict([review])[0]

    if prediction == "positive":
        st.success("Positive Review 😊")

    else:
        st.error("Negative Review 😠")