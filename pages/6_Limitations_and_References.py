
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
    **Verified archive findings:**

    - 100 RGB images and 100 PNG masks were inspected.
    - All 100 image-mask filename-stem pairs matched.
    - Train contains 90 pairs and Test contains 10 pairs.
    - One dimension mismatch remains unresolved:
      `train/images/101.jpg` (3612 × 3456) and
      `train/masks/101.png` (3593 × 3435).
    - One exact duplicate RGB pair was found in Train:
      `15.jpg` and `32.jpg`, with different masks.

    **Unresolved limitations:**

    - The disease interpretation of mask pixel values 0 and 255
      has not been confirmed.
    - The validity of the differing masks for the duplicate images
      remains unresolved.
    - No exact RGB image duplicates were identified across Train
      and Test, but biological independence has not been established.
    - Plant or specimen identifiers have not been verified.
    - Licence evidence conflicts: the NLM catalogue lists CC BY 4.0,
      while the Zenodo record does not clearly establish the same
      licence for the archive.
    """)

with st.expander("CCMT – Tomato"):
    st.markdown("""
    **Verified archive findings:**

    - Inspected raw archive: 5,805 entries.
    - Augmented Train: 21,723 entries.
    - Augmented Test: 5,445 entries.
    - 4,084 unique exact image contents were shared across Train
      and Test.
    - 4,084 Test entries had an exact Train match; 1,361 did not.
    - There were 4,085 matching Train-Test file pairs because
      one shared hash had multiple Train files.
    - Two exact-content cross-class label-conflict groups were found.
    - 4,771 raw entries had exact augmented matches; 1,034 did not.

    **Unresolved limitations:**

    - The supplied Test partition is unsuitable for independent
      evaluation because of extensive exact Train-Test overlap.
    - Correct labels for the two cross-class conflict groups
      remain unresolved.
    - Perceptual-hash near-duplicate candidates require separate
      verification.
    - Reliable plant, leaf or specimen identifiers have not
      been established.
    - Archive counts differ from publication counts:
      5,805 versus 5,435 raw entries, and 27,168 versus
      27,178 augmented images.
    """)

with st.expander("Rice Sheath Blight"):
    st.markdown("""
    **Verified investigation findings:**

    - 1,609 JPG images and six reported severity stages.
    - Seven exact duplicate groups were identified:
      five same-stage and two cross-stage groups.
    - The two cross-stage duplicate pairs were visually confirmed
      as identical images.

    **Unresolved limitations:**

    - Correct Stage-2 versus Stage-3 labels for the two cross-stage
      duplicate pairs remain unresolved.
    - The exact numerical severity standard and reproducibility
      of stage boundaries have not been established.
    - Image-to-label mapping has not been independently verified
      for every image.
    - The README reports dimensions of 3024 × 4032, while inspected
      images include 1,528 images at 4032 × 3024 and 81 at
      3024 × 3024.
    - Filename patterns do not establish confirmed plant or
      specimen identities.
    - Biological sample independence remains unresolved.
    - Reported licence: CC BY 4.0 (Mendeley Data).
    """)

st.info(
    "All three RGB datasets remain conditional exploratory candidates. "
    "Their unresolved label, duplicate, biological-independence and "
    "licensing issues must be considered before independent evaluation."
)

# --------------------------------------------------
# 2. HYPERSPECTRAL LIMITATIONS
# --------------------------------------------------

st.divider()
st.header("2. Hyperspectral Dataset Limitations")

# VNIR
st.subheader("VNIR — Wheat Septoria")

st.markdown("""
**Verified investigation findings:**

- 216 spectral bands were identified.
- Each of the four inspected scans contains 1,370 lines, 1,024 spatial
  samples and 216 spectral bands.
- Across the four inspected scans, 272,912 annotated pixel observations
  were recorded.
- Ten leaf annotation files were examined.
- The pixel-level table contains 272,912 rows and 220 columns:
  216 spectral-band columns and four metadata columns.
- Band correlations and Savitzky–Golay smoothing were explored.
  Smoothing was evaluated but not applied to the primary dataset.

**Unresolved limitations:**

- The 1,024 figure is a spatial-sample count per scan and the 272,912 figure
  is an annotated pixel-observation count; neither represents independent
  biological samples.
- Four inspected scan-to-pot mappings are documented: `01_D` (infected,
  EPO_68, pot 1), `04_D` (non-infected, EPO_68, pot 4), `07_D` (infected,
  EPO_67, pot 7), and `10_D` (non-infected, EPO_67, pot 10).
