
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
investigating RGB and hyperspectral datasets and developing
suitable machine learning approaches.
""")

st.info(
    "The methodology is documented as a proposed workflow. "
    "Model training and performance evaluation are pending."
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
    4. Image preprocessing
    5. Classification or segmentation
    """)

with vnir_col:
    st.subheader("🔬 VNIR Pipeline")
    st.markdown("""
    1. Metadata inspection
    2. Raw measurement verification
    3. Spectral feature preparation
    4. Feature validation
    5. Classification investigation
    """)

with swir_col:
    st.subheader("🌈 SWIR Pipeline")
    st.markdown("""
    1. Metadata inspection
    2. Raw measurement verification
    3. Spectral data preparation
    4. Feature validation
    5. Classification investigation
    """)

st.warning(
    "RGB, VNIR and SWIR must retain separate processing "
    "pipelines. Multimodal fusion is not assumed."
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
    "These models are candidates listed in the proposed evaluation plan. "
    "They are not approved for implementation yet. No model training or "
    "performance results are currently claimed."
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
    "The documented evaluation plan proposes the following split. "
    "These proportions are illustrative and have not yet been applied "
    "to the investigated datasets."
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
- Use verified plant, leaf or specimen identifiers to define groups wherever
  these identifiers are available.
- RGB duplicate and near-duplicate images must be investigated and considered
  before splitting.
- Related or duplicate observations should remain within the same data partition.
- Independent test data is necessary for meaningful generalisation evaluation.
""")

st.warning(
    "The 70/15/15 proportions are a proposed strategy, not completed dataset "
    "splits or an approved split for every dataset. A valid group-aware split "
    "depends on verified sample relationships, label quality, biological "
    "independence and dataset suitability."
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
    "Use temporal validation before making forecasting claims."
]

for item in considerations:
    st.markdown(f"- {item}")


# 7. Current Methodology Status
st.divider()
st.header("7. Current Methodology Status")

status = {
    "Dataset investigation": "Initial investigation documented",
    "Metadata analysis": "Initial findings documented; verification ongoing",
    "Data validation": "Partial dataset-specific checks completed",
    "Preprocessing": "Not started",
    "Model development": "Not started",
    "Model evaluation": "Not started"
}

for task, state in status.items():
    col1, col2 = st.columns([3, 2])
    col1.write(task)
    col2.write(state)

st.warning(
    "Dataset investigations and selected validation checks have been "
    "documented. However, dataset readiness and biological sample "
    "independence have not been fully established. Preprocessing, model "
    "training and model evaluation have not been completed."
)

st.error(
    "No validated model accuracy, prediction results or disease "
    "forecasting performance are currently available."
)

st.caption("TerraSpectra | Research Methodology | 2026")
