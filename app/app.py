
from src.qwen_simplifier import (
    simplify_english_with_qwen,
    check_qwen_frequency_preservation
)

import streamlit as st

from src.abbreviation_resolver import resolve_abbreviations
import pandas as pd

from src.knn_resolver import (
    resolve_with_knn,
    classify_knn_confidence
)

from src.instruction_simplifier import (
    extract_safety_markers,
    validate_instruction_preservation
)

from src.hindi_simplifier import generate_hindi_instruction

from src.clinical_safety_validator import (
    validate_hindi_instruction
)

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    AutoModelForSeq2SeqLM
)

# -----------------------------------------
# LOAD AI MODELS
# -----------------------------------------

@st.cache_resource
def load_qwen_model():

    model_name = "Qwen/Qwen2.5-0.5B-Instruct"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        dtype=torch.float32,
        low_cpu_mem_usage=True
    )

    model.eval()

    return tokenizer, model


@st.cache_resource
def load_hindi_translation_model():

    model_name = "Helsinki-NLP/opus-mt-en-hi"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForSeq2SeqLM.from_pretrained(
        model_name
    )

    model.eval()

    return tokenizer, model

# -----------------------------------------
# ENGLISH INSTRUCTION SIMPLIFICATION
# -----------------------------------------

def generate_english_simplification(original_text):

    tokenizer, model = load_qwen_model()

    messages = [
        {
            "role": "system",
            "content": (
                "You simplify healthcare instructions into clear, "
                "simple English. Preserve every medication name, "
                "strength, quantity, frequency, timing and duration "
                "exactly. Never guess ambiguous abbreviations. "
                "If information is unclear, state that human review "
                "is required. Do not add medical advice or facts."
            )
        },
        {
            "role": "user",
            "content": (
                "Simplify this instruction without changing its "
                "clinical meaning:\n" + original_text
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
        return_tensors="pt",
        truncation=True,
        max_length=1024
    )

    with torch.inference_mode():

        output = model.generate(
            **inputs,
            max_new_tokens=150,
            do_sample=False
        )

    generated_text = tokenizer.decode(
        output[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    return generated_text.strip()

# -----------------------------------------
# VALIDATE ENGLISH SIMPLIFICATION
# -----------------------------------------

def validate_english_output(original_text, simplified_text):

    result = validate_instruction_preservation(
        original_text,
        simplified_text
    )

    if result["valid"]:
        return {
            "status": "HUMAN REVIEW REQUIRED",
            "valid": True,
            "missing_markers": [],
            "message": (
                "Detected safety markers are preserved. "
                "Clinical review is still mandatory."
            )
        }

    return {
        "status": "HUMAN REVIEW REQUIRED",
        "valid": False,
        "missing_markers": result["missing_markers"],
        "message": (
            "Potentially missing clinical information detected. "
            "Do not use this output without human review."
        )
    }


# -----------------------------------------
# GENERATE HINDI INSTRUCTION
# -----------------------------------------

def generate_verified_hindi_output(
    quantity,
    strength,
    frequency,
    timing,
    duration
):
    hindi_text = generate_hindi_instruction(
        quantity=quantity,
        strength=strength,
        frequency=frequency,
        timing=timing,
        duration=duration
    )

    validation = validate_hindi_instruction(
        generated_text=hindi_text,
        quantity=quantity,
        strength=strength,
        frequency=frequency,
        timing=timing,
        duration=duration
    )

    return {
        "hindi_text": hindi_text,
        "validation": validation,
        "status": "HUMAN REVIEW REQUIRED"
    }

# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="MediScribe AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)
# -----------------------------------------
# CUSTOM CSS
# -----------------------------------------

st.markdown("""
<style>


/* Streamlit Top Header */

header[data-testid="stHeader"] {
    background-color: #f5f8fc !important;
}

/* Streamlit Toolbar */

[data-testid="stToolbar"] {
    background-color: #f5f8fc !important;
}

/* Main Application Background */

.stApp {
    background-color: #f5f8fc !important;
}

/* Main Content */

section[data-testid="stMain"] {
    background-color: #f5f8fc !important;
}




/* Dashboard Buttons */

.stButton > button {
    background-color: #1565c0 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    background-color: #0d47a1 !important;
    color: white !important;
}

.stApp {
    background-color: #f5f8fc;
    color: #1e293b;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #10243a;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #123456 !important;
}

.subtitle {
    font-size: 16px;
    color: #64748b !important;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #123456 !important;
}

.info-card {
    background-color: white;
    color: #1e293b !important;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    margin-bottom: 15px;
}

/* Keep the two Dashboard feature cards equal in height */
.feature-card {
    height: 218px;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
}

.info-card h3,
.info-card h4,
.info-card p,
.info-card li {
    color: #1e293b !important;
}

.metric-card {
    background-color: white;
    color: #1e293b !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    text-align: center;
}

.metric-title {
    color: #64748b !important;
    font-size: 14px;
}

.metric-value {
    color: #123456 !important;
    font-size: 25px;
    font-weight: bold;
}

.metric-card p {
    color: #64748b !important;
}

</style>
""", unsafe_allow_html=True)
# -----------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------

with st.sidebar:

    st.markdown("# 🏥 MediScribe AI")

    st.caption("Healthcare Documentation Assistant")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Abbreviation Resolver",
            "Instruction Simplifier",
            "Model Evaluation",
            "About Model"
        ],
    key="page"
    )

    st.divider()

    st.markdown("### PROJECT STATUS")

    st.markdown("""
<div style="
    background-color: #14532d;
    color: white;
    padding: 15px;
    border-radius: 9px;
    margin-bottom: 12px;
    font-weight: 600;">
    ✓ Application Interface Ready
</div>

""", unsafe_allow_html=True)
    

    st.caption("Version 1.0 | Development Prototype")


# -----------------------------------------
# DASHBOARD
# -----------------------------------------


# -----------------------------------------
# DASHBOARD
# -----------------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">MediScribe AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'AI-powered Healthcare Documentation Assistant'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.info(
        "MediScribe AI is designed to resolve clinical "
        "abbreviations and simplify patient discharge "
        "instructions using Small Language Models."
    )

    st.markdown("### Application Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Core Features</div>
            <div class="metric-value">02</div>
            <p>Clinical AI Tasks</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Languages</div>
            <div class="metric-value">02</div>
            <p>English + Hindi</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Deployment</div>
            <div class="metric-value">Local</div>
            <p>On-premise Design</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("### Available Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card feature-card">
            <h3>🔍 Abbreviation Resolver</h3>
            <p>
            Resolve clinical abbreviations using
            sentence context and identify uncertain
            abbreviations for clinician review.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Abbreviation Resolver"):
            st.session_state["page"] = "Abbreviation Resolver"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="info-card feature-card">
            <h3>🌐 Instruction Simplifier</h3>
            <p>
            Simplify complicated discharge instructions
            into easy English and Hindi.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Instruction Simplifier"):
            st.session_state["page"] = "Instruction Simplifier"
            st.rerun()

    st.warning(
        "Development prototype: AI model integration and "
        "clinical validation are not yet complete."
    )

# -----------------------------------------
# ABBREVIATION RESOLVER
# -----------------------------------------

elif page == "Abbreviation Resolver":

    st.markdown(
        '<div class="main-title">'
        'Clinical Abbreviation Resolver'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Identify clinical abbreviations using "
        "rule-based detection and Kaggle-trained "
        "TF-IDF KNN retrieval."
    )

    st.warning(
        "Experimental retrieval system. Similarity "
        "does not guarantee clinical correctness. "
        "All results require clinician verification."
    )

    clinical_text = st.text_area(
        "Enter Clinical Notes",
        placeholder=(
            "Example: Patient c/o SOB for 3 days, "
            "with h/o DM2."
        ),
        height=160
    )

    if st.button(
        "Resolve Abbreviations",
        type="primary"
    ):

        if clinical_text.strip():

            # RULE-BASED RESOLUTION
            st.markdown("### 1. Rule-Based Results")

            rule_results = resolve_abbreviations(
                clinical_text
            )

            if rule_results:

                rule_df = pd.DataFrame(rule_results)

                st.dataframe(
                    rule_df,
                    use_container_width=True,
                    hide_index=True
                )

                review_count = sum(
                    item["Review Required"]
                    for item in rule_results
                )

                st.metric(
                    "Items requiring human review",
                    review_count
                )

            else:

                st.info(
                    "No supported abbreviations detected "
                    "by the rule-based resolver."
                )

            # KAGGLE-TRAINED KNN RETRIEVAL
            st.divider()

            st.markdown(
                "### 2. Kaggle-Trained KNN Retrieval"
            )

            try:

                with st.spinner(
                    "Searching MeDAL training examples..."
                ):

                    knn_results = resolve_with_knn(
                        clinical_text
                    )

                    confidence_result = (
                        classify_knn_confidence(
                            knn_results,
                            threshold=0.30
                        )
                    )

                if knn_results:

                    st.write(
                        "Closest matching examples "
                        "from the MeDAL training dataset:"
                    )

                    knn_df = pd.DataFrame(knn_results)

                    knn_df["similarity"] = (
                        knn_df["similarity"] * 100
                    ).round(2).astype(str) + "%"

                    st.dataframe(
                        knn_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.markdown("### Retrieval Assessment")

                    st.metric(
                        "Best Similarity",
                        f"{confidence_result['confidence'] * 100:.2f}%"
                    )

                    st.info(
                        confidence_result["message"]
                    )

                    st.warning(
                        "KNN results are similar training examples, "
                        "not confirmed clinical interpretations. "
                        "A healthcare professional must verify "
                        "the abbreviation and its meaning."
                    )

                else:

                    st.warning(
                        "No matching training examples found. "
                        "Human review is required."
                    )

            except Exception as e:

                st.error(
                    f"KNN retrieval error: {str(e)}"
                )

        else:

            st.error(
                "Please enter clinical notes first."
            )
# -----------------------------------------
# INSTRUCTION SIMPLIFIER
# -----------------------------------------

elif page == "Instruction Simplifier":

    st.markdown(
        '<div class="main-title">'
        'Patient Instruction Simplifier'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Prepare and check simplified discharge instructions "
        "in English and Hindi."
    )

    st.warning(
        "Qwen2.5-0.5B-Instruct is an experimental model. "
        "All generated instructions require clinical review."
    )

    st.markdown("### Step 1: Original Instructions")

    original_text = st.text_area(
        "Enter Original Clinical Instructions",
        placeholder=(
            "Example: Take 1 tablet (500 mg) BD "
            "after meals for 5 days."
        ),
        height=150,
        key="original_instructions"
    )

    st.markdown("### Step 2: Generate Simplified Instructions")

    language = st.selectbox(
        "Select Language",
        ["English", "Hindi"],
        key="simplifier_language"
    )

    if language == "English":

        if st.button(
            "Generate with Qwen SLM",
            type="primary"
        ):

            if not original_text.strip():

                st.error("Please enter the original instructions.")

            else:

                try:

                    with st.spinner(
                        "Generating simplified instructions with Qwen..."
                    ):

                        qwen_output = simplify_english_with_qwen(
                            original_text
                        )

                    st.session_state["qwen_output"] = qwen_output

                    st.markdown("### Qwen Generated Instructions")

                    st.write(qwen_output)

                    st.markdown("### Clinical Frequency Safety Check")

                    frequency_result = check_qwen_frequency_preservation(
                        original_text,
                        qwen_output
                    )

                    if frequency_result["passed"]:

                        st.success(
                            "Frequency abbreviations passed the automated check. "
                            "Clinician verification is still required."
                        )

                    else:

                        st.error(
                            "SAFETY CHECK FAILED — Do not use this generated instruction."
                        )

                        if frequency_result["missing_frequencies"]:

                            st.write(
                                "Frequency information not preserved:",
                                frequency_result["missing_frequencies"]
                            )

                        if frequency_result["ambiguous_abbreviations"]:

                            st.write(
                                "Ambiguous abbreviations requiring review:",
                                frequency_result["ambiguous_abbreviations"]
                            )

                    st.warning(
                        "This automated check is limited to selected frequency "
                        "abbreviations. It does not establish clinical safety."
                    )

                except Exception as e:

                    st.error(
                        f"Qwen generation failed: {str(e)}"
                    )

        simplified_text = st.text_area(
            "Review or Edit Generated Instructions",
            value=st.session_state.get("qwen_output", ""),
            height=150,
            key="english_review_output"
        )

    else:

        st.markdown("### Structured Hindi Instruction Generator")

        col1, col2 = st.columns(2)

        with col1:

            quantity = st.text_input(
                "Quantity",
                placeholder="1 tablet"
            )

            strength = st.text_input(
                "Medication Strength",
                placeholder="500 mg"
            )

            frequency = st.selectbox(
                "Frequency",
                [
                    "once daily",
                    "twice daily",
                    "three times daily",
                    "four times daily",
                    "at bedtime",
                    "as needed"
                ]
            )

        with col2:

            timing = st.selectbox(
    "Meal Timing",
    ["after meals", "before meals", "with meals"],
    key="hindi_meal_timing_generator"
            )

            duration = st.text_input(
                "Duration",
                placeholder="5 days"
            )

        if st.button(
            "Generate Hindi Instruction",
            type="primary"
        ):

            try:

                hindi_output = generate_hindi_instruction(
                    quantity,
                    strength,
                    frequency,
                    timing,
                    duration
                )

                st.session_state["hindi_output"] = hindi_output

            except ValueError as e:

                st.error(str(e))

        simplified_text = st.text_area(
            "Generated Hindi Instruction",
            value=st.session_state.get("hindi_output", ""),
            height=120,
            key="hindi_review_output"
        )

        if simplified_text and original_text.strip():

            hindi_result = validate_hindi_instruction(
                simplified_text,
                quantity,
                strength,
                frequency,
                timing,
                duration
            )

            st.markdown("### Hindi Safety Verification")

            st.write("Validation status:", hindi_result["status"])

            if hindi_result["safe_to_display_as_approved"]:

                st.success(hindi_result["message"])

            else:

                st.warning(hindi_result["message"])

    st.divider()

    st.markdown("### Step 3: Instruction Preservation Check")

    if st.button("Check Instruction Preservation"):

        if not original_text.strip():

            st.error("Please enter the original instructions.")

        elif not simplified_text.strip():

            st.error("Please generate or enter simplified instructions.")

        elif language == "English":

            result = validate_instruction_preservation(
                original_text,
                simplified_text
            )

            st.markdown("### Safety Verification Results")

            if result["original_markers"]:

                st.dataframe(
                    pd.DataFrame(result["original_markers"]),
                    use_container_width=True,
                    hide_index=True
                )

            if result["valid"]:

                st.success(
                    "All detected safety markers were preserved."
                )

            else:

                st.error(
                    "Important clinical markers are missing."
                )

                st.write(
                    "Missing markers:",
                    result["missing_markers"]
                )

        else:

            st.info(
                "Hindi output is checked against the structured "
                "dosage, frequency, timing and duration fields."
            )

    st.warning(
        "Automated checks cannot establish clinical equivalence "
        "or guarantee that all medical information is preserved. "
        "Every output requires qualified clinician review."
    )
            
            # -----------------------------------------
# HINDI INSTRUCTION GENERATOR
# -----------------------------------------

st.markdown("---")
st.markdown("### Step 3: Generate Hindi Instructions")

st.caption(
    "Enter clinically verified details. "
    "This feature uses a controlled Hindi template, "
    "not automatic prescription interpretation."
)

quantity = st.text_input(
    "Quantity",
    value="1 tablet"
)

strength = st.text_input(
    "Medication Strength",
    value="500 mg"
)

frequency = st.selectbox(
    "Frequency",
    [
        "once daily",
        "twice daily",
        "three times daily",
        "four times daily",
        "at bedtime",
        "as needed"
    ],
    key="hindi_frequency_generator"
)

timing = st.selectbox(
    "Meal Timing",
    [
        "after meals",
        "before meals",
        "with meals"
    ]
)

duration = st.text_input(
    "Duration",
    value="5 दिनों तक"
)

if st.button("Generate Hindi Instruction"):

    try:
        result = generate_verified_hindi_output(
            quantity,
            strength,
            frequency,
            timing,
            duration
        )

        st.markdown("#### Hindi Output")

        st.success(result["hindi_text"])

        st.markdown("#### Safety Validation")

        st.write(result["validation"])

        st.warning(
            "Human clinical review is mandatory. "
            "This output is not an approved prescription."
        )

    except ValueError as error:
        st.error(str(error))

# -----------------------------------------
# MODEL EVALUATION
# -----------------------------------------

elif page == "Model Evaluation":

    st.markdown(
        '<div class="main-title">Model Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "Evaluation of the TF-IDF based abbreviation retrieval baseline."
    )

    st.info(
        "The following results are from the MeDAL validation dataset. "
        "They represent a retrieval baseline, not a fine-tuned SLM."
    )

    # -----------------------------------------
    # DATASET INFORMATION
    # -----------------------------------------

    st.markdown("### Evaluation Dataset")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Training Samples", "30,000")

    with col2:
        st.metric("Validation Samples", "4,985")

    with col3:
        st.metric("Test Samples", "4,972")

    st.markdown("---")

    # -----------------------------------------
    # MODEL PERFORMANCE
    # -----------------------------------------

    st.markdown("### Abbreviation Resolution Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Validation Accuracy",
            "31.76%"
        )

    with col2:
        st.metric(
            "Average Similarity",
            "0.3191"
        )

    st.caption(
        "Model: TF-IDF vectorizer with K-Nearest Neighbors retrieval."
    )

    st.markdown("---")

    # -----------------------------------------
    # CONFIDENCE AND HUMAN REVIEW
    # -----------------------------------------

    st.markdown("### Confidence-Based Review Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Suggested Results",
            "2,783"
        )

    with col2:
        st.metric(
            "Accuracy Among Suggestions",
            "40.86%"
        )

    with col3:
        st.metric(
            "Human Review Required",
            "2,202"
        )

    st.progress(0.558)

    st.caption(
        "55.82% of validation samples received suggestions at "
        "the similarity threshold of 0.30."
    )

    st.warning(
        "44.17% of validation samples were routed for human review. "
        "Low-confidence predictions should not be used without "
        "clinical verification."
    )

    st.markdown("---")

    # -----------------------------------------
    # TASK-WISE EVALUATION
    # -----------------------------------------

    st.markdown("### Task-wise Evaluation")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h4>Task 1: Abbreviation Resolution</h4>
            <ul>
                <li>TF-IDF retrieval baseline</li>
                <li>Validation accuracy: 31.76%</li>
                <li>Average similarity: 0.3191</li>
                <li>Confidence-based human review</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h4>Task 2: Instruction Simplification</h4>
            <ul>
                <li>Safety-marker extraction</li>
                <li>Medication strength preservation checks</li>
                <li>Medication quantity preservation checks</li>
                <li>Duration and frequency checks</li>
                <li>English/Hindi SLM generation: pending</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # -----------------------------------------
    # LIMITATIONS
    # -----------------------------------------

    st.markdown("### Limitations")

    st.warning(
        """
        - The abbreviation resolver uses rule-based detection and
          TF-IDF KNN retrieval. It is not a clinically validated SLM.
        - The KNN validation accuracy is 31.76% on the evaluated
          MeDAL validation dataset.
        - Similarity scores are not calibrated confidence probabilities.
        - Qwen2.5-0.5B-Instruct was tested experimentally for
          instruction simplification. Its output may change or omit
          clinically important dosage information.
        - Hindi output uses a controlled template for supported
          structured instructions, not a validated general-purpose
          medical translation model.
        - Automated safety checks are basic checks and cannot replace
          clinical review.
        - All outputs require verification by qualified healthcare
          professionals before use.
        """
    )

    st.caption(
        "MediScribe AI | Experimental evaluation | Development prototype"
    )


# -----------------------------------------
# ABOUT MODEL
# -----------------------------------------

elif page == "About Model":

    st.markdown(
        '<div class="main-title">About MediScribe AI</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Description")

    st.write(
        """
        MediScribe AI is a healthcare documentation assistant
        designed to simplify clinical documentation.

        It focuses on two primary tasks:

        1. Clinical abbreviation resolution.
        2. Patient discharge instruction simplification.
        """
    )

    st.markdown("### Planned Model Information")

    st.write("Base Model: Qwen2.5-0.5B-Instruct")
    st.write("Framework: PyTorch")
    st.write("Fine-tuning: LoRA / PEFT")
    st.write("Languages: English and Hindi")
    st.write("Deployment: Local / On-premise")

    st.markdown("### Safety Limitations")

    st.error(
        """
        MediScribe AI is not a diagnostic or treatment recommendation
        system.

        It must not:
        - Diagnose medical conditions.
        - Recommend new medications.
        - Calculate or modify medication doses.
        - Change medication frequency or route.
        - Replace clinician review.

        All generated outputs must be reviewed by a qualified clinician.
        """
    )

    st.success(
        "The system will be developed using public, "
        "de-identified or synthetic data only."
    )

    st.caption("MediScribe AI | Healthcare SLM Project")