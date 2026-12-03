# MediScribe AI
**Healthcare Documentation Assistant — Experimental Development Prototype**

MediScribe AI is a local prototype for two healthcare-documentation tasks:
1. Contextual clinical abbreviation resolution.
2. Simplification of patient discharge instructions in English, with a controlled Hindi template for supported structured inputs.

> **Safety notice:** This is a research/development prototype, not a medical device or a clinical decision-support system. It must not be used to diagnose, prescribe, calculate or modify doses, or make treatment decisions. Every output requires review by a qualified healthcare professional.

## Current implementation

### Task 1 — Abbreviation resolution
- Rule-based abbreviation handling combined with TF-IDF vectorization and K-Nearest Neighbors (KNN) retrieval.
- MeDAL data preparation: 30,000 training, 4,985 validation and 4,972 test samples.
- Reported validation accuracy: **31.76%**.
- Average similarity: **0.3191**.
- At a similarity threshold of 0.30: 2,783 suggestions; accuracy among suggestions 40.86%; 2,202 samples routed for human review (reported as 44.17%).
- Similarity is not a calibrated probability. The modest accuracy means predictions must not be trusted without review.

### Task 2 — Instruction simplification
- Experimental local integration of Qwen2.5-0.5B-Instruct for English simplification; no fine-tuning or LoRA training was completed.
- Basic preservation checks inspect selected medication markers such as quantity, strength, duration and frequency.
- A controlled Hindi template supports selected structured inputs. It is not a general-purpose or clinically validated medical translation model.
- An observed failure changed “BD” (twice daily) to “every day”; the safety check flagged the frequency loss. This illustrates why outputs must be reviewed.

## Repository contents
- `app/app.py` — Streamlit interface.
- `src/` — abbreviation resolution, simplification and basic safety-check modules.
- `models/` — TF-IDF/KNN model and vectorizer artifacts.
- `datasets/model_ready/` — prepared MeDAL training data.
- `mediscribe_100_item_test_set.csv` — project-created 100-item abbreviation test set.
- `mediscribe-ai-training.ipynb` — Kaggle training/data-preparation notebook.
- `requirements.txt` — Python dependencies.
- `PROJECT_REPORT.md` — project report.
- `MODEL_CARD.md` — model/system card.

## Run locally
Use Python 3.11 where possible.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app/app.py --server.address 127.0.0.1 --server.port 8502
```

Open `http://127.0.0.1:8502` in a browser.

The Qwen model may need to be downloaded and cached before an offline run. The project has not been verified as a fully offline, clean-machine installation; verify model availability and package compatibility in the target environment.

## Evaluation summary

| Item | Result |
|---|---:|
| MeDAL training samples | 30,000 |
| MeDAL validation samples | 4,985 |
| MeDAL test samples | 4,972 |
| TF-IDF/KNN validation accuracy | 31.76% |
| Average similarity | 0.3191 |
| Suggestions at threshold 0.30 | 2,783 |
| Accuracy among suggestions | 40.86% |
| Routed for human review | 2,202 (44.17%) |
| Own abbreviation test set | 100 items |

The 100-item set is an authored test set; it is not evidence of 100-item model accuracy unless predictions are run and scored against its expected labels.

## Known limitations and incomplete requirements
- No Qwen fine-tuning, LoRA/QLoRA training, or fine-tuned adapter/merged weights.
- The three-baseline comparison required by the assignment was not completed. The implemented TF-IDF/KNN system is the simple retrieval baseline; comparisons against an untrained base model and a 7B–14B open model are not reported.
- Readability, factual-consistency and omission-rate metrics were not calculated.
- A complete 20–30-prompt adversarial evaluation was not completed.
- GPU memory and CPU tokens/second were not measured.
- Comprehensive bilingual evaluation was not completed.
- A demo recording is not included unless separately added by the submitter.
- Dataset source download date and exact licence/terms must be verified from the source record before final submission; do not infer or invent them.

## Data and privacy
The project used the prepared MeDAL subset and a project-created 100-item abbreviation set. No real patient records should be added. Record the exact source, download date and licence/terms for every external dataset in the final report appendix after verifying the source documentation.

## Responsible use
- Do not use outputs directly for patient care.
- Do not alter medication dose, route, frequency, duration or other clinical instructions based on generated text.
- Escalate ambiguous abbreviations (especially context-dependent shorthand such as OD) to a clinician.
- Human review is mandatory. The automated checks are limited and do not establish clinical safety.

## Reproducibility
Install the dependencies, run the Streamlit command above, and use the included notebook and artifacts to inspect the data-preparation and retrieval-baseline workflow. Results in this README reflect the recorded project results; unmeasured metrics are explicitly left unreported.
