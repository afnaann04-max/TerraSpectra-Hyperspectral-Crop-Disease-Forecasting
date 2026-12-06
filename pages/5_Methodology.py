
import streamlit as st

st.set_page_config(
    page_title="Methodology | TerraSpectra",
    page_icon="🌿",
    layout="wide"
)

from components.sidebar import render_sidebar

render_sidebar()

st.title("Research Methodology")

st.write("""
This page describes the proposed research workflow for
investigating RGB and hyperspectral datasets. Any future
machine learning activity is conditional on scientific readiness
and explicit approval; no training, forecasting or fusion is
approved by this methodology page.
""")

st.info(
    "The methodology is a proposed workflow only. Current approved work is "
    "dataset suitability, metadata/annotation reconciliation, read-only quality "
    "checks and modality-specific descriptive EDA. Classification is conditional; "
    "forecasting, early-detection claims and multimodal fusion are not approved."
)

# 1. Research workflow
st.header("1. Overall Research Workflow")

steps = [
    ("01", "Dataset Investigation",
     "Identify dataset sources, availability, formats and licences."),
    ("02", "Metadata Analysis",
     "Understand sample IDs, genotypes, treatments and acquisition dates."),
    ("03", "Data Validation",
     "Check missing values, duplicates, dimensions and data consistency."),
    ("04", "Data Preprocessing",
     "Prepare verified data for suitable analysis."),
    ("05", "Model Development",
     "Explore appropriate machine learning approaches."),
    ("06", "Model Evaluation",
     "Evaluate models using appropriate metrics and independent test data.")
]

for number, title, description in steps:
    with st.container(border=True):
        col1, col2 = st.columns([1, 8])
        with col1:
            st.markdown(f"### {number}")
        with col2:
            st.subheader(title)
            st.write(description)


# 2. Separate data pipelines
st.divider()
st.header("2. Separate Data Processing Pipelines")

rgb_col, vnir_col, swir_col = st.columns(3)

with rgb_col:
    st.subheader("📷 RGB Pipeline")
    st.markdown("""
    1. Image inventory
    2. Label verification
    3. Duplicate investigation
    4. Image/label quality review
    5. Task-specific modelling only after readiness approval
    """)

with vnir_col:
    st.subheader("🔬 VNIR Pipeline")
    st.markdown("""
    1. Metadata inspection
    2. Raw measurement verification
    3. Read-only spectral/intensity inspection
    4. Missing-value and provenance review
    5. Descriptive analysis; classification only after readiness approval
    """)

with swir_col:
    st.subheader("🌈 SWIR Pipeline")
    st.markdown("""
    1. Metadata inspection
    2. Raw measurement verification
    3. Read-only dark-current-corrected intensity inspection
    4. Reflectance-reference and annotation provenance review
    5. Descriptive intensity analysis; classification only after readiness approval
    """)

st.warning(
    "RGB, VNIR and SWIR must retain separate evidence and analysis pipelines. "
    "The VNIR four-scan treatment/scan confounding, SWIR scan-to-pot-side "
    "correspondence, and modality-specific calibration/annotation limitations "
    "must be resolved before any proposed model work. Multimodal fusion is not approved."
)



# 3. Proposed models
st.divider()
st.header("3. Proposed Machine Learning Models")

st.subheader("RGB models")

st.markdown("""
- Convolutional Neural Network (CNN)
- MobileNetV2
- ResNet50
""")

st.subheader("Hyperspectral models")

st.markdown("""
- Random Forest
- Support Vector Machine (SVM)
- 3D-CNN, subject to data availability and feasibility
""")

st.info(
    "These models are candidates listed in the proposed evaluation plan only. "
    "They are not approved implementations. Preprocessing, model development "
    "and evaluation are conditional future stages, subject to readiness gates "
    "and explicit scientific approval. No training or performance results are claimed."
)

st.warning(
    "Final model selection depends on verified labels, independent biological "
    "sample counts, data quality, dataset-specific suitability and research approval."
)


# 4. Evaluation metrics
st.divider()
st.header("4. Model Evaluation Metrics")

