# MediScribe AI — Model/System Card

**Version:** Development prototype  
**Status:** Experimental; not clinically validated  
**Intended domain:** Healthcare documentation assistance research

## System overview
MediScribe AI combines:
- Rule-based abbreviation handling and TF-IDF + KNN retrieval for contextual abbreviation suggestions.
- Experimental Qwen2.5-0.5B-Instruct integration for English instruction simplification (pretrained model; no project fine-tuning).
- A controlled Hindi template for selected structured instructions.
- Basic marker-preservation checks for selected medication details.

## Intended use
Research and demonstration of clinical abbreviation resolution and patient-instruction simplification with mandatory clinician review. Not for direct patient care.

## Prohibited use
Do not use for diagnosis, treatment selection, prescribing, dose calculation, medication changes, emergency triage or autonomous patient communication. Never rely on output without qualified clinician review.

## Data
The abbreviation workflow used a prepared MeDAL subset (30,000 train / 4,985 validation / 4,972 test) and an authored 100-item abbreviation test set. No real patient records should be used. Exact external dataset source, download date and licence/terms require verification from the source record before publication.

## Evaluation
- TF-IDF/KNN validation accuracy: 31.76%.
- Average similarity: 0.3191 (not a calibrated probability).
- At threshold 0.30: 2,783 suggestions; accuracy among suggestions 40.86%; 2,202 cases routed for human review (44.17%).
- A simplification test exposed a frequency error: BD (twice daily) was rendered as every day and the basic safety check flagged the mismatch.

No complete readability, factual-consistency, omission-rate, adversarial-prompt, GPU-memory, CPU-throughput or comprehensive bilingual evaluation is available. No full three-baseline comparison is available.

## Limitations and risks
The retrieval baseline has low validation accuracy. Abbreviation meanings depend on context and regional practice. Similarity is not calibrated confidence. The Qwen integration is not fine-tuned and may omit or alter clinical facts. Hindi output is template-based and limited to supported structured inputs. Basic checks cannot detect every semantic error.

## Human oversight and safety
Every output must be checked by a qualified healthcare professional against the original source. If an abbreviation or instruction is ambiguous, do not guess; request clarification. Never change medication dose, strength, route, frequency, duration or warnings.

## Model artifacts
The available learned/retrieval artifacts are the TF-IDF vectorizer and KNN retrieval model. No fine-tuned SLM adapter or merged weights were produced.
