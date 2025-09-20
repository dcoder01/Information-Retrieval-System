## Information Retrieval Assignment

### Prerequisites

- Python 3.x
- `pip` or `uv` (or any other Python package installer of your choice)

### Setup

1. Initialise a virtual environment.

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it (On Windows)
venv\Scripts\activate.bat

# Install the required packages
pip install -r requirements.txt
```
 
2. **Download NLTK data**: Run the following commands in Python shell.

```
import nltk
nltk.download('stopwords')
```

### Running

1. **Prepare the corpus**: Add your documents to `data/corpus.txt`. Each line must be in the format `DOC_ID document_text`. The DOC_ID must be an integer, followed by a space or tab, and then the sentence.

```
1 This is the first sentence.
2 This is another sentence.
```

Note: You may use `scraper.py` to scrape 100 entries from The Hindu news site to populate the corpus.

2. **Add queries**: Add your boolean "AND" queries to `data/queries.txt`, with one query per line.

```
first sentence
another example
```

3. Run the main.py script from the root directory of the project.

```bash
python main.py
```
The results will be saved in the `output/` directory.