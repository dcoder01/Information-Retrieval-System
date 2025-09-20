import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Initialize the stemmer and stop words list
stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(text):
    # a. Convert to lowercase
    text = text.lower()
    
    # b. Remove special characters
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    # c. Remove leading/trailing/multiple whitespaces
    text = ' '.join(text.split())
    
    # d. Tokenize the document
    tokens = text.split(' ') # without NLTK
    
    # e. Remove stop words
    tokens = [word for word in tokens if word not in stop_words]
    
    # f. Perform Porter's stemming
    tokens = [stemmer.stem(word) for word in tokens]
    
    return tokens
