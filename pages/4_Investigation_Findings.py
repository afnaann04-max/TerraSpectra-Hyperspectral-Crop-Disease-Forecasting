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
    "Consolidated evidence from the separately investigated RGB datasets and "
    "the Wheat Septoria VNIR/SWIR investigations. RGB, VNIR and SWIR findings "
    "are kept separate; no cross-modal sample correspondence is assumed."
)

st.info(
    "This page reports dataset structure, metadata, annotation and quality findings. "
    "It does not present trained model performance, disease predictions or validated "
    "forecasting results."
)

st.subheader("Evidence status")
evidence = pd.DataFrame({
    "Term": ["Verified", "Reported", "Inferred", "Unresolved"],
    "Meaning": [
         "Directly inspected or reproduced through archive, metadata or inventory checks.",
         "Stated in a project report or publication but not independently verified against the underlying source files.",
         "A cautious interpretation of verified or reported facts.",
         "Evidence is insufficient; do not present the point as established fact."
    ]
})
st.dataframe(evidence, width="stretch", hide_index=True)

# 1. NWRD
st.divider()
st.header("1. NWRD — Wheat Rust")
st.caption(
    "RGB archive-level verification findings are based on the Afnan RGB "
    "investigation reports; the three RGB datasets are assessed separately."
)
st.write(
    "RGB image-segmentation candidate. Findings below describe archive and "
    "image-mask checks; they do not establish segmentation performance."
)

c1, c2, c3 = st.columns(3)
c1.metric("RGB images", "100")
c2.metric("PNG masks", "100")
c3.metric("Filename-stem pairs", "100")

st.subheader("Train/Test distribution")

nwrd_split = pd.DataFrame({
    "Dataset split": ["Train", "Test", "Total"],
    "Image-mask pairs": [90, 10, 100]
})

st.dataframe(nwrd_split, width="stretch", hide_index=True)

nwrd_inventory = pd.DataFrame({
    "Inspection": [
        "Total archive files", "Train image-mask pairs", "Test image-mask pairs",
        "JPG images", "PNG masks", "Matching image/mask dimensions",
        "Dimension mismatches", "Corrupt archive files"
    ],
    "Finding": [
        "200", "90", "10", "100", "100", "99", "1", "None identified"
    ]
})
st.dataframe(nwrd_inventory, width="stretch", hide_index=True)

st.subheader("Image-mask and annotation findings")
st.warning(
    "One image-mask dimension mismatch was identified: "
    "`train/images/101.jpg` is 3612 × 3456, while "
    "`train/masks/101.png` is 3593 × 3435."
)
st.markdown("""
- All 100 RGB images have filename-stem mask counterparts.
- Masks are grayscale and contain pixel values 0 and 255.
- The exact semantic class mapping for 0 and 255 remains unresolved.
- One exact duplicate RGB pair was found in the training partition: `15.jpg` and `32.jpg`.
  Their masks differ, and annotation validity remains unresolved.
- No exact RGB image duplicate was identified across Train and Test. This does not
  establish biological independence.
- Plant or specimen identifiers have not been verified.
""")

st.subheader("Licence and suitability")
st.warning(
    "Licence evidence conflicts: the NLM catalogue lists CC BY 4.0, while the "
    "Zenodo record does not clearly establish the same licence for the archive. "
    "The GitHub code licence must not be assumed to cover dataset assets."
)
st.caption(
    "Current suitability: conditional exploratory RGB segmentation candidate. "
    "Resolve mask semantics, dimension mismatch, duplicate-mask disagreement, "
    "biological independence and redistribution rights before training."
)

# 2. CCMT
st.divider()
st.header("2. CCMT — Tomato")
st.write(
    "Five-class RGB classification candidate. The inspected archive counts and "
    "publication counts differ; this discrepancy remains unresolved."
)

c1, c2, c3 = st.columns(3)
c1.metric("Raw Tomato entries", "5,805")
c2.metric("Train augmented entries", "21,723")
c3.metric("Test augmented entries", "5,445")

ccmt_classes = pd.DataFrame({
    "Reported class": [
        "Healthy", "Leaf blight", "Leaf curl",
        "Septoria leaf spot", "Verticillium wilt"
    ],
    "Raw entries in inspected inventory": [470, 1301, 518, 2743, 773]
})
st.dataframe(ccmt_classes, width="stretch", hide_index=True)

st.subheader("Exact-content overlap")
c1, c2, c3 = st.columns(3)
c1.metric("Unique contents shared across Train/Test", "4,084")
c2.metric("Test entries with exact Train match", "4,084")
c3.metric("Test entries without exact Train match", "1,361")

st.warning(
    "The supplied Test partition is unsuitable for independent evaluation "
    "because of extensive exact Train-Test image-content overlap."
)

