import re
from collections import Counter


# ==========================================
# CLINICAL SAFETY MARKERS
# ==========================================

DOSING_ABBREVIATIONS = [
    "OD", "BD", "TDS", "QID", "HS", "SOS", "PRN"
]

# Recognized wording equivalents.
# OD is intentionally excluded because it can be ambiguous.

FREQUENCY_EQUIVALENTS = {
    "BD": ["twice daily", "two times daily"],
    "TDS": ["three times daily", "three times a day"],
    "QID": ["four times daily", "four times a day"],
    "HS": ["at bedtime", "before bedtime"],
    "SOS": ["if required", "if needed"],
    "PRN": ["as needed", "when needed"]
}

NUMBER_WORDS = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5"
}


# ==========================================
# NORMALIZE CLINICAL EXPRESSIONS
# ==========================================

def normalize_text(text):
    text = text.lower()

    for word, number in NUMBER_WORDS.items():
        text = re.sub(
            rf"\b{word}\b",
            number,
            text
        )

    return text


# ==========================================
# EXTRACT IMPORTANT CLINICAL INFORMATION
# ==========================================

def extract_safety_markers(text):

    if not text:
        return []

    markers = []

    # Extract dosing abbreviations

    for abbreviation in DOSING_ABBREVIATIONS:

        pattern = (
            r"(?<![A-Za-z0-9])"
            + abbreviation
            + r"(?![A-Za-z0-9])"
        )

        for match in re.finditer(
            pattern, text, re.IGNORECASE
        ):

            markers.append({
                "type": "Dosing abbreviation",
                "value": match.group().upper()
            })

    # Extract medication strength

    strength_pattern = (
        r"\b\d+(?:\.\d+)?\s*"
        r"(?:mg|mcg|g|kg|ml|mL)\b"
    )

    for match in re.finditer(
        strength_pattern, text, re.IGNORECASE
    ):

        markers.append({
            "type": "Medication strength",
            "value": match.group().lower().replace(" ", "")
        })

    # Extract tablet/capsule count.
    # Supports: 1 tablet (500 mg)
    # Also supports: one 500 mg tablet

    count_pattern = (
        r"\b(\d+|one|two|three|four|five)\s+"
        r"(?:(?:\d+(?:\.\d+)?\s*)?"
        r"(?:mg|mcg|g)\s+)?"
        r"(tablets?|capsules?)\b"
    )

    for match in re.finditer(
        count_pattern, text, re.IGNORECASE
    ):

        number = NUMBER_WORDS.get(
            match.group(1).lower(),
            match.group(1)
        )

        unit = match.group(2).lower()

        markers.append({
            "type": "Medication quantity",
            "value": f"{number} {unit}"
        })

    # Extract duration

    duration_pattern = (
        r"\b\d+\s*"
        r"(?:days?|weeks?|months?|hours?|minutes?)\b"
    )

    for match in re.finditer(
        duration_pattern, text, re.IGNORECASE
    ):

        markers.append({
            "type": "Duration",
            "value": match.group().lower()
        })

    return markers


# ==========================================
# CHECK EQUIVALENT DOSING EXPRESSIONS
# ==========================================

def frequency_is_preserved(abbreviation, simplified_text):

    if abbreviation == "OD":
        return False

    phrases = FREQUENCY_EQUIVALENTS.get(
        abbreviation, []
    )

    return any(
        re.search(
            r"\b" + re.escape(phrase) + r"\b",
            simplified_text,
            re.IGNORECASE
        )
        for phrase in phrases
    )


# ==========================================
# VALIDATE SIMPLIFIED INSTRUCTIONS
# ==========================================

def validate_instruction_preservation(
    original_text,
    simplified_text
):

    if not original_text or not simplified_text:

        return {
            "valid": False,
            "missing_markers": [],
            "original_markers": [],
            "simplified_markers": [],
            "message": "Both texts are required."
        }

    original_markers = extract_safety_markers(
        original_text
    )

    simplified_markers = extract_safety_markers(
        simplified_text
    )

    original_values = Counter(
        (
            marker["type"],
            marker["value"]
        )
        for marker in original_markers
    )

    simplified_values = Counter(
        (
            marker["type"],
            marker["value"]
        )
        for marker in simplified_markers
    )

    missing = []

    for marker, count in original_values.items():

        if marker[0] == "Dosing abbreviation":

            abbreviation = marker[1]

            if frequency_is_preserved(
                abbreviation,
                simplified_text
            ):
                continue

        difference = count - simplified_values[marker]

        if difference > 0:

            missing.extend(
                [marker[1]] * difference
            )

    valid = len(missing) == 0

    return {

        "valid": valid,

        "original_markers": original_markers,

        "simplified_markers": simplified_markers,

        "missing_markers": missing,

        "message": (
            "All detected safety markers were preserved."
            if valid
            else "Some important clinical markers are missing."
        )
    }


# ==========================================
# BASIC MODULE TEST
# ==========================================

if __name__ == "__main__":

    original = (
        "Take 1 tablet (500 mg) BD after meals "
        "for 5 days."
    )

    simplified = (
        "Take one 500 mg tablet twice daily "
        "after meals for 5 days."
    )

    result = validate_instruction_preservation(
        original,
        simplified
    )

    print(result)