import re

# ==========================================
# CLINICAL ABBREVIATION DATABASE
# ==========================================

ABBREVIATIONS = {

    "SOB": {
        "expansion": "Shortness of Breath",
        "category": "Clinical",
        "status": "Known expansion"
    },

    "H/O": {
        "expansion": "History Of",
        "category": "Clinical",
        "status": "Known expansion"
    },

    "C/O": {
        "expansion": "Complains Of",
        "category": "Clinical",
        "status": "Known expansion"
    },

    "DM2": {
        "expansion": "Type 2 Diabetes Mellitus",
        "category": "Disease",
        "status": "Known expansion"
    },

    "HTN": {
        "expansion": "Hypertension",
        "category": "Disease",
        "status": "Known expansion"
    },

    "BP": {
        "expansion": "Blood Pressure",
        "category": "Clinical",
        "status": "Known expansion"
    },

    "OD": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "BD": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "TDS": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "QID": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "HS": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "SOS": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "PRN": {
        "expansion": "Context-dependent shorthand",
        "category": "Medication",
        "status": "Human review required"
    },

    "PT": {
        "expansion": "Multiple possible meanings",
        "category": "Clinical",
        "status": "Context resolution required"
    }
}


# ==========================================
# FIND ABBREVIATIONS
# ==========================================

def find_abbreviations(text):

    detected = []

    for abbreviation in ABBREVIATIONS:

        pattern = (
            r"(?<![A-Za-z0-9])"
            + re.escape(abbreviation)
            + r"(?![A-Za-z0-9])"
        )

        matches = re.finditer(
            pattern,
            text,
            re.IGNORECASE
        )

        for match in matches:

            detected.append({
                "abbreviation": match.group(),
                "normalized": abbreviation,
                "position": match.start()
            })

    return detected


# ==========================================
# RESOLVE ABBREVIATIONS
# ==========================================

def resolve_abbreviations(text):

    if not text or not text.strip():
        return []

    detected = find_abbreviations(text)

    results = []

    for item in detected:

        abbreviation = item["normalized"]

        details = ABBREVIATIONS[abbreviation]

        expansion = details["expansion"]

        status = details["status"]

        # Contextual handling for PT

        if abbreviation == "PT":

            lower_text = text.lower()

            if any(word in lower_text for word in [
                "rehabilitation",
                "physiotherapy",
                "exercise",
                "mobility"
            ]):

                expansion = "Physical Therapy"
                status = "Context suggests this meaning; review required"

            elif any(word in lower_text for word in [
                "coagulation",
                "prothrombin",
                "clotting",
                "inr"
            ]):

                expansion = "Prothrombin Time"
                status = "Context suggests this meaning; review required"

            else:

                expansion = "Multiple possible meanings"
                status = "Human review required"

        results.append({

            "Abbreviation": abbreviation,

            "Expansion": expansion,

            "Category": details["category"],

            "Status": status,

            "Review Required": status != "Known expansion"

        })

    return results


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    sample = "Patient c/o SOB for 3 days, with h/o DM2. Metformin 500 BD."

    results = resolve_abbreviations(sample)

    for result in results:
        print(result)