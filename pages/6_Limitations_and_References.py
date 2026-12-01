
import streamlit as st

st.set_page_config(
    page_title="Limitations & References | TerraSpectra",
    page_icon="🌿",
    layout="wide"
)

from components.sidebar import render_sidebar

render_sidebar()

st.title("Limitations & References")

st.write("""
This section documents the current research limitations,
verification gaps and references used in the TerraSpectra project.
""")

st.info(
    "Transparency is essential: documented findings, unresolved "
    "questions and proposed research activities are presented separately."
)

# --------------------------------------------------
# 1. RGB LIMITATIONS
# --------------------------------------------------

st.header("1. RGB Dataset Limitations")

with st.expander("NWRD – Wheat Rust", expanded=True):
    st.markdown("""
    - One image-mask dimension mismatch remains unresolved.
    - Two identical RGB images were found with different masks.
    - The disease interpretation of mask pixel values 0 and 255
      has not been confirmed.
    - Dataset licence information has a discrepancy that
      requires clarification.
    - Biological sample independence has not been established.
    """)

with st.expander("CCMT – Tomato"):
    st.markdown("""
    - Exact image content overlaps between Train and Test.
    - Two cross-class exact-content label conflict groups were found.
    - The supplied Test set is unsuitable for independent evaluation
      without resolving the overlap.
    - Biological plant IDs have not been verified.
    - Archive counts differ from the publication's reported counts.
    - Near-duplicate candidates require separate verification.
    """)

with st.expander("Rice Sheath Blight"):
    st.markdown("""
    - Two duplicate groups were found across Stage2 and Stage3.
    - Five same-stage duplicate groups were identified.
    - The correct severity stage for cross-stage duplicates
      remains unresolved.
    - The six severity class names and boundaries need verification.
    - Image-to-label mapping has not been independently verified.
    - Biological sample independence remains unresolved.
    """)


# --------------------------------------------------
# 2. HYPERSPECTRAL LIMITATIONS
# --------------------------------------------------

st.divider()
st.header("2. Hyperspectral Dataset Limitations")

st.subheader("VNIR")

st.markdown("""
- The VNIR metadata file has been identified.
- Exact metadata columns and missing-value counts require verification.
- Raw hyperspectral measurements have not been verified in the
  inspected repository.
- Spectral bands and image dimensions require inspection.
- Metadata-to-file mapping remains pending.
""")

st.subheader("SWIR")

st.markdown("""
- The SWIR metadata file has been identified.
- Exact metadata columns and missing-value counts require verification.
- Raw hyperspectral measurements have not been verified in the
  inspected repository.
- Spectral bands and image dimensions require inspection.
- Metadata-to-file mapping remains pending.
""")

st.warning(
    "Metadata CSV files describe experimental information; "
    "they are not the actual hyperspectral measurements."
)


# --------------------------------------------------
# 3. MODEL DEVELOPMENT LIMITATIONS
# --------------------------------------------------

st.divider()
st.header("3. Model Development & Evaluation Limitations")

st.markdown("""
- Model training has not yet been completed.
- No validated accuracy, precision, recall or F1-score results
  are currently available.
- Data splitting must account for duplicate images and
  biological sample relationships.
- The proposed 70/15/15 split is a plan, not a completed split.
- RGB and hyperspectral data require separate processing pipelines.
- Model selection depends on verified data availability and feasibility.
""")

st.subheader("Forecasting limitations")

st.markdown("""
Disease forecasting requires evidence from observations across time.
Classification results alone do not establish forecasting capability.

Temporal validation and sufficient experimental evidence are necessary
before making disease forecasting claims.
""")


# --------------------------------------------------
# 4. SCIENTIFIC CONSIDERATIONS
# --------------------------------------------------

st.divider()
st.header("4. Scientific Considerations")

considerations = [
    "Do not treat RGB images as hyperspectral measurements.",
    "Do not assume VNIR and SWIR measurements are interchangeable.",
    "Do not claim reflectance values without calibration evidence.",
    "Do not assume disease labels where their interpretation is unresolved.",
    "Do not claim prediction performance without actual evaluation.",
    "Do not assume biological independence without verified sample IDs.",
    "Do not combine modalities without evidence of sample correspondence."
]

for item in considerations:
    st.markdown(f"- {item}")


# --------------------------------------------------
# 5. PROJECT DOCUMENTATION
# --------------------------------------------------

st.divider()
st.header("5. Internal Project References")

st.write(
    "The following documents are maintained in the TerraSpectra "
    "GitHub repository."
)

internal_references = [
    "RGB_DATASET_SUITABILITY_ASSESSMENT.md",
    "NWRD_WHEAT_RUST_SOURCE_VERIFICATION.md",
    "NWRD_FOLLOW_UP_VERIFICATION.md",
    "TOMATO_DATASET_ASSESSMENT.md",
    "TOMATO_DATASET_SOURCE_VERIFICATION.md",
    "CCMT_TRAIN_TEST_HASH_OVERLAP_VERIFICATION.md",
    "RICE_SHEATH_BLIGHT_SEVERITY_LABEL_VERIFICATION.md",
    "HYPERSPECTRAL_METADATA_ANALYSIS.md",
    "MODEL_EVALUATION_PLAN.md",
    "DATASET_INVENTORY_CHECKLIST.md"
]

for reference in internal_references:
    st.markdown(f"- `{reference}`")


# --------------------------------------------------
# 6. DATASET SOURCE
# --------------------------------------------------

st.divider()
st.header("6. Dataset Source Information")

st.subheader("Rice Sheath Blight")

st.markdown("""
**Dataset:** Colour-Mix Augmentation Dataset for Rice Sheath
Blight Severity Estimation

**Source:** Mendeley Data

**DOI:** 10.17632/489spnkhp5.1

**Reported licence:** CC BY 4.0
""")

st.link_button(
    "Open Rice Sheath Blight Dataset",
    "https://data.mendeley.com/datasets/489spnkhp5/1"
)

st.caption(
    "Other dataset source and licence details should be taken "
    "from their respective source-verification documents. "
    "They are not inferred here."
)


# --------------------------------------------------
# 7. FINAL NOTICE
# --------------------------------------------------

st.divider()

st.error("""
**Current research status**

TerraSpectra is in the dataset investigation and application
development stage.

Model training, validated disease classification performance
and disease forecasting results are not yet available.
""")

st.caption("TerraSpectra | Limitations & References | 2026")
