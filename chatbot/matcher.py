"""
Matches a user's question against the FAQ list using TF-IDF vectors
and cosine similarity — the classic, lightweight approach to intent
matching for small-to-medium FAQ sets (no heavy ML model needed).
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .faq_data import FAQS
from .preprocess import preprocess

# Confidence threshold: below this, we admit we don't have a good answer.
SIMILARITY_THRESHOLD = 0.25


class FAQMatcher:
    def __init__(self, faqs=None):
        self.faqs = faqs if faqs is not None else FAQS
        self._questions_processed = [preprocess(f["question"]) for f in self.faqs]

        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(self._questions_processed)

    def get_best_match(self, user_question: str):
        """
        Returns (answer, matched_question, score) for the best-matching
        FAQ, or (fallback_message, None, score) if nothing scores above
        the confidence threshold.
        """
        processed = preprocess(user_question)

        if not processed.strip():
            return (
                "I didn't quite catch that — could you rephrase your question?",
                None,
                0.0,
            )

        user_vector = self.vectorizer.transform([processed])
        similarities = cosine_similarity(user_vector, self.faq_vectors)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < SIMILARITY_THRESHOLD:
            return (
                "I'm not sure I have an answer for that. Could you rephrase, "
                "or try asking about something else related to our product?",
                None,
                float(best_score),
            )

        best_faq = self.faqs[best_idx]
        return best_faq["answer"], best_faq["question"], float(best_score)
