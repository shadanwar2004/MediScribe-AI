# MediScribe AI — Model Card

## 1. Model Overview
Project: MediScribe AI
Task: Clinical abbreviation retrieval and bilingual patient instruction support.
Language: English and Hindi.
Status: Experimental research prototype.

## 2. Intended Use
- Assist with contextual clinical abbreviation exploration.
- Retrieve possible abbreviation expansions from biomedical text.
- Generate experimental English-to-Hindi translations of patient instructions.
- Support research into locally deployable small language models.

## 3. Models and Components
- Abbreviation resolver: Word-level TF-IDF with cosine nearest-neighbour retrieval.
- Biomedical dataset: MeDAL.
- Language model: FLAN-T5 Small (loaded; fine-tuning not completed).
- Hindi translation: Multilingual translation model.
- Interface: Streamlit.

## 4. Dataset
MeDAL de-identified biomedical abbreviation dataset.
Prepared sample:
- Training: 30,000 records
- Validation: 4,985 records
- Test: 4,972 records

A separate 100-item synthetic clinical abbreviation test set was created.
The synthetic reference evaluation achieved 100% accuracy using the
explicit reference mapping. This is not evidence of clinical accuracy.

## 5. Evaluation
TF-IDF validation accuracy: 31.76%.
Average validation similarity: 0.3191.
At similarity threshold 0.30:
- Suggestions: 2,783
- Accuracy among suggestions: 40.86%
- Routed for mandatory review: 2,202 (44.17%)

The similarity score is not a calibrated probability.

Synthetic clinical reference evaluation:
- Test cases: 100
- Reference matches: 100
- Accuracy: 100%

This evaluation uses a predefined synthetic reference mapping and does
not establish real-world clinical performance.

## 6. Limitations
- MeDAL contains biomedical abstracts, not real-world prescriptions.
- Indian prescription abbreviations can be ambiguous.
- The retrieval model can return incorrect candidates.
- FLAN-T5 Small was loaded but not fine-tuned.
- Translation quality and clinical factual consistency have not been
  independently validated.
- The system has not undergone clinical validation.

## 7. Safety
This prototype must not be used for diagnosis, prescribing, dosage
decisions, or independent patient-care decisions.

Every abbreviation expansion and translated instruction requires
qualified clinician review before any clinical use.

No real patient information should be entered.

## 8. Privacy
The prototype uses de-identified biomedical data and synthetic
clinical examples. It is intended for local or controlled research
deployment. No claim of DPDP compliance or production security
certification is made.

## 9. Development Status
Research prototype and assignment submission.
Not approved for clinical deployment.