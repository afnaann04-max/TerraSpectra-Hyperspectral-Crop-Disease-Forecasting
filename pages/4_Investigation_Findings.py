
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Investigation Findings | TerraSpectra",
    page_icon="🌿",
    layout="wide"
)

from components.sidebar import render_sidebar

render_sidebar()

st.title("Investigation Findings")
st.write(
    "Evidence-based findings from RGB dataset verification "
    "and hyperspectral metadata investigation."
)

st.info(
    "Findings on this page describe dataset investigation, "
    "not trained model performance or disease predictions."
)

# --------------------------------------------------
# 1. NWRD WHEAT RUST
# --------------------------------------------------

st.header("1. NWRD – Wheat Rust")

st.write(
    "Investigation of RGB images, corresponding masks, "
    "archive structure and image-mask consistency."
)

col1, col2, col3 = st.columns(3)

col1.metric("Image-mask pairs", "100")
col2.metric("Training pairs", "90")
col3.metric("Testing pairs", "10")

st.subheader("Archive inspection")

nwrd_data = pd.DataFrame({
    "Check": [
        "Total archive files",
        "JPG images",
        "PNG masks",
        "Matching filenames",
        "Matching dimensions",
        "Dimension mismatches",
        "Corrupt files"
    ],
    "Result": [
        "200",
        "100",
        "100",
        "100",
        "99",
        "1",
        "None"
    ]
})

st.dataframe(
    nwrd_data,
    use_container_width=True,
    hide_index=True
)

st.subheader("Important findings")

st.warning(
    "One image-mask dimension mismatch was identified: "
    "train/images/101.jpg and train/masks/101.png."
)

st.markdown("""
- RGB image dimensions: 3612 × 3456.
- Corresponding mask dimensions: 3593 × 3435.
- Two identical RGB images, 15.jpg and 32.jpg,
  were found with different masks.
- No exact RGB image overlap was identified
  between the Train and Test splits.
- Mask pixel values were observed as 0 and 255,
  but their disease-class interpretation remains unresolved.
""")

st.subheader("Licence verification")

st.warning(
    "The NLM catalogue lists CC BY 4.0, while the Zenodo "
    "record displays a copyright notice. The licence "
    "discrepancy remains unresolved. The GitHub MIT licence "
    "applies to code, not automatically to the dataset."
)


# --------------------------------------------------
# 2. CCMT TOMATO
# --------------------------------------------------

st.divider()
st.header("2. CCMT – Tomato")

st.write(
    "Investigation of raw-to-augmented image lineage, "
    "duplicate content and Train-Test overlap."
)

col1, col2, col3 = st.columns(3)

col1.metric("Raw images", "5,805")
col2.metric("Train images", "21,723")
col3.metric("Test images", "5,445")

st.subheader("Dataset class inventory")

ccmt_classes = pd.DataFrame({
    "Class": [
        "Healthy",
        "Leaf blight",
        "Leaf curl",
        "Septoria leaf spot",
        "Verticillium wilt"
    ],
    "Raw images": [
        470, 1301, 518, 2743, 773
    ]
})

st.dataframe(
    ccmt_classes,
    use_container_width=True,
    hide_index=True
)

st.subheader("Duplicate and overlap findings")

col1, col2 = st.columns(2)

with col1:
    st.metric("Unique exact contents shared", "4,084")

with col2:
    st.metric("Matching Train-Test pairs", "4,085")

st.warning(
    "Approximately 75% of Test entries overlap with "
    "Train entries through exact image content."
)

st.markdown("""
**Additional findings:**

- 4,084 Test entries have an exact Train match.
- 1,361 Test entries have no exact match.
- Two cross-class exact-content label conflict groups
  were identified.
- The supplied Test set is unsuitable for independent
  evaluation without resolving the overlap.
- No biological plant IDs have been verified.
- Perceptual-hash candidates require separate visual
  verification; they are not automatically confirmed duplicates.
""")

st.warning(
    "The archive inventory differs from the publication's "
    "reported counts: 5,805 raw and 27,168 augmented images "
    "were inventoried, compared with 5,435 raw and 27,178 "
    "augmented images reported in the publication."
)


# --------------------------------------------------
# 3. RICE SHEATH BLIGHT
# --------------------------------------------------

st.divider()
st.header("3. Rice Sheath Blight")

st.write(
    "Investigation of image inventory, duplicate groups "
    "and disease severity label interpretation."
)

st.metric("Reported original images", "1,609")

st.markdown("""
**Dataset information:**

- Six reported disease severity folders.
- Source: Mendeley Data.
- Dataset: Colour-Mix Augmentation Dataset for
  Rice Sheath Blight Severity Estimation.
- DOI: 10.17632/489spnkhp5.1
- Reported licence: CC BY 4.0.
""")

st.subheader("Verification findings")

st.markdown("""
- Two exact duplicate groups were identified across
  Stage2 and Stage3 folders.
- Five same-stage duplicate groups were identified.
- The two cross-stage groups appeared visually identical,
  but their correct severity stage remains unresolved.
- The six class names, severity boundaries and scoring
  scale require further verification.
- Image-to-label mapping has not been independently verified.
- Biological sample independence remains unresolved.
""")

st.warning(
    "Do not assume that a standard 0–9 disease severity "
    "scale applies to this dataset."
)


# --------------------------------------------------
# 4. HYPERSPECTRAL METADATA
# --------------------------------------------------

st.divider()
st.header("4. Hyperspectral Metadata Investigation")

st.write(
    "Initial metadata investigation of the Wheat Septoria "
    "Hyperspectral Dataset."
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("VNIR")
    st.markdown("""
    - Metadata file: `VNIR_data.csv`
    - Visible and Near-Infrared modality.
    - Processed feature validation script available.
    - Raw measurements and spectral bands
      require verification.
    """)

with col2:
    st.subheader("SWIR")
    st.markdown("""
    - Metadata file: `SWIR_data.csv`
    - Short-Wave Infrared modality.
    - Experimental metadata documented.
    - Raw measurements and spectral bands
      require verification.
    """)

st.subheader("Shared experimental context")

st.markdown("""
- Crop: Durum wheat.
- Disease: Septoria tritici blotch.
- Genotypes: EPO_67 and EPO_68.
- Treatments: Inoculated and non-inoculated.
- Observation period: Approximately -1 to 20 days
  post-inoculation.
""")

st.warning(
    "Metadata files are not the actual hyperspectral "
    "measurements. Raw VNIR and SWIR file inspection and "
    "metadata mapping remain pending."
)


# --------------------------------------------------
# 5. OVERALL LIMITATIONS
# --------------------------------------------------

st.divider()
st.header("5. Overall Research Limitations")

limitations = [
    "RGB datasets are not hyperspectral measurements.",
    "Some RGB datasets contain duplicate or conflicting labels.",
    "Biological sample independence is not established for all datasets.",
    "Raw VNIR and SWIR measurements have not been verified.",
    "Metadata-to-image mapping remains pending.",
    "Model training and performance evaluation are pending.",
    "Disease forecasting claims require temporal validation."
]

for item in limitations:
    st.markdown(f"- {item}")

st.error(
    "No validated disease prediction or forecasting "
    "performance results are currently available."
)

st.caption(
    "TerraSpectra | Investigation Findings | 2026"
)
