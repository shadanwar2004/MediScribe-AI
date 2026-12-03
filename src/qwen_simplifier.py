import re
import torch
import streamlit as st

from transformers import AutoTokenizer, AutoModelForCausalLM


MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"


@st.cache_resource(show_spinner="Loading Qwen model...")
def load_qwen_model():

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_NAME,
        local_files_only=True
    )

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float32,
        local_files_only=True
    )

    model.eval()

    return tokenizer, model


def simplify_english_with_qwen(original_instruction):

    tokenizer, model = load_qwen_model()

    messages = [
        {
            "role": "system",
            "content": (
                "You are an experimental clinical instruction "
                "simplification assistant. Preserve all medical "
                "details exactly. Never guess ambiguous abbreviations. "
                "Return only the simplified instruction."
            )
        },
        {
            "role": "user",
            "content": (
                "Simplify this clinical instruction in plain English. "
                "Preserve medication, dosage, strength, frequency, "
                "timing, duration and follow-up details. "
                "Do not add or remove medical information.\n\n"
                f"Original instruction:\n{original_instruction}"
            )
        }
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=160,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    generated_tokens = outputs[0][
        inputs["input_ids"].shape[1]:
    ]

    return tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    ).strip()


def check_qwen_frequency_preservation(
    original_text,
    generated_text
):

    frequency_map = {
        "BD": [
            "twice daily",
            "two times daily",
            "2 times daily",
            "two times a day"
        ],
        "TDS": [
            "three times daily",
            "three times a day",
            "3 times daily"
        ],
        "QID": [
            "four times daily",
            "four times a day",
            "4 times daily"
        ],
        "HS": [
            "at bedtime",
            "before bedtime"
        ],
        "SOS": [
            "as needed",
            "if required",
            "when required"
        ],
        "PRN": [
            "as needed",
            "if required",
            "when required"
        ]
    }

    original_upper = original_text.upper()
    generated_lower = generated_text.lower()

    detected = []
    missing = []
    ambiguous = []

    for abbreviation, equivalents in frequency_map.items():

        if re.search(
            r"\b" + abbreviation + r"\b",
            original_upper
        ):

            detected.append(abbreviation)

            if not any(
                phrase in generated_lower
                for phrase in equivalents
            ):

                missing.append(abbreviation)

    if re.search(r"\bOD\b", original_upper):
        ambiguous.append("OD")

    passed = (
        not missing
        and not ambiguous
    )

    return {
        "passed": passed,
        "detected_abbreviations": detected,
        "missing_frequencies": missing,
        "ambiguous_abbreviations": ambiguous
    }