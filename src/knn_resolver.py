from functools import lru_cache
import os
import joblib
import pandas as pd


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "models")

DATA_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "model_ready",
    "medal_train_model.csv"
)


@lru_cache(maxsize=1)
def load_knn_components():

    vectorizer = joblib.load(
        os.path.join(MODEL_DIR, "tfidf_vectorizer.joblib")
    )

    knn = joblib.load(
        os.path.join(MODEL_DIR, "tfidf_knn_model.joblib")
    )

    train_data = pd.read_csv(DATA_PATH)

    return vectorizer, knn, train_data


def resolve_with_knn(query):

    vectorizer, knn, train_data = load_knn_components()

    query_vector = vectorizer.transform([query])

    distances, indices = knn.kneighbors(query_vector)

    results = []

    for distance, index in zip(distances[0], indices[0]):

        row = train_data.iloc[index]

        similarity = 1 - distance

        results.append({
            "abbreviation": row["abbreviation"],
            "expansion": row["expansion"],
            "similarity": round(float(similarity), 4),
            "context": row["context"]
        })

    return results

# -----------------------------------------
# CONFIDENCE-BASED HUMAN REVIEW
# -----------------------------------------

def classify_knn_confidence(results, threshold=0.30):

    if not results:
        return {
            "status": "HUMAN REVIEW REQUIRED",
            "confidence": 0.0,
            "message": "No matching medical records found."
        }

    best_match = results[0]
    confidence = best_match["similarity"]

    if confidence >= threshold:
        status = "SUGGESTION - HUMAN REVIEW REQUIRED"
        message = "A possible matching expansion was found."
    else:
        status = "LOW CONFIDENCE - HUMAN REVIEW REQUIRED"
        message = "Similarity is below the confidence threshold."

    return {
        "status": status,
        "confidence": confidence,
        "best_match": best_match,
        "message": message
    }