import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dataset Comparison | TerraSpectra",
    page_icon="🌿",
    layout="wide"
)

from components.sidebar import render_sidebar
render_sidebar()

st.title("Dataset Comparison")
st.write(
    "Compare the Wheat Septoria VNIR and SWIR modalities and the three "
    "separately investigated RGB research candidates using the consolidated review."
)

st.info(
    "Current scope: dataset suitability, metadata and annotation review, quality "
    "checks, and descriptive EDA. Classification is conditional. Forecasting, "
    "early-detection performance claims, multimodal fusion, and prediction outputs "
    "are not approved."
)

st.subheader("1. Overall research status")
status = pd.DataFrame({
    "Dataset / modality": [
        "Wheat Septoria — VNIR", "Wheat Septoria — SWIR",
        "CCMT Tomato — RGB", "Rice Sheath Blight — RGB", "NWRD Wheat Rust — RGB"
    ],
    "Potential research task": [
        "Descriptive spectral / raw-intensity EDA",
        "Descriptive dark-current-corrected intensity EDA",
        "Separate five-class image classification investigation",
        "Separate six-stage severity classification investigation",
        "Separate RGB image-segmentation investigation"
    ],
    "Current suitability": [
        "Conditional — descriptive analysis only",
        "Conditional — metadata review and descriptive intensity EDA",
        "Conditional exploratory candidate",
        "Conditional exploratory candidate",
        "Conditional exploratory candidate"
    ],
    "Model training": ["Not approved"] * 5
})
st.dataframe(status, width="stretch", hide_index=True)
st.caption(
    "These are candidate research tasks, not approved validated independent experiments. "
    "RGB datasets are separate from the Wheat Septoria hyperspectral investigation."
)

st.subheader("2. Evidence terminology")
evidence = pd.DataFrame({
    "Term": ["Verified", "Reported", "Inferred", "Unresolved"],
    "Meaning": [
        "Directly checked in inspected reports, metadata, archive inventories, or code.",
        "Stated in a project report or publication, but not independently re-established in this review.",
        "A cautious interpretation of verified or reported facts.",
        "Available evidence is insufficient; do not present the point as established fact."
    ]
})
st.dataframe(evidence, width="stretch", hide_index=True)

st.subheader("3. Wheat Septoria hyperspectral comparison")
hyperspectral = pd.DataFrame({
    "Parameter": [
        "Crop / disease", "Genotypes", "Treatments", "Spectral information",
        "Available metadata / annotation evidence", "Current data terminology",
        "Permitted current analysis", "Important limitation"
    ],
    "VNIR": [
        "Durum wheat / Septoria tritici blotch (reported)",
        "EPO_67 and EPO_68 (reported)",
        "Inoculated and non-inoculated (reported)",
        "216 spectral bands",
        "Four scans: 1,024 spatial samples per scan; 272,912 annotated pixel observations across inspected scans; 10 leaf annotation files examined",
        "Raw intensity; calibrated reflectance is not established",
        "Read-only validation and descriptive band / intensity analysis",
        "Spatial samples and pixel observations are not independent biological samples; four-scan treatment/scan confounding, missing values and corrected-NPZ provenance require caution"
    ],
    "SWIR": [
        "Durum wheat / Septoria tritici blotch (reported)",
        "EPO_67 and EPO_68",
        "Infected and non-infected metadata groups",
        "256 bands; approximately 964.18–2494.39 nm",
        "279 leaf metadata records; 96 scan IDs matched to 96 pot-side groups; 259 leaf-coordinate CSVs; 20 expected coordinate CSV IDs not located",
        "Archived dark-current-corrected intensity; reflectance provenance unresolved",
        "Metadata / annotation review and carefully labelled descriptive intensity EDA",
        "Scan-to-pot-side correspondence does not establish independent biological samples; reflectance-reference correspondence, annotation completeness and biological grouping remain unresolved"
    ]
})
st.dataframe(hyperspectral, width="stretch", hide_index=True)

