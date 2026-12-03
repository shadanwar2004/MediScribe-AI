# MediScribe AI — Project Report
**AI Engineer Trainee | Small Language Models (Healthcare)**

## 1. Objective and scope
MediScribe AI is an experimental local prototype addressing two tasks from the assignment: (1) resolve clinical abbreviations using sentence context and (2) simplify discharge instructions in English and one Indian language. The intended workflow is human-in-the-loop: a qualified clinician must check every output. This submission reports completed work and clearly identifies uncompleted requirements.

## 2. Data and preparation
The abbreviation-resolution workflow used a prepared MeDAL subset with 30,000 training samples, 4,985 validation samples and 4,972 test samples. A split-ID check recorded zero overlap between the prepared splits. The project also contains an authored 100-item abbreviation test set covering 20 abbreviations with five contexts each, including Indian clinical shorthand (for example BD, TDS, QID, HS, SOS, PRN and OD). The CSV includes context, expected expansion, category/data type and a clinician-review indicator.

No real patient records should be used. The exact MeDAL source record, download date and licence/terms must be checked against the downloaded source documentation and entered before final submission; these details are not asserted here because they have not been verified in the available project record. The 100-item set is an authored test set, not a scored result set unless predictions are evaluated against its labels.

## 3. Method
### Task 1: contextual abbreviation resolution
A TF-IDF vectorizer represents text and a K-Nearest Neighbors retrieval model returns candidate expansions. Rule-based handling supports selected abbreviations and human review is used for uncertain cases. This is a retrieval baseline, not a fine-tuned language model.

### Task 2: instruction simplification
Qwen2.5-0.5B-Instruct was integrated experimentally for English simplification without fine-tuning. A separate controlled Hindi template generates outputs for supported structured fields; it is not a general-purpose medical translation model. Basic safety checks inspect selected markers such as medication quantity, strength, duration and frequency. These checks are limited and cannot guarantee semantic equivalence.

## 4. Results
| Evaluation | Recorded result |
|---|---:|
| MeDAL train / validation / test | 30,000 / 4,985 / 4,972 |
| TF-IDF/KNN validation accuracy | 31.76% |
| Average similarity | 0.3191 |
| Suggestions at similarity threshold 0.30 | 2,783 |
| Accuracy among suggestions | 40.86% |
| Routed for human review | 2,202 (44.17%) |
| Authored abbreviation test set | 100 items |

The retrieval baseline has limited accuracy. Similarity values are not calibrated confidence probabilities. The suggestion subset also has low measured accuracy, so suggestions must be treated as candidates for review, not reliable clinical answers.

A documented simplification failure changed “BD” (twice daily) to “every day”; the frequency-preservation check flagged the mismatch. This is a concrete example of a clinically important failure and supports mandatory human review.

## 5. Safety, limitations and incomplete evaluation
The following assignment requirements were not completed and are not claimed as results:
- Qwen fine-tuning or LoRA/QLoRA training; no trained adapter or merged weights are available.
- Full comparison of three baselines (untrained base model, 7B–14B open model and simple non-model baseline). Only the TF-IDF/KNN retrieval baseline is reported.
- Readability score, factual-consistency percentage and omission rate.
- A complete 20–30-prompt adversarial evaluation.
- GPU memory measurement and CPU tokens-per-second measurement.
- Comprehensive English/Hindi evaluation.
- Demo recording, unless separately supplied with the submission.

The system is not for diagnosis, treatment recommendation or medication decision-making. It must not add, remove or change dose, route, frequency, duration or other clinical facts. Ambiguous shorthand requires clinician clarification. Automated checks are basic string/marker checks and do not replace clinical validation.

## 6. Reproducibility and artifacts
The repository includes the Streamlit application, source modules, TF-IDF/KNN artifacts, prepared dataset files, Kaggle notebook, requirements file and 100-item CSV. See `README.md` for local setup and launch instructions. A clean-machine offline installation has not been fully verified; the Qwen model may require a prior model-cache download.

## 7. Conclusion
The completed work is a functional development prototype with a prepared MeDAL retrieval baseline, a 100-item authored abbreviation set, experimental English simplification, a controlled Hindi template and basic safety checks. It does not satisfy the fine-tuned SLM or complete evaluation requirements. Results are intentionally reported as partial, and the prototype is not clinically validated.

## Appendix: data-source record to verify
Before final submission, fill in the verified source metadata for MeDAL: exact source/repository or Zenodo record, download date, licence/terms, and any preprocessing performed. Do not guess these details.
