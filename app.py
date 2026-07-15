"""
Flask web app for the FAQ chatbot.

Run with:  python app.py
Then open: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify

from chatbot import FAQMatcher

app = Flask(__name__)
matcher = FAQMatcher()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"answer": "Please type a question.", "matched_question": None, "score": 0})

    answer, matched_question, score = matcher.get_best_match(user_message)

    return jsonify({
        "answer": answer,
        "matched_question": matched_question,
        "score": round(score, 3),
    })


if __name__ == "__main__":
    app.run(debug=True)