vnir_col, swir_col = st.columns(2)
with vnir_col:
    st.markdown("**VNIR — additional evidence**")
    st.metric("Spectral bands", "216")
    st.metric("Reported annotated pixel observations", "272,912")
    st.caption(
        "1,024 is the spatial-sample count per inspected scan; 272,912 is the "
        "annotated pixel-observation count. Neither is an independent biological sample count."
    )
with swir_col:
    st.markdown("**SWIR — additional evidence**")
    st.metric("Leaf metadata records", "279")
    st.metric("Coordinate CSVs located", "259")
    st.metric("Expected coordinate CSV IDs not located", "20")
    st.caption(
        "The 96 matches are scan-to-pot-side correspondences, not 96 independent "
        "biological samples. Missing coordinate CSVs do not prove scans are missing."
    )

st.warning(
    "Do not call VNIR values reflectance. Do not treat SWIR archived dark-current-corrected "
    "intensity as verified reflectance. The publication's reflectance procedure does not "
    "by itself establish that matching reference measurements are available and linked "
    "to the inspected scans."
)

st.subheader("4. RGB dataset comparison")
rgb = pd.DataFrame({
    "Dataset": ["CCMT Tomato", "Rice Sheath Blight", "NWRD Wheat Rust"],
    "Source": [
        "Mendeley Data — DOI 10.17632/bwh3zbpkpv.1",
        "Mendeley Data — DOI 10.17632/489spnkhp5.1",
        "Zenodo — DOI 10.5281/zenodo.21672928"
    ],
    "Potential task": [
        "Five-class image classification",
        "Six-stage severity classification",
        "RGB semantic segmentation"
    ],
    "Inspected / reported size": [
        "5,805 raw Tomato entries; 27,168 augmented entries",
        "1,609 JPG images; six reported severity stages",
        "100 RGB images and 100 masks"
    ],
    "Key quality findings": [
        "Train-Test exact-content overlap; two cross-class label-conflict groups; incomplete raw-to-augmented exact lineage",
        "Seven exact duplicate groups; two visually confirmed cross-stage duplicate pairs with unresolved labels",
        "One image-mask dimension mismatch; one duplicate RGB pair with differing masks; mask mapping unresolved"
    ],
    "Current suitability": [
        "Conditional exploratory candidate; supplied Test partition not suitable for independent evaluation",
        "Conditional exploratory candidate; duplicate, label and biological-independence issues unresolved",
        "Conditional exploratory candidate; mask, duplicate, independence and licence issues unresolved"
    ]
})
st.dataframe(rgb, width="stretch", hide_index=True)

with st.expander("CCMT Tomato — detailed findings"):
    st.markdown("""
    - Five reported classes: Healthy, Leaf blight, Leaf curl, Septoria leaf spot,
      and Verticillium wilt.
    - The archive investigation reports 5,805 raw Tomato entries and 27,168
      augmented entries (21,723 Train and 5,445 Test).
    - 4,084 unique image contents were shared between Train and Test by exact SHA-256 hash.
    - These correspond to 4,085 matching Train-Test file pairs because one shared
      content hash has multiple Train files; unique contents and file pairs are
      different counting units.
    - Two exact-content cross-class label-conflict groups were identified.
    - 4,771 raw entries had exact augmented matches; 1,034 did not.
    - Publication counts differ from inspected archive counts; the discrepancy remains unresolved.
    - Reliable plant, leaf, or specimen identifiers have not been established.
    """)

with st.expander("Rice Sheath Blight — detailed findings"):
    st.markdown("""
    - 1,609 JPG images are assigned to six reported severity stages.
    - Seven exact duplicate groups were identified.
    - Five duplicate groups have the same stage label; two contain cross-stage duplicates.
    - Two cross-stage duplicate pairs were visually confirmed as identical images,
      but their correct labels remain unresolved.
    - Filename patterns do not establish confirmed plant or specimen identities.
    - The exact numerical severity standard and reproducibility of all stage boundaries remain unresolved.
    """)

