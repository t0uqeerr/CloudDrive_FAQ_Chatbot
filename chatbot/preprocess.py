"""
Text preprocessing using NLTK.

Steps: lowercase -> tokenize -> remove punctuation/stopwords -> lemmatize.

If NLTK's downloadable resources (punkt, stopwords, wordnet) aren't
available yet, this module downloads them automatically on first run.
If a machine has no internet access at all, it falls back to a basic
regex tokenizer and a built-in stopword list so the chatbot still works.
"""

import re
import string

_NLTK_READY = False

try:
    import nltk
    from nltk.corpus import stopwords
    from nltk.stem import WordNetLemmatizer
    from nltk.tokenize import word_tokenize

    def _ensure_nltk_data():
        resources = [
            ("tokenizers/punkt", "punkt"),
            ("tokenizers/punkt_tab", "punkt_tab"),
            ("corpora/stopwords", "stopwords"),
            ("corpora/wordnet", "wordnet"),
        ]
        for path, pkg in resources:
            try:
                nltk.data.find(path)
            except LookupError:
                nltk.download(pkg, quiet=True)

    _ensure_nltk_data()
    _STOPWORDS = set(stopwords.words("english"))
    _LEMMATIZER = WordNetLemmatizer()
    _NLTK_READY = True

except Exception:
    # Fallback: no internet / NLTK data unavailable. Use a minimal
    # built-in stopword list so the app still runs.
    _STOPWORDS = {
        "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
        "do", "does", "did", "have", "has", "had", "i", "you", "he", "she",
        "it", "we", "they", "my", "your", "his", "her", "its", "our", "their",
        "to", "of", "in", "on", "for", "with", "at", "by", "from", "up",
        "about", "into", "over", "after", "and", "or", "but", "if", "so",
        "than", "that", "this", "these", "those", "can", "could", "will",
        "would", "should", "what", "how", "when", "where", "why", "who",
    }
    _LEMMATIZER = None


def preprocess(text: str) -> str:
    """
    Clean and normalize text for similarity matching.
    Returns a single space-joined string of processed tokens
    (this is the format scikit-learn's TfidfVectorizer expects).
    """
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))

    if _NLTK_READY:
        tokens = word_tokenize(text)
    else:
        tokens = re.findall(r"[a-z0-9]+", text)

    tokens = [t for t in tokens if t not in _STOPWORDS and t.strip()]

    if _LEMMATIZER is not None:
        tokens = [_LEMMATIZER.lemmatize(t) for t in tokens]

    return " ".join(tokens)
