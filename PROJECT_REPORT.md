# MediScribe AI
## Healthcare Small Language Model Research Prototype

### 1. Abstract

MediScribe AI is an experimental healthcare language-support prototype
designed to explore contextual clinical abbreviation resolution and
English-to-Hindi patient instruction translation.

The project investigates how lightweight NLP and language models can
support healthcare communication while keeping sensitive information
within controlled environments.

The prototype uses de-identified biomedical data and synthetic
clinical examples. It is not clinically validated and is not intended
for independent clinical decision-making.

### 2. Problem Statement and Objectives

Clinical abbreviations may have different meanings depending on their
context. Unclear abbreviations can create communication difficulties
between healthcare professionals and patients.

Patient instructions may also be difficult to understand, particularly
when they are written in technical English.

The objectives are:
- Build a contextual abbreviation retrieval prototype.
- Explore English-to-Hindi patient instruction translation.
- Evaluate retrieval performance using a biomedical dataset.
- Create a synthetic clinical abbreviation reference test set.
- Introduce confidence-based suggestions and mandatory human review.
- Demonstrate the components through a Streamlit interface.

### 3. Dataset and Preprocessing

The MeDAL dataset was used as the biomedical abbreviation source.
It contains medical abstracts, abbreviation locations and expansion
labels.

A prepared sample was created:

| Split | Records |
|---|---:|
| Training | 30,000 |
| Validation | 4,985 |
| Testing | 4,972 |

Preprocessing included:
- Extracting abbreviation context.
- Preparing input and target text.
- Removing duplicate records.
- Removing abstract-ID overlap between splits.
- Checking missing values and dataset consistency.

A separate synthetic clinical reference dataset containing 100 cases
across 20 abbreviations was also created.

MeDAL is a biomedical abstract dataset and does not directly represent
Indian prescriptions or hospital discharge instructions.

### 4. Methodology and System Architecture

The prototype contains the following components.

#### 4.1 Abbreviation Resolver

A word-level TF-IDF vectorizer converts abbreviation and context
text into numerical features.

A cosine-distance nearest-neighbour model retrieves similar examples
from the training dataset and returns candidate expansions.

The resolver is a retrieval baseline, not a fine-tuned language model.

#### 4.2 Confidence and Human Review

The system calculates similarity from cosine distance.

An experimental threshold of 0.30 was used to demonstrate
confidence-based routing.

The similarity score is not a calibrated probability and cannot
guarantee correctness. Clinician verification remains mandatory.

#### 4.3 Language Model Exploration

Google FLAN-T5 Small was downloaded and loaded successfully.
Zero-shot experiments showed limitations in following medical
simplification instructions.

Fine-tuning was not completed. Therefore, no fine-tuned FLAN-T5
performance is claimed.

#### 4.4 Hindi Translation

A multilingual translation model was loaded and integrated to
translate English patient instructions into Hindi.

Example outputs were generated and inspected. Translation quality,
factual consistency and clinical safety have not been independently
validated.

#### 4.5 Application Interface

A Streamlit application provides:
- Clinical abbreviation retrieval.
- Candidate expansion display.
- Similarity scores and clinician-review warnings.
- English-to-Hindi translation.

A temporary Cloudflare tunnel was used to demonstrate the application.

### 5. Experimental Results

#### 5.1 TF-IDF Retrieval Evaluation

| Metric | Result |
|---|---:|
| Validation records | 4,985 |
| Top-1 validation accuracy | 31.76% |
| Average similarity | 0.3191 |
| Similarity threshold | 0.30 |
| Suggestions generated | 2,783 |
| Accuracy among suggestions | 40.86% |
| Mandatory human-review cases | 2,202 |
| Human-review percentage | 44.17% |

These results show that contextual retrieval can identify candidate
expansions, but prediction errors remain substantial.

#### 5.2 Synthetic Clinical Reference Evaluation

| Metric | Result |
|---|---:|
| Test cases | 100 |
| Correct reference matches | 100 |
| Accuracy | 100% |

This test uses a predefined synthetic abbreviation mapping.
It validates the reference lookup component on its constructed test
cases, not the generalisation or clinical accuracy of the MeDAL model.

#### 5.3 Safety Evaluation

All 100 synthetic reference cases were routed for clinician review.
No automatic clinical authorization was permitted.

The system also demonstrated context-sensitive review routing
for ambiguous and unknown abbreviations.

### 6. Limitations

- MeDAL is based on biomedical abstracts rather than clinical
  prescription records.
- The retrieval model has limited validation accuracy.
- Similarity scores are not calibrated confidence probabilities.
- FLAN-T5 Small was loaded but not fine-tuned.
- Hindi translation has not undergone formal clinical evaluation.
- The synthetic test set is limited and cannot represent all
  real-world clinical scenarios.
- No direct benchmark against published GPT-4 or LLaMA results
  was completed in this prototype.
- No real-world clinical deployment or DPDP compliance audit
  has been performed.

### 7. Privacy and Safety

Only de-identified biomedical data and synthetic clinical examples
were used in this prototype.

No real patient records should be entered into the demonstration.

The application is an experimental research tool. It must not be
used for diagnosis, medication selection, dosage decisions or
independent patient-care decisions.

Qualified healthcare professionals must verify abbreviation
expansions and translated instructions before clinical use.

### 8. Future Scope

- Fine-tune a small language model using suitable instruction data.
- Expand Indian clinical abbreviation coverage.
- Develop a larger independently reviewed clinical test set.
- Evaluate factual consistency and omission rates in translations.
- Conduct human evaluation with qualified healthcare professionals.
- Compare results with published GPT-4 and LLaMA benchmarks using
  comparable datasets and evaluation protocols.
- Explore secure local deployment in hospital environments.

### 9. Conclusion

MediScribe AI demonstrates a prototype combining biomedical text
retrieval, synthetic clinical reference lookup, multilingual
translation and human-review routing.

The experiments establish a functional proof of concept, while
also highlighting the limitations of retrieval accuracy and the
need for stronger clinical evaluation.

The system prioritises clinician oversight and responsible use
rather than autonomous clinical decisions.