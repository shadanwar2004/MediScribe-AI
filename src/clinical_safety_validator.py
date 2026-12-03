FREQUENCY_EQUIVALENTS = {
    "once daily": ["once daily", "every day", "दिन में एक बार"],
    "twice daily": ["twice daily", "two times daily", "दिन में दो बार"],
    "three times daily": ["three times daily", "दिन में तीन बार"],
    "four times daily": ["four times daily", "दिन में चार बार"],
}

TIMING_EQUIVALENTS = {
    "after meals": ["after meals", "after food", "भोजन के बाद"],
    "before meals": ["before meals", "before food", "भोजन से पहले"],
    "with meals": ["with meals", "with food", "भोजन के साथ"],
}


def contains_equivalent(text, equivalents):
    text = text.casefold()
    return any(phrase.casefold() in text for phrase in equivalents)


def validate_hindi_instruction(
    generated_text,
    quantity,
    strength,
    frequency,
    timing,
    duration
):
    missing_details = []

    # Quantity, strength and duration checks
    exact_details = {
        "Quantity": quantity,
        "Strength": strength,
        "Duration": duration
    }

    for detail, expected in exact_details.items():
        if str(expected).casefold() not in generated_text.casefold():
            missing_details.append(detail)

    # Frequency check
    frequency_options = FREQUENCY_EQUIVALENTS.get(frequency)

    if not frequency_options or not contains_equivalent(
        generated_text, frequency_options
    ):
        missing_details.append("Frequency")

    # Timing check
    timing_options = TIMING_EQUIVALENTS.get(timing)

    if not timing_options or not contains_equivalent(
        generated_text, timing_options
    ):
        missing_details.append("Timing")

    if missing_details:
        return {
            "status": "HUMAN REVIEW REQUIRED",
            "safe_to_display_as_approved": False,
            "missing_details": missing_details
        }

    return {
        "status": "ALL CHECKS PASSED - CLINICIAN REVIEW STILL REQUIRED",
        "safe_to_display_as_approved": False,
        "missing_details": []
    }


if __name__ == "__main__":
    hindi_instruction = (
        "5 दिनों तक भोजन के बाद दिन में दो बार "
        "1 टैबलेट (500 mg) लें।"
    )

    result = validate_hindi_instruction(
        generated_text=hindi_instruction,
        quantity="1 टैबलेट",
        strength="500 mg",
        frequency="twice daily",
        timing="after meals",
        duration="5 दिनों तक"
    )

    print("SAFETY VALIDATION RESULT:")
    print(result)