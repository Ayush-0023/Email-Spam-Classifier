# Email Spam Classifier 📧🚫

A Machine Learning based **Email/SMS Spam Classifier** built using **Natural Language Processing (NLP)** and **Naive Bayes Algorithm**.  
The application can classify whether a message is **Spam** or **Not Spam (Ham)** through an interactive **Streamlit web app**.

---

# 🚀 Features

- Clean and simple Streamlit interface
- Performs text preprocessing using NLP techniques
- Uses **Bag of Words (CountVectorizer)** for feature extraction
- Trained using **Bernoulli Naive Bayes**
- Detects spam messages with high precision
- Real-time prediction for Email/SMS messages

---

# 📂 Project Structure

```bash
Email-Spam-Classifier/
│
├── spam-detection.ipynb
├── spam.csv
├── app.py
├── count-vectorizer.pkl
├── bernoulliNB-model.pkl
└── README.md
```

---

# 🛠️ Tech Stack

## Programming Language
- Python

## Libraries & Frameworks
- NumPy
- Pandas
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- Streamlit
- Pickle
- WordCloud

---

# 📊 Machine Learning Workflow

## 1. Data Cleaning
- Removed unnecessary columns
- Renamed columns for better readability
- Converted target labels into numerical form
- Removed duplicate records

## 2. Exploratory Data Analysis (EDA)
- Checked class distribution
- Analyzed:
  - Number of characters
  - Number of words
  - Number of sentences
- Visualized spam vs ham patterns using:
  - Pie charts
  - Histograms
  - Heatmaps
  - WordClouds

## 3. Text Preprocessing (NLP)

The following preprocessing steps were applied:

- Lowercasing
- Tokenization
- Removing special characters
- Removing stopwords
- Removing punctuation
- Stemming using Porter Stemmer

## 4. Feature Engineering

Used **Bag of Words (BoW)** approach with:

```python
CountVectorizer()
```

to convert text into numerical vectors.

---

# 🤖 Models Used

The following Naive Bayes models were tested:

- Gaussian Naive Bayes
- Multinomial Naive Bayes
- Bernoulli Naive Bayes

## ✅ Final Model Selected
**Bernoulli Naive Bayes**

### Reason
- Best precision score on imbalanced dataset

---

# 📈 Model Evaluation

Evaluation metrics used:

- Accuracy Score
- Precision Score
- Confusion Matrix

Since the dataset is imbalanced, **Precision** was considered the most important metric.

---

# 💻 Streamlit Web App

The project includes a Streamlit web application where users can:

1. Enter an Email/SMS message
2. Click on **Predict**
3. Get prediction:
   - Spam
   - Not Spam

---

# ▶️ Run Locally

## 1. Clone the repository

```bash
git clone https://github.com/your-username/Email-Spam-Classifier.git
```

## 2. Navigate to project folder

```bash
cd Email-Spam-Classifier
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Run the Streamlit app

```bash
streamlit run app.py
```

---

# 📷 Sample Output

| Input Message | Prediction |
|---|---|
| Congratulations! You won a free iPhone. | Spam |
| Hey, are we meeting tomorrow? | Not Spam |

---

# 📚 Concepts Used

- Natural Language Processing (NLP)
- Text Vectorization
- Bag of Words
- Naive Bayes Classification
- Machine Learning Pipeline
- Streamlit Deployment

---

# 🔮 Future Improvements

- Add TF-IDF Vectorizer
- Improve UI/UX
- Try different models & find the best one

---

# 👨‍💻 Author

#### Ayush

