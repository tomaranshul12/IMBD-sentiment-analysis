import streamlit as st

st.title("IMDB Sentiment Analysis")

review = st.text_area("Enter Review")

if st.button("Predict"):
    st.success("Streamlit App Running Successfully")