st.markdown("""
**Additional archive findings:**

- There were 4,085 matching Train-Test file pairs because one shared hash
  had multiple Train files.
- Two exact-content cross-class label-conflict groups were identified;
  their correct labels remain unresolved.
- 4,771 raw entries had exact augmented matches; 1,034 did not.
- Perceptual-hash results produced candidate near-duplicate groups. These
  are not equivalent to confirmed exact duplicates.
- Reliable plant, leaf or specimen identifiers have not been established.
""")

st.warning(
    "The inspected archive reports 5,805 raw and 27,168 augmented Tomato entries. "
    "The publication reports 5,435 raw and 27,178 augmented images. "
    "The count discrepancy requires reconciliation."
)
st.caption(
    "Current suitability: conditional exploratory five-class Tomato candidate. "
    "A new content-grouped split may be investigated only after label conflicts "
    "and lineage issues are reviewed. Biological independence remains unresolved."
)

# 3. Rice
st.divider()
st.header("3. Rice Sheath Blight")
st.write(
    "Six-stage RGB severity-classification candidate. Dataset documentation "
    "reports expert-reviewed severity labels, but individual image-stage "
    "assignments and biological independence are not fully validated."
)

c1, c2 = st.columns(2)
c1.metric("JPG images", "1,609")
c2.metric("Reported severity stages", "6")

st.subheader("Duplicate group verification")

rice_duplicates = pd.DataFrame({
    "Duplicate finding": [
        "Total exact duplicate groups",
        "Same-stage duplicate groups",
        "Cross-stage duplicate groups"
    ],
    "Count": [7, 5, 2]
})

st.dataframe(rice_duplicates, width="stretch", hide_index=True)

st.markdown("""
**Dataset information**

- Source: Mendeley Data.
- Dataset: Colour-Mix Augmentation Dataset for Rice Sheath Blight Severity Estimation.
- DOI: `10.17632/489spnkhp5.1`.
- Reported licence: CC BY 4.0.
""")

st.subheader("Duplicate and label findings")
rice_findings = pd.DataFrame({
    "Check": [
        "Exact duplicate groups",
        "Same-stage duplicate groups",
        "Cross-stage duplicate groups",
        "Visually confirmed cross-stage duplicate pairs",
        "Image dimension groups"
    ],
    "Finding": [
        "7", "5", "2", "2", "1,528 images at 4032 × 3024; 81 at 3024 × 3024"
    ]
})
st.dataframe(rice_findings, width="stretch", hide_index=True)

st.markdown("""
- The two cross-stage duplicate pairs were visually confirmed as identical images,
  but their correct Stage-2 versus Stage-3 labels remain unresolved.
- Filename patterns provide candidate observation groups but do not establish
  confirmed plant or specimen identities.
- The README reports dimensions of 3024 × 4032; the inspected image dimensions
  differ as listed above.
- The exact numerical severity standard and reproducibility of all stage
  boundaries remain unresolved.
- Image-to-label mapping has not been independently verified for every image.
""")

st.warning(
    "Do not assume that a standard 0–9 disease severity scale applies to this dataset."
)
st.caption(
    "Current suitability: conditional exploratory six-stage severity candidate. "
    "Review duplicate groups, conflicting labels and biological grouping before "
    "any independent evaluation."
)

# 4. VNIR
st.divider()
st.header("4. VNIR — Wheat Septoria Hyperspectral Dataset")
st.write(
    "The available feature-extraction report supports descriptive investigation. "
    "It does not establish validated disease prediction."
)

c1, c2 = st.columns(2)
c1.metric("Spectral bands", "216")
c2.metric("Annotated pixel observations", "272,912")

st.markdown("""
**Evidence available**

- Each of the four inspected scans contains 1,370 lines, 1,024 spatial
  samples and 216 spectral bands.
- Across the four inspected scans, 272,912 annotated pixel observations
  were recorded. These are spatial/pixel observations, not independent
  biological samples.
- Ten leaf annotation files were examined.
- The pixel-level table is reported as 272,912 rows and 220 columns:
  216 spectral-band columns plus four metadata columns.
- Band correlations and smoothing were explored.
- Savitzky–Golay smoothing was evaluated but was not applied to the primary dataset.
""")

st.warning(
    "The 1,024 figure describes spatial samples per scan, while 272,912 "
    "describes annotated pixel observations across the inspected scans. "
    "Neither figure is a count of independent biological samples."
)

st.subheader("Inspected scan-to-pot mappings")
vnir_mapping = pd.DataFrame({
    "Scan ID": ["01_D", "04_D", "07_D", "10_D"],
    "Treatment": ["Infected", "Non-infected", "Infected", "Non-infected"],
    "Genotype": ["EPO_68", "EPO_68", "EPO_67", "EPO_67"],
    "Pot": [1, 4, 7, 10]
})
st.dataframe(vnir_mapping, width="stretch", hide_index=True)
st.warning(
    "In this four-scan inspected subset, treatment is confounded with scan "
    "identity. These mappings do not establish an independent disease effect "
    "or provide independent biological replication."
)

