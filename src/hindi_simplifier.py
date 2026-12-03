def generate_hindi_instruction(
    quantity,
    strength,
    frequency,
    timing,
    duration
):
    """
    Build a Hindi instruction from verified structured clinical details.
    This does not independently interpret or prescribe medication.
    """

    frequency_map = {
        "once daily": "दिन में एक बार",
        "twice daily": "दिन में दो बार",
        "three times daily": "दिन में तीन बार",
        "four times daily": "दिन में चार बार",
        "at bedtime": "सोने से पहले",
        "as needed": "जरूरत पड़ने पर"
    }

    timing_map = {
        "after meals": "भोजन के बाद",
        "before meals": "भोजन से पहले",
        "with meals": "भोजन के साथ"
    }

    if frequency not in frequency_map:
        raise ValueError("Frequency requires human verification.")

    if timing not in timing_map:
        raise ValueError("Timing requires human verification.")

    parts = [
        str(duration),
        timing_map[timing],
        frequency_map[frequency],
        str(quantity),
        f"({strength})"
    ]

    return " ".join(parts) + " लें।"


if __name__ == "__main__":
    result = generate_hindi_instruction(
        quantity="1 टैबलेट",
        strength="500 mg",
        frequency="twice daily",
        timing="after meals",
        duration="5 दिनों तक"
    )

    print("Hindi instruction:")
    print(result)