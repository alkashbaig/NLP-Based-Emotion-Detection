
import streamlit as st
import joblib

# Load trained model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Emotion styling
emotions = {
    "sadness": "😢",
    "anger": "😡",
    "love": "❤️",
    "surprise": "😲",
    "fear": "😨",
    "joy": "😄"
}

# Page configuration
st.set_page_config(
    page_title="Emotion Detection",
    page_icon="😊",
    layout="centered"
)

# Application title
st.title("Emotion Detection System")

st.write(
    "Discover the emotion behind your text "
    "using Machine Learning."
)

st.divider()

# User input
user_input = st.text_area(
    "Enter your text:",
    placeholder="Write something here...",
    height=150
)

# Prediction
if st.button("Detect Emotion", use_container_width=True):

    if user_input.strip():

        # TF-IDF transformation
        text_vector = vectorizer.transform([user_input])

        # Predict emotion
        prediction = model.predict(text_vector)[0]

        emoji = emotions.get(str(prediction).lower(), "😊")

        st.divider()
        st.subheader("Detected Emotion")

        st.success(
            f"{emoji} {str(prediction).capitalize()}"
        )

    else:
        st.warning("Please enter some text!")

st.divider()

st.caption("Powered by TF-IDF and LinearSVC")

