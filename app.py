
import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("emotion_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Emotion mapping
emotions = {
    0: ("Sadness", "😢"),
    1: ("Anger", "😡"),
    2: ("Love", "❤️"),
    3: ("Surprise", "😲"),
    4: ("Fear", "😨"),
    5: ("Joy", "😄")
}

# Page configuration
st.set_page_config(
    page_title="Emotion Detection",
    page_icon="😊",
    layout="centered"
)

# UI
st.title("😊 Emotion Detection System")

st.write(
    "Discover the emotion behind your text "
    "using Natural Language Processing and Machine Learning."
)

st.divider()

# Input
user_input = st.text_area(
    "Enter your text:",
    placeholder="Example: I am feeling really happy today!",
    height=150
)

# Prediction
if st.button("Detect Emotion", use_container_width=True):

    if user_input.strip():

        # TF-IDF transformation
        text_vector = vectorizer.transform([user_input])

        # Prediction
        prediction = int(model.predict(text_vector)[0])

        # Decode emotion
        emotion, emoji = emotions[prediction]

        st.divider()

        st.subheader("Detected Emotion")

        st.success(f"{emoji} {emotion}")

    else:
        st.warning("Please enter some text.")

st.divider()

st.caption("Built with Python | TF-IDF | LinearSVC")
