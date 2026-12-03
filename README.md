# MediScribe AI
### Healthcare Small Language Model Prototype

## 1. Project Overview

MediScribe AI is a prototype designed to explore contextual clinical
abbreviation resolution and bilingual patient-instruction simplification
in English and Hindi.

The project explores lightweight NLP and language-model components
for potential local deployment in healthcare environments.

This is an experimental prototype, not a clinically validated medical
system.

## 2. Objectives

- Explore clinical abbreviation resolution.
- Retrieve possible medical abbreviation expansions using MeDAL.
- Support English-to-Hindi patient instruction translation.
- Simplify patient instructions using language models.
- Identify uncertain results and require clinician review.
- Evaluate model performance using synthetic test cases.

## 3. Technologies

- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF and Nearest Neighbors
- Hugging Face Transformers
- FLAN-T5 Small
- Multilingual Translation Model
- Kaggle Notebooks

## 4. Dataset

MeDAL was used as the biomedical abbreviation dataset.

A sampled dataset was prepared:

| Split | Records |
|---|---:|
| Training | 30,000 |
| Validation | 4,985 |
| Testing | 4,972 |

The MeDAL dataset contains biomedical research text.
It does not represent Indian prescriptions or discharge instructions.

A separate 100-item synthetic clinical abbreviation test set
was created for functional reference-lookup testing.

## 5. Experimental Results

### MeDAL TF-IDF Baseline

| Metric | Result |
|---|---:|
| Validation accuracy | 31.76% |
| Average similarity | 0.3191 |
| Suggestion accuracy at threshold 0.30 | 40.86% |

### Synthetic Clinical Reference Lookup

| Metric | Result |
|---|---:|
| Synthetic test cases | 100 |
| Correct reference lookups | 100 |
| Reference lookup accuracy | 100% |
| Mandatory clinician review | 100 |
| Automatic authorization | 0 |

The 100% result is a dictionary lookup against a synthetic test set
created using the same reference definitions. It is not independent
clinical validation or trained-model accuracy.

## 6. Safety and Human Review

- Every result requires clinician verification.
- Ambiguous abbreviations are flagged for context review.
- Unknown abbreviations are not automatically expanded.
- No output is authorized for independent clinical use.
- MeDAL retrieval candidates are treated as suggestions only.

## 7. Bilingual Capability

The prototype includes an English-to-Hindi translation component.
Translation examples were tested, but clinical translation quality
has not been independently validated.

## 8. Limitations

- MeDAL is a biomedical research dataset, not a prescription dataset.
- The TF-IDF baseline has limited exact-match performance.
- Synthetic test results do not establish clinical reliability.
- Language-model outputs may contain errors or omissions.
- Human evaluation is required before any real-world use.

## 9. Privacy and Responsible Use

The prototype uses public biomedical data and synthetic examples.
No real patient records should be uploaded or processed.

The project is intended for research and demonstration only.
It must not be used to make diagnoses, prescribe medicines,
or independently interpret real prescriptions.

## 10. Future Improvements

- Build a larger expert-reviewed Indian clinical abbreviation dataset.
- Evaluate contextual ambiguity using independent test data.
- Improve English and Hindi simplification quality.
- Conduct clinician-led factual consistency and omission evaluation.
- Benchmark additional small language models.

## 11. Author

MediScribe AI – Healthcare SLM Prototype