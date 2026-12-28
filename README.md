# 😊 NLP-Based Emotion Detection

An end-to-end Natural Language Processing and Machine Learning project that identifies human emotions from text using TF-IDF vectorization and Linear Support Vector Classification (LinearSVC).

The model classifies text into six emotional categories: Sadness, Anger, Love, Surprise, Fear, and Joy.

## 🚀 Live Demo

**Try the application:** https://nlp-based-emotion-detection-by-alkash.streamlit.app/

## 📊 Dataset

This project uses the **Emotions Dataset for NLP** by Praveen Govi.

- **Dataset:** [Emotions Dataset for NLP – Kaggle](https://www.kaggle.com/datasets/praveengovi/emotions-dataset-for-nlp)
- **Format:** Text files separated by semicolons.
- **Features:** Text and Emotion labels.
- **Training samples:** 16,000
- **Number of emotion classes:** 6

### Dataset Structure

The dataset contains three files:

| File | Purpose |
|---|---|
| `train.txt` | Training data |
| `test.txt` | Testing data |
| `val.txt` | Validation data |

### Emotion Categories

| Encoded Label | Emotion |
|---:|---|
| 0 | Sadness |
| 1 | Anger |
| 2 | Love |
| 3 | Surprise |
| 4 | Fear |
| 5 | Joy |

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **NLP:** NLTK
- **Feature Extraction:** CountVectorizer, TF-IDF
- **Machine Learning:** Scikit-learn
- **Models:** Multinomial Naive Bayes, Logistic Regression, SVC, LinearSVC
- **Deployment:** Streamlit
- **Model Persistence:** Joblib

## 🧹 Text Preprocessing

The following preprocessing techniques were applied:

1. Lowercase conversion
2. Removal of punctuation
3. Removal of numerical characters
4. Removal of emojis and non-ASCII characters
5. Removal of English stopwords

## 🧠 Model Development

Multiple machine learning algorithms were experimented with:

- Multinomial Naive Bayes
- Logistic Regression
- Support Vector Classifier (SVC)
- Linear Support Vector Classifier (LinearSVC)

### Feature Extraction

Two approaches were explored:

- Bag of Words (CountVectorizer)
- TF-IDF (Term Frequency–Inverse Document Frequency)

**Final Model:** LinearSVC with TF-IDF features.

## 📈 Model Performance

The final LinearSVC model achieved **89.19% test accuracy**.

### Classification Results

| Emotion | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Sadness | 0.93 | 0.93 | 0.93 |
| Anger | 0.89 | 0.88 | 0.88 |
| Love | 0.83 | 0.74 | 0.78 |
| Surprise | 0.88 | 0.70 | 0.78 |
| Fear | 0.87 | 0.85 | 0.86 |
| Joy | 0.89 | 0.94 | 0.91 |

| Overall Metric | Score |
|---|---:|
| Accuracy | 89.19% |
| Macro F1-score | 0.86 |
| Weighted F1-score | 0.89 |

*Evaluation was performed on 3,200 test samples.*

## 📂 Project Structure

```text
NLP-Based-Emotion-Detection/
│
├── app.py
├── emotion-detection-using-nlp.ipynb
├── emotion_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/alkashbaig/NLP-Based-Emotion-Detection.git
```

### 2. Navigate to the project directory

```bash
cd NLP-Based-Emotion-Detection
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

Activate on macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`.

## 📦 Saved Model Files

- `emotion_model.pkl`: Trained LinearSVC model.
- `tfidf_vectorizer.pkl`: Fitted TF-IDF vectorizer.

Both files are required to run the application.

## 🔮 Future Improvements

- Improve classification performance for Love and Surprise categories.
- Perform hyperparameter optimization using cross-validation.
- Add calibrated prediction confidence scores.
- Improve text preprocessing and generalization.
- Enhance the Streamlit interface.

## 👨‍💻 Author

**Alkash Baig**

B.Tech – Electrical and Computer Engineering  
Jamia Millia Islamia

- GitHub: [@alkashbaig](https://github.com/alkashbaig)

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgements

- Dataset: [Praveen Govi – Emotions Dataset for NLP](https://www.kaggle.com/datasets/praveengovi/emotions-dataset-for-nlp)
- Scikit-learn documentation
- NLTK documentation
- Streamlit documentation