with st.expander("NWRD Wheat Rust — detailed findings"):
    st.markdown("""
    - 100 RGB images have filename-stem mask counterparts.
    - One RGB-mask pair has mismatched dimensions.
    - Masks contain grayscale pixel values 0 and 255, but the exact semantic class mapping remains unresolved.
    - One exact duplicate RGB pair exists in the training partition; the corresponding masks differ.
    - Biological independence has not been established.
    - Licence evidence conflicts: the NLM catalogue lists CC BY 4.0, while the
      Zenodo dataset record does not clearly establish the same licence for the
      archive. The GitHub code licence does not establish rights for dataset
      assets; confirm the dataset-specific licence before redistribution.
    """)

st.warning(
    "The three RGB datasets represent different crops, diseases, annotation structures and research tasks. "
    "Do not combine them with each other or with the Wheat Septoria VNIR/SWIR data, "
    "and do not imply sample-level correspondence."
)

st.subheader("5. Current investigation and approval status")
investigation = pd.DataFrame({
    "Area": ["VNIR", "SWIR", "CCMT Tomato", "Rice Sheath Blight", "NWRD Wheat Rust"],
    "Evidence currently available": [
        "Feature-extraction report; 216 bands and exploratory analysis reported",
        "Access / metadata investigation; archive structure and sample relationships examined",
        "Source investigation and Tomato archive verification findings",
        "Source investigation and image / severity-label verification findings",
        "Source investigation and image-mask archive verification findings"
    ],
    "Open readiness issues": [
        "Biological unit, group hierarchy, label/date mapping and calibration provenance",
        "20 coordinate CSV IDs, scan/annotation mapping and reflectance-reference correspondence",
        "Label conflicts, raw/augmented lineage, duplicate overlap and biological identity",
        "Cross-stage duplicate labels, severity standard and biological identity",
        "Mask semantics, dimension mismatch, duplicate-mask disagreement, biological identity and licence"
    ],
    "Current decision": [
        "Descriptive raw-intensity EDA only",
        "Metadata review and descriptive intensity EDA only",
        "Conditional exploratory candidate; no independent evaluation approval",
        "Conditional exploratory candidate; no independent evaluation approval",
        "Conditional exploratory candidate; no independent evaluation approval"
    ]
})
st.dataframe(investigation, width="stretch", hide_index=True)

st.subheader("6. Approved and unapproved scope")
scope = pd.DataFrame({
    "Activity": [
        "Dataset/source and metadata verification",
        "Annotation and data-quality audit",
        "Modality-specific descriptive EDA",
        "Dataset-explorer dashboard",
        "Classification",
        "Reflectance transformation / interpretation",
        "Forecasting and early-detection claims",
        "Multimodal fusion",
        "Deployment of model predictions"
    ],
    "Decision": [
        "Proceed",
        "Proceed",
        "Proceed within documented limitations",
        "Proceed",
        "Conditional — requires classification readiness approval",
        "Not approved until provenance is resolved",
        "Not approved",
        "Not approved",
        "Not approved"
    ]
})
st.dataframe(scope, width="stretch", hide_index=True)

st.subheader("7. Key conclusions")
st.markdown("""
- The Wheat Septoria hyperspectral dataset remains the primary project candidate,
  but its experimental suitability is not fully validated.
- VNIR and SWIR must be investigated independently.
- The three RGB datasets remain separate conditional exploratory candidates.
- Dataset counts must always state their unit: images, leaves, scans, pixel observations,
  coordinate files, or biological units.
- Classification requires a defensible independent biological unit, valid labels,
  adequate group counts and an approved group-aware split.
- Forecasting requires longitudinal identity and a defined future outcome.
- Fusion requires verified paired biological samples and compatible acquisition,
  labels and preprocessing provenance.
""")

st.info(
    "This page summarizes the consolidated dataset suitability comparison and final "
    "experimental design prepared on 2–3 December 2026. It records research "
    "recommendations, not completed model experiments."
)
st.caption("TerraSpectra | Dataset Comparison | Research status: 6 December 2026")
