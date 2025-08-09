from flask import Flask, request, render_template
import nltk
import pickle
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')


lemmatizer = WordNetLemmatizer()

# Load model and vectorizer
with open('spam_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

app = Flask(__name__)



def preprocess_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        if i not in stopwords.words('english') :
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        y.append(lemmatizer.lemmatize(i))
    return " ".join(y)


@app.route('/', methods=['GET', 'POST'])

def index():
    result = ""
    if request.method == 'POST':
        message = request.form['message']
        transformed_sms = preprocess_text(message)
        vector_input = vectorizer.transform([transformed_sms])
        prediction = model.predict(vector_input)[0]

        if prediction == 1:
            result = "❗ This is a SPAM message!"
        else:
            result = "✅ This is NOT a spam message."

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
