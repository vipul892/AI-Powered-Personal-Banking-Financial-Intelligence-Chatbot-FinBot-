import numpy as np
import pickle


model_filename = r"models/intent_classifier.pkl"
tfidf_filename = r"models/tfidf_model.pkl"

with open(model_filename, "rb") as file1:
    model = pickle.load(file1)

with open(tfidf_filename, "rb") as file2:
    vectorizer = pickle.load(file2)


def extract_intent(message):
    message = str(message).lower().strip()

    if not message:
        return {"intent": "unknown"}

    # Tokenize the message
    words = message.split()

    # Get TF-IDF vectors for known words
    word_vectors = [
        vectorizer.transform([word]).toarray()[0]
        for word in words
        if word in vectorizer.vocabulary_
    ]

    # Handle messages containing no known words
    if not word_vectors:
        return {"intent": "unknown"}

    # Average word vectors into one sentence vector
    message_vector = np.mean(word_vectors, axis=0).reshape(1, -1)

    # Predict intent
    scores = model.decision_function(message_vector)

    best_index = int(np.argmax(scores))
    predicted_intent = model.classes_[best_index]

    return {
        "intent": predicted_intent
    }