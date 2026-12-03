import streamlit as st

from src.abbreviation_resolver import resolve_abbreviations
import pandas as pd

from src.instruction_simplifier import (
    extract_safety_markers,
    validate_instruction_preservation
)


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

<div style="
    background-color: #1e3a5f;
    color: white;
    padding: 15px;
    border-radius: 9px;
    margin-bottom: 12px;
    font-weight: 600;">
    ⏳ SLM Integration Pending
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
        <div class="info-card">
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
        <div class="info-card">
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
        "Identify clinical abbreviations and examine "
        "their possible meanings using context."
    )

    st.warning(
        "Rule-based baseline demonstration. "
        "Clinical results require clinician verification."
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

            results = resolve_abbreviations(
                clinical_text
            )

            if results:

                st.markdown("### Resolution Results")

                df = pd.DataFrame(results)

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                review_count = sum(
                    item["Review Required"]
                    for item in results
                )

                st.metric(
                    "Items requiring human review",
                    review_count
                )

                if review_count > 0:

                    st.warning(
                        "Some abbreviations are ambiguous "
                        "or require clinical verification."
                    )

                else:

                    st.success(
                        "Recognized abbreviations found. "
                        "Clinician verification is still required."
                    )

            else:

                st.info(
                    "No supported abbreviations detected."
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
        "The trained SLM is not connected yet. "
        "This page currently provides a safety-checking baseline."
    )

    st.markdown("### Step 1: Original Instructions")

    original_text = st.text_area(
        "Enter Original Clinical Instructions",

        placeholder=(
            "Example: Take the prescribed medication "
            "for 7 days. Return for follow-up after 7 days."
        ),

        height=150,

        key="original_instructions"
    )

    st.markdown("### Step 2: Simplified Instructions")

    language = st.selectbox(
        "Select Language",

        [
            "English",
            "Hindi"
        ]
    )

    simplified_text = st.text_area(
        "Enter Simplified Instructions for Checking",

        placeholder=(
            "Enter the proposed simplified instructions here."
        ),

        height=150,

        key="simplified_instructions"
    )

    st.caption(
        "Until SLM integration, the proposed rewrite must "
        "be entered manually for safety checking."
    )

    if st.button(
        "Check Instruction Preservation",
        type="primary"
    ):

        if not original_text.strip():

            st.error(
                "Please enter the original instructions."
            )

        elif not simplified_text.strip():

            st.error(
                "Please enter the proposed simplified instructions."
            )

        else:

            result = validate_instruction_preservation(
                original_text,
                simplified_text
            )

            st.markdown("### Safety Verification Results")

            original_markers = result["original_markers"]

            if original_markers:

                st.markdown("#### Original Clinical Markers")

                st.dataframe(
                    pd.DataFrame(original_markers),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No supported dosing, quantity or duration "
                    "markers were detected."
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

            st.warning(
                "Passing this check does not establish clinical "
                "equivalence, factual consistency or completeness. "
                "A clinician must review every proposed rewrite."
            )

            st.write("Selected language:", language)

# -----------------------------------------
# MODEL EVALUATION
# -----------------------------------------

elif page == "Model Evaluation":

    st.markdown(
        '<div class="main-title">Model Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "Performance evaluation and comparison of language models."
    )

    st.info(
        "Evaluation metrics will appear here after model training "
        "and testing."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h4>Task 1: Abbreviation Resolution</h4>
            <ul>
                <li>Exact Match Accuracy</li>
                <li>Precision</li>
                <li>Recall</li>
                <li>F1 Score</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h4>Task 2: Instruction Simplification</h4>
            <ul>
                <li>Readability Score</li>
                <li>Factual Consistency</li>
                <li>Hallucination Rate</li>
                <li>Omission Rate</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Baseline Comparison")

    st.write(
        "We will compare the rule-based baseline, "
        "the untrained base model and a larger open-weight "
        "instruction model."
    )

    st.caption("No experimental results have been recorded yet.")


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