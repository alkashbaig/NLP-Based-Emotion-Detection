# 😊 NLP-Based Emotion Detection

An NLP-based Machine Learning application that detects emotions from text using **TF-IDF Vectorization** and **Linear Support Vector Classification (LinearSVC)**.

The model classifies text into six different emotional categories.

## 🎯 Emotions Detected

| Emotion | Description |
|---|---|
| 😢 Sadness | Detects sadness-related expressions |
| 😡 Anger | Identifies anger and frustration |
| ❤️ Love | Recognizes affection and love |
| 😲 Surprise | Identifies surprise and unexpected reactions |
| 😨 Fear | Detects fear and anxiety-related expressions |
| 😄 Joy | Recognizes happiness and excitement |

## 🛠️ Tech Stack

- Python
- Natural Language Processing (NLP)
- Scikit-learn
- TF-IDF Vectorizer
- LinearSVC
- Streamlit
- Joblib

## 🧠 Machine Learning Workflow

1. Text preprocessing and cleaning
2. Splitting data into training and testing sets
3. Converting text into numerical features using TF-IDF
4. Training a LinearSVC classification model
5. Evaluating model performance
6. Deploying the model using Streamlit

## 📊 Model Performance

| Metric | Result |
|---|---|
| Model | LinearSVC |
| Feature Extraction | TF-IDF |
| Test Accuracy | 89.19% |
| Number of Classes | 6 |

*Accuracy is based on the current test-set evaluation.*

## 📂 Project Structure

```text
NLP-Based-Emotion-Detection/
│
├── app.py
├── emotion_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
└── LICENSE
```

## ⚙️ Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/alkashbaig/NLP-Based-Emotion-Detection.git
```

### 2. Navigate to the project directory

```bash
cd NLP-Based-Emotion-Detection
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 Future Improvements

- Improve classification performance across all six emotions.
- Add prediction confidence scores using probability calibration.
- Improve text preprocessing.
- Enhance the Streamlit user interface.
- Evaluate model performance using cross-validation.

## 👨‍💻 Author

**Alkash Baig**

B.Tech – Electrical and Computer Engineering  
Jamia Millia Islamia

[GitHub](https://github.com/alkashbaig)

## 📜 License

This project is licensed under the MIT License.