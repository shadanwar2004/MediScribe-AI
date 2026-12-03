import re


# ==========================================
# CLINICAL SAFETY MARKERS
# ==========================================

DOSING_ABBREVIATIONS = [
    "OD",
    "BD",
    "TDS",
    "QID",
    "HS",
    "SOS",
    "PRN"
]


# ==========================================
# EXTRACT IMPORTANT CLINICAL INFORMATION
# ==========================================

def extract_safety_markers(text):

    if not text:
        return []

    markers = []

    # Extract medication dosing abbreviations

    for abbreviation in DOSING_ABBREVIATIONS:

        pattern = (
            r"(?<![A-Za-z0-9])"
            + abbreviation
            + r"(?![A-Za-z0-9])"
        )

        matches = re.finditer(
            pattern,
            text,
            re.IGNORECASE
        )

        for match in matches:

            markers.append({
                "type": "Dosing abbreviation",
                "value": match.group()
            })

    # Extract quantities and units

    quantity_pattern = (
        r"\b\d+(?:\.\d+)?\s*"
        r"(?:mg|mcg|g|kg|ml|mL|"
        r"tablet|tablets|capsule|capsules|"
        r"units|drops)\b"
    )

    quantities = re.finditer(
        quantity_pattern,
        text,
        re.IGNORECASE
    )

    for match in quantities:

        markers.append({
            "type": "Medication quantity",
            "value": match.group()
        })

    # Extract durations

    duration_pattern = (
        r"\b\d+\s*"
        r"(?:days?|weeks?|months?|hours?|minutes?)\b"
    )

    durations = re.finditer(
        duration_pattern,
        text,
        re.IGNORECASE
    )

    for match in durations:

        markers.append({
            "type": "Duration",
            "value": match.group()
        })

    return markers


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
            "message": "Both texts are required."
        }

    original_markers = extract_safety_markers(
        original_text
    )

    simplified_markers = extract_safety_markers(
        simplified_text
    )

    original_values = [
        marker["value"].lower()
        for marker in original_markers
    ]

    simplified_values = [
        marker["value"].lower()
        for marker in simplified_markers
    ]

    missing = []

    remaining = simplified_values.copy()

    for marker in original_values:

        if marker in remaining:

            remaining.remove(marker)

        else:

            missing.append(marker)

    return {

        "valid": len(missing) == 0,

        "original_markers": original_markers,

        "simplified_markers": simplified_markers,

        "missing_markers": missing,

        "message": (
            "All detected safety markers were preserved."
            if not missing
            else "Some important clinical markers are missing."
        )
    }


# ==========================================
# BASIC MODULE TEST
# ==========================================

if __name__ == "__main__":

    original = (
        "Take 500 mg medication BD after meals "
        "for 7 days."
    )

    simplified = (
        "Take 500 mg medication BD after meals "
        "for 7 days."
    )

    result = validate_instruction_preservation(
        original,
        simplified
    )

    print(result)