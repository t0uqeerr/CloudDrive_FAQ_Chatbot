# FAQ Chatbot

A simple FAQ chatbot: it takes a user's question, matches it against a
set of pre-written FAQs using NLP preprocessing (NLTK) and TF-IDF +
cosine similarity (scikit-learn), and returns the best-matching answer
through a small web chat UI (Flask).

## How it works

1. **`chatbot/faq_data.py`** — the FAQ list (question/answer pairs).
2. **`chatbot/preprocess.py`** — cleans text: lowercase, tokenize,
   remove stopwords/punctuation, lemmatize (using NLTK).
3. **`chatbot/matcher.py`** — turns all FAQ questions into TF-IDF
   vectors at startup. When a user asks something, it's preprocessed
   and vectorized the same way, then compared to every FAQ vector with
   cosine similarity. The highest-scoring FAQ's answer is returned —
   unless the score is below a confidence threshold (0.25), in which
   case the bot admits it doesn't know.
4. **`app.py`** — Flask server with two routes: `/` serves the chat
   page, `/get_response` takes a JSON `{"message": "..."}` and returns
   the matched answer + which FAQ it matched + the similarity score.
5. **`templates/` + `static/`** — the chat UI. Sends each message to
   `/get_response` and renders the reply, along with a small
   "match %" indicator so you can see how confident the match was.

## Setup

```bash
cd faq_chatbot
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

The first run downloads a few small NLTK datasets (stopwords, tokenizer,
lemmatizer) automatically — this needs an internet connection once. If
no connection is available, the app falls back to a built-in stopword
list so it still runs.

## Customizing it for your own topic/product

Open `chatbot/faq_data.py` and replace the `FAQS` list with your own
questions and answers. Two tips for better matching:

- **Add multiple phrasings of the same question** as separate entries
  pointing to the same answer (e.g. "How do I reset my password?" and
  "I forgot my password" both giving the reset-password answer). This
  is the single biggest lever for accuracy, since it teaches the model
  more of the ways real users phrase the same intent.
- Keep questions focused on one topic each — mixing two topics into
  one FAQ entry dilutes its keywords and hurts matching for both.

## Known limitation

This uses keyword-based TF-IDF matching, not true semantic
understanding — so a question needs to share *some* vocabulary with an
FAQ to match well (e.g. "phone" won't automatically connect to
"mobile device" unless a FAQ phrasing uses one of those words). For
better semantic matching, this could be swapped for sentence embeddings
(e.g. `sentence-transformers`) plus cosine similarity — same overall
architecture, better matching to reword the FAQs themselves.