- Treatment is confounded with scan identity in this four-scan subset; these
  observations do not independently establish a disease-related spectral effect.
- Baseline data contained 7,559 missing values. The corrected NPZ contained
  8,282 NaN values, including 723 corresponding to raw ignore value `4095`.
- Corrected-NPZ processing provenance remains incomplete.
- Complete longitudinal tracking across pots, leaves and dates is unverified.
- The biological experimental unit and grouping hierarchy remain unresolved.
- Label mapping and the relationship between labels and observation dates
  require further verification.
- Independent biological group counts and class balance are not established.
- Exact annotation-mask alignment and biological correspondence with SWIR/RGB
  remain unresolved.
- Calibration provenance has not been established; current values are
  described as raw intensity.
""")

st.warning(
    "The 272,912 observations represent pixels, not independent biological "
    "samples. Do not describe VNIR values as calibrated reflectance or make "
    "standard reflectance-based NDVI/NDRE claims without supporting evidence."
)

# SWIR
st.subheader("SWIR — Wheat Septoria")

st.markdown("""
**Verified investigation findings:**

- 256 spectral bands were identified.
- Data_description.csv contains 279 leaf metadata records.
- The metadata describes 48 pots and 96 pot-side groups.
- Treatment counts: 139 infected and 140 non-infected.
- Confidence levels: 246 records at confidence 1 and 33 at confidence 2.
- 259 coordinate CSV files were located.
- 20 expected coordinate CSV identifiers were not located.
- 96 scan IDs were matched to 96 pot-side metadata groups. This establishes
  scan-to-pot-side correspondence, not 96 independent biological samples.
- A folder-placement anomaly was identified for scan `18_D`.

**Unresolved limitations:**

- Reference-file availability and calibration provenance require verification.
- Completeness of the 20 missing coordinate CSV identifiers is unresolved.
- Metadata-to-scan and metadata-to-coordinate correspondence requires further
  verification.
- Scan-to-pot-side correspondence must not be interpreted as independent
  biological replication.
- Biological grouping and annotation alignment remain unresolved.
""")

st.warning(
    "The inspected archived .hyspex files were described as dark-current-corrected "
    "intensity. Although the publication describes reflectance calculation using "
    "dark and Spectralon SRS99 white references, matching reference files and "
    "calibration operations have not been verified as linked to these scans."
)

st.info(
    "Current permitted scope: descriptive exploratory analysis of archived "
    "dark-current-corrected intensity values. Do not treat them as verified "
    "reflectance or begin model training without the required evidence and approval."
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
    "The following investigation and research documents are maintained "
    "in the TerraSpectra GitHub repository. Click a document to view it."
)

github_base = (
    "https://github.com/afnaann04-max/"
    "TerraSpectra-Hyperspectral-Crop-Disease-Forecasting"
)
afnan_docs_url = f"{github_base}/blob/Afnan/docs/"
external_research_references = [
    (
        "VNIR Progress Report (25 November 2026) — Hiba branch",
        f"{github_base}/blob/Hiba/docs/VNIR_PROGRESS_REPORT_2026-11-25.md"
    ),
    (
        "SWIR Dataset Access Investigation (26 November 2026) — Fahma branch",
        f"{github_base}/blob/Fahma/docs/SWIR_DATASET_ACCESS_INVESTIGATION_2026-11-26.md"
    ),
    (
        "Consolidated Dataset Suitability Comparison — Afnan branch",
        f"{afnan_docs_url}CONSOLIDATED_DATASET_SUITABILITY_COMPARISON.md"
    ),
    (
        "Final Experimental Design — Afnan branch",
        f"{afnan_docs_url}FINAL_EXPERIMENTAL_DESIGN.md"
    ),
]

st.subheader("Latest scientific review documents")
for label, url in external_research_references:
    st.markdown(f"- [{label}]({url})")

st.subheader("Dataset-specific investigation and verification documents")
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
    link = f"{afnan_docs_url}{reference}"
    st.markdown(f"- [`{reference}`]({link})")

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

Initial application development, scientific content integration and deployment
are completed. Application validation and review are in progress.

Model training, validated predictions, forecasting and multimodal fusion
are not currently available or approved.
""")

st.caption("TerraSpectra | Limitations & References | Research status: 6 December 2026")
