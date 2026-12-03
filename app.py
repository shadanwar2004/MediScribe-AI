
import os
import joblib
import pandas as pd
import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

BASE = "/kaggle/working/mediscribe_ai"
MODEL_DIR = os.path.join(BASE, "models")
DATA_DIR = os.path.join(BASE, "processed", "model_ready")
EVAL_DIR = os.path.join(BASE, "evaluation")

st.set_page_config(page_title="MediScribe AI", page_icon="🏥")
st.title("🏥 MediScribe AI")
st.caption("Clinical abbreviation support and English-to-Hindi patient instruction translation")

@st.cache_resource
def load_components():
    vectorizer = joblib.load(os.path.join(MODEL_DIR, "tfidf_vectorizer.joblib"))
    knn = joblib.load(os.path.join(MODEL_DIR, "tfidf_knn_model.joblib"))

    train = pd.read_csv(os.path.join(DATA_DIR, "medal_train_model.csv"))

    tokenizer = AutoTokenizer.from_pretrained(
        os.path.join(MODEL_DIR, "hindi_translation")
    )
    translator = AutoModelForSeq2SeqLM.from_pretrained(
        os.path.join(MODEL_DIR, "hindi_translation")
    )

    return vectorizer, knn, train, tokenizer, translator

try:
    vectorizer, knn, train, tokenizer, translator = load_components()
    st.success("Models loaded successfully.")
except Exception as e:
    st.error(f"Could not load model files: {e}")
    st.stop()

st.header("1. Clinical Abbreviation Resolver")

abbreviation = st.text_input("Enter abbreviation", "OD")
context = st.text_area(
    "Enter clinical context",
    "The prescription mentions OD after the medicine name."
)

if st.button("Resolve Abbreviation"):
    query = abbreviation.strip() + " " + context.strip()
    query_vector = vectorizer.transform([query])

    distances, indices = knn.kneighbors(
        query_vector, n_neighbors=5
    )

    candidates = []
    for distance, index in zip(distances[0], indices[0]):
        expansion = str(train.iloc[index]["target_text"])
        if expansion not in [x[0] for x in candidates]:
            candidates.append((expansion, round(1 - float(distance), 4)))

    st.subheader("Retrieved candidates")
    for rank, (candidate, score) in enumerate(candidates, 1):
        st.write(f"{rank}. {candidate} — similarity: {score:.4f}")

    st.warning(
        "Research retrieval output only. Similarity is not a probability "
        "or proof of correctness. Clinician verification is mandatory. "
        "Do not use this output to make medication decisions."
    )

st.divider()
st.header("2. English to Hindi Translation")

english = st.text_area(
    "Enter a patient instruction in English",
    "Drink enough water and take the prescribed medicine as directed."
)

if st.button("Translate to Hindi"):
    inputs = tokenizer(
        english,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.no_grad():
        output = translator.generate(
            **inputs,
            max_new_tokens=120
        )

    hindi = tokenizer.decode(output[0], skip_special_tokens=True)
    st.subheader("Hindi translation")
    st.write(hindi)

    st.warning(
        "Translation is an experimental draft. A qualified healthcare "
        "professional must review it before patient use."
    )

st.divider()
st.caption(
    "MediScribe AI | Prototype using de-identified MeDAL data "
    "and synthetic clinical reference examples. Not clinically validated."
)