metrics = [
    ("Accuracy", "Proportion of correctly classified samples."),
    ("Balanced Accuracy", "Average recall across all classes. Useful when class distribution is imbalanced."),
    ("Precision", "Proportion of predicted positives that are correct."),
    ("Recall", "Proportion of actual positives correctly identified."),
    ("F1-score", "Harmonic mean of precision and recall."),
    ("Macro F1-score", "Average F1-score across all classes, giving equal weight to each class."),
    ("Confusion Matrix", "Summary of actual and predicted class counts."),
    ("IoU (Intersection over Union)", "Measures overlap between predicted and actual segmentation masks."),
    ("Dice Score", "Measures similarity between predicted and actual segmentation masks.")
]

for metric, description in metrics:
    with st.expander(metric):
        st.write(description)

st.caption(
    "IoU and Dice Score are relevant to segmentation tasks such as NWRD. "
    "Classification metrics and segmentation metrics should be selected "
    "according to the task and verified labels."
)


# 5. Data splitting
st.divider()
st.header("5. Data Splitting Strategy")

st.write(
    "A 70/15/15 train/validation/test allocation is a proposed starting point "
    "only. It has not been applied or approved for any investigated dataset. "
    "It may be considered only after the independent biological grouping unit "
    "is justified and group-level class distribution and sample counts are checked."
)

col1, col2, col3 = st.columns(3)

col1.metric("Proposed Training", "70%")
col2.metric("Proposed Validation", "15%")
col3.metric("Proposed Testing", "15%")

st.subheader("Group-aware data splitting")

st.markdown("""
Data splitting must consider the biological relationship between samples.

**Data leakage prevention:**

- Hyperspectral samples from the same plant or leaf should not be distributed
  across training, validation and testing where this could cause leakage.
- Establish and justify the independent biological experimental unit before
  defining groups; scan, pixel, leaf, pot-side or image counts must not be
  substituted for independent biological sample counts.
- Use verified plant, leaf or specimen identifiers to define groups only where
  those identifiers and relationships are supported by evidence.
- RGB duplicate and near-duplicate images must be investigated and considered
  before any split is proposed.
- Related or duplicate observations must remain within the same partition.
- Check class distribution and the number of independent groups before deciding
  whether 70/15/15 is feasible; do not force this ratio if it is not.
- If the research question is temporal, use an appropriate time-aware holdout
  while preserving biological grouping.
""")

st.warning(
    "70/15/15 is only a proposed starting allocation. It is not an approved "
    "split and must not be applied until the biological grouping unit is justified "
    "and group-level class distribution and counts are evaluated. If the data "
    "cannot support this ratio, use a defensible alternative rather than forcing it."
)


# 6. Research considerations
st.divider()
st.header("6. Important Research Considerations")

considerations = [
    "Keep RGB and hyperspectral processing separate.",
    "Preserve crop-specific disease labels.",
    "Investigate class imbalance.",
    "Prevent data leakage.",
    "Compare models using multiple evaluation metrics.",
    "Document actual results only after model training.",
    "Treat forecasting, early-detection claims and multimodal fusion as unapproved "
    "until separate scientific readiness criteria and explicit team approval are met.",
    "Do not interpret VNIR or SWIR intensity measurements as calibrated reflectance "
    "without verified calibration provenance."
]

for item in considerations:
    st.markdown(f"- {item}")


# 7. Current Methodology Status
st.divider()
st.header("7. Current Methodology Status")

status = {
    "Dataset investigation": "Initial investigation documented",
    "Metadata analysis": "Initial findings documented; verification ongoing",
    "Data validation": "Selected archive, metadata and annotation checks completed; complete dataset validation not achieved",
    "Preprocessing": "Conditional future stage; not started or approved",
    "Model development": "Conditional future stage; not started or approved",
    "Model evaluation": "Conditional future stage; not started or approved"
}

for task, state in status.items():
    col1, col2 = st.columns([3, 2])
    col1.write(task)
    col2.write(state)

st.warning(
    "Dataset investigations and selected archive, metadata and annotation "
    "checks have been documented. These checks do not constitute complete "
    "dataset validation. Dataset readiness, labels and biological sample "
    "independence have not been fully established. Preprocessing, model "
    "development and evaluation remain conditional future stages; they "
    "have not been completed or approved."
)

st.error(
    "No validated model accuracy, prediction results or disease "
    "forecasting performance are currently available."
)

st.caption("TerraSpectra | Research Methodology | Research status: 6 December 2026")