st.subheader("Missing values and corrected-NPZ provenance")
st.markdown("""
- Baseline data contained 7,559 missing values.
- The corrected NPZ contained 8,282 NaN values.
- This includes 723 values corresponding to the raw ignore value `4095`.
- The processing provenance for the corrected NPZ is incomplete; the
  transformation history cannot yet be fully reconstructed.
""")

st.markdown("""
**Unresolved issues**

- Biological experimental unit and grouping hierarchy; the four scan-to-pot
  mappings do not establish independent biological samples.
- Complete longitudinal tracking across pots, leaves and dates is unverified.
- Label mapping and relationship between labels and observation dates.
- Independent group counts and class balance.
- Calibration provenance: current values are described as raw intensity.
- Exact annotation-mask alignment and biological correspondence with SWIR/RGB.
- Standard reflectance-based NDVI/NDRE claims are not justified by current evidence.
""")

st.caption(
    "Current suitability: conditional descriptive raw-intensity analysis only. "
    "Do not call VNIR values calibrated reflectance without supporting provenance."
)

# 5. SWIR
st.divider()
st.header("5. SWIR — Wheat Septoria Hyperspectral Dataset")
st.write(
    "Initial access, metadata and archive-structure investigation is available. "
    "Reflectance interpretation and model training are not approved."
)

c1, c2, c3 = st.columns(3)
c1.metric("Spectral bands", "256")
c2.metric("Leaf metadata records", "279")
c3.metric("Coordinate CSVs located", "259")

c1, c2 = st.columns(2)
c1.metric("Expected coordinate CSV IDs not located", "20")
c2.metric("Pot-side scan IDs matched to metadata groups", "96")

st.markdown("""
**Metadata evidence**

- Official dataset DOI: `10.57745/WVP0FJ`.
- `Data_description.csv`: 279 leaf metadata records, 48 pots and 96 pot-side groups.
- Genotypes: EPO_67 and EPO_68.
- Treatments: Infected and Non-infected.
- Treatment counts reported: 139 infected and 140 non-infected.
- Confidence levels: 246 records at confidence 1 and 33 at confidence 2.
- `SWIR_data.csv` contains aggregate collection counts by pot, date and side.
- 96 scan IDs were matched to 96 pot-side metadata groups. This is
  scan-to-pot-side correspondence, not evidence of 96 independent
  biological samples.
- A folder-placement anomaly was identified for scan `18_D`.
- The 20 missing coordinate CSVs are missing annotations in the inspected archive;
  they are not proof that the corresponding scans are missing.
""")

st.subheader("Reflectance and intensity caution")
st.warning(
    "The inspected archived `.hyspex` files were described as dark-current-corrected "
    "intensity. The publication describes reflectance calculation using dark and "
    "Spectralon SRS99 white references, but matching reference files and calibration "
    "operations have not been verified as available and linked to these scans."
)

st.markdown("""
**Permitted wording:** descriptive exploratory analysis of archived
dark-current-corrected intensity values, without treating them as verified reflectance.

**Unresolved issues**

- Reference-file and calibration provenance.
- Completeness of the 20 missing coordinate CSV identifiers.
- Metadata-to-scan and metadata-to-coordinate correspondence.
- Biological grouping and annotation alignment; scan-to-pot-side matching
  does not establish independent biological samples.
""")

st.caption(
    "Current suitability: conditional metadata/annotation review and descriptive "
    "intensity EDA. Do not reconstruct reflectance or begin model training until "
    "the relevant evidence and approvals are in place."
)

# Overall
st.divider()
st.header("6. Consolidated research limitations")

limitations = [
    "The Wheat Septoria hyperspectral dataset is the primary project candidate, but its experimental suitability is not fully validated.",
    "VNIR and SWIR must be investigated independently; sample-level correspondence is not established.",
    "The three RGB datasets are separate conditional candidates and are not interchangeable with the Wheat Septoria hyperspectral data.",
    "Counts must state their unit: images, leaves, scans, pixel observations, coordinate files or biological units.",
    "Classification requires a defensible independent biological unit, valid labels, adequate group counts and an approved group-aware split.",
    "Forecasting requires longitudinal identity, a defined future target and a time-aware evaluation design.",
    "Multimodal fusion requires verified paired biological units, compatible labels and acquisition timing, and modality-specific provenance.",
    "No validated disease prediction, forecasting or model-performance results are available."
]

for item in limitations:
    st.markdown(f"- {item}")

st.error(
    "No validated disease prediction or forecasting performance results are "
    "reported by these investigations. Do not present exploratory findings as "
    "validated biomarkers or model results."
)

st.info(
    "Source basis: TerraSpectra Consolidated Dataset Suitability Comparison "
    "and Final Experimental Design, prepared 2–3 December 2026, together with "
    "the documented dataset-specific archive investigations."
)

st.caption("TerraSpectra | Investigation Findings | Research status: 5 December 2026")
