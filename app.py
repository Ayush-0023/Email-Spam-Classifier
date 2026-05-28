import streamlit as st
import pickle
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

ps = PorterStemmer()


def transform_text(text):

    text = text.lower()

    text = nltk.word_tokenize(text)

    y = []

    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)


# Load vectorizer and model
cv = pickle.load(open('count-vectorizer.pkl', 'rb'))

bnb = pickle.load(open('bernoulliNB-model.pkl', 'rb'))


# Title
st.title("Email/SMS Spam Classifier")


# Input box
input_sms = st.text_area("Enter the message")


# Prediction button
if st.button('Predict'):

    # 1. Preprocess
    transformed_sms = transform_text(input_sms)

    # 2. Vectorize
    vector_input = cv.transform([transformed_sms])

    # 3. Predict
    result = bnb.predict(vector_input)[0]

    # 4. Display
    if result == 1:
        st.header("Spam")

    else:
        st.header("Not Spam")