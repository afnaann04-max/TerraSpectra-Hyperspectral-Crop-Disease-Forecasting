
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Dataset Information | TerraSpectra",
    page_icon="🌿",
    layout="wide"
)

from components.sidebar import render_sidebar

render_sidebar()

st.title("Dataset Information")
st.write(
    "Explore the RGB, VNIR and SWIR datasets investigated "
    "in the TerraSpectra research project."
)

st.info(
    "RGB, VNIR and SWIR are presented separately because "
    "their data types, research objectives and limitations differ."
)

rgb_tab, vnir_tab, swir_tab = st.tabs([
    "📷 RGB Imaging",
    "🔬 VNIR Hyperspectral",
    "🌈 SWIR Hyperspectral"
])

# RGB SECTION
with rgb_tab:
    st.header("RGB Dataset Investigation")
    st.write(
        "RGB datasets contain conventional colour images "
        "investigated for crop disease classification or segmentation."
    )

    st.subheader("Datasets investigated")

    with st.expander("1. NWRD – Wheat Rust", expanded=True):
        st.write("**Data type:** RGB images and corresponding masks")
        st.write("**Reported archive inventory:**")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total image-mask pairs", "100")
        c2.metric("Training pairs", "90")
        c3.metric("Testing pairs", "10")

        st.write("**Archive and image-mask findings:**")
        st.markdown("""
        - 100 JPG RGB images and 100 PNG masks; all 100 filename-stem pairs were found.
        - Train/Test distribution: 90 pairs in Train and 10 in Test.
        - 99 image-mask pairs have matching dimensions.
        - One mismatch: `train/images/101.jpg` is 3612 × 3456, while
          `train/masks/101.png` is 3593 × 3435.
        - Masks are grayscale with pixel values 0 and 255; the semantic
          class mapping for these values remains unresolved.
        - One exact duplicate RGB pair was found in Train: `15.jpg` and
          `32.jpg`. Their masks differ, so annotation validity is unresolved.
        - No exact RGB image duplicate was identified across Train and Test;
          this does not establish biological independence.
        - Plant or specimen identifiers have not been verified.
        """)

        st.warning(
            "Current suitability: conditional exploratory RGB segmentation "
            "candidate. Resolve mask semantics, the dimension mismatch, "
            "duplicate-mask disagreement, biological independence and "
            "redistribution rights before training."
        )

    with st.expander("2. CCMT – Tomato"):
        st.write("**Data type:** RGB tomato leaf images")
        c1, c2, c3 = st.columns(3)
        c1.metric("Raw images", "5,805")
        c2.metric("Train images", "21,723")
        c3.metric("Test images", "5,445")

        st.write("**Investigated classes:**")
        st.markdown("""
        - Healthy
        - Leaf blight
        - Leaf curl
        - Septoria leaf spot
        - Verticillium wilt
        """)

        st.write("**Exact-content overlap and archive findings:**")
        c1, c2, c3 = st.columns(3)
        c1.metric("Unique contents shared across Train/Test", "4,084")
        c2.metric("Test entries with exact Train match", "4,084")
        c3.metric("Test entries without exact Train match", "1,361")

        st.warning(
            "The supplied Test partition is unsuitable for independent "
            "evaluation because of extensive exact Train-Test image-content overlap."
        )

        st.markdown("""
        - There were 4,085 matching Train-Test file pairs because one shared
          hash had multiple Train files.
        - Two exact-content cross-class label-conflict groups were identified;
          their correct labels remain unresolved.
        - 4,771 raw entries had exact augmented matches; 1,034 did not.
        - Perceptual-hash results produced candidate near-duplicate groups;
          these are not confirmed exact duplicates.
        - Reliable plant, leaf or specimen identifiers have not been established.
        """)

        st.warning(
            "The inspected archive reports 5,805 raw and 27,168 augmented "
            "Tomato entries. The publication reports 5,435 raw and 27,178 "
            "augmented images. This count discrepancy requires reconciliation."
        )

        st.caption(
            "Current suitability: conditional exploratory five-class Tomato "
            "candidate. Investigate a new content-grouped split only after "
            "reviewing label conflicts and lineage. Biological independence "
            "remains unresolved."
        )

    with st.expander("3. Rice Sheath Blight"):
        st.write("**Data type:** RGB rice disease images")
        st.metric("Reported original images", "1,609")

        st.write("**Dataset information:**")
        st.markdown("""
        - Source: Mendeley Data.
        - Dataset: Colour-Mix Augmentation Dataset for Rice Sheath Blight
          Severity Estimation.
        - DOI: `10.17632/489spnkhp5.1`
        - Reported licence: CC BY 4.0.
        - Six reported severity stages.
        """)

        st.write("**Duplicate and label findings:**")
        st.markdown("""
        - Seven exact duplicate groups were identified: five same-stage
          groups and two cross-stage groups.
        - The two cross-stage duplicate pairs were visually confirmed as
          identical images, but their correct Stage-2 versus Stage-3 labels
          remain unresolved.
        - Filename patterns provide candidate observation groups but do not
          establish confirmed plant or specimen identities.
        - The README reports dimensions of 3024 × 4032; inspected image
          dimensions differ (1,528 images at 4032 × 3024 and 81 at 3024 × 3024).
        - The exact numerical severity standard and reproducibility of all
          stage boundaries remain unresolved.
        - Image-to-label mapping has not been independently verified for
          every image.
        """)

        st.warning(
            "Do not assume that a standard 0–9 disease severity scale applies "
            "to this dataset."
        )

        st.caption(
            "Current suitability: conditional exploratory six-stage severity "
            "candidate. Review duplicate groups, conflicting labels and "
            "biological grouping before independent evaluation."
        )

    st.warning(
        "RGB datasets are conventional image datasets. "
        "They are not hyperspectral measurements."
    )


# VNIR SECTION
with vnir_tab:
    st.header("Visible and Near-Infrared (VNIR)")

    st.write("**Crop:** Durum wheat")
    st.write("**Disease:** Septoria tritici blotch")

    c1, c2 = st.columns(2)
    c1.metric("Genotypes", "EPO_67 and EPO_68")
    c2.metric("Observation period", "Approximately -1 to 20 days")

    st.subheader("Experimental information")
    st.markdown("""
    - Treatments: Inoculated and non-inoculated
    - Spectral modality: Visible and Near-Infrared
    - Metadata file: `VNIR_data.csv`
    """)

    st.subheader("Feature-extraction evidence")
    c1, c2 = st.columns(2)
    c1.metric("Spectral bands", "216")
    c2.metric("Reported annotated pixel observations", "272,912")

    st.markdown("""
    - Each of the four inspected scans contains 1,370 lines, 1,024 spatial
      samples and 216 spectral bands.
    - Across the four inspected scans, 272,912 annotated pixel observations
      were recorded; these are not independent biological samples.
    - Ten leaf annotation files were examined.
    - The pixel-level table is reported as 272,912 rows and 220 columns:
      216 spectral-band columns plus four metadata columns.
    - Band correlations and smoothing were explored.
    - Savitzky–Golay smoothing was evaluated but was not applied to the
      primary dataset.
    """)

    st.warning(
        "The 1,024 figure is the spatial-sample count per inspected scan; "
        "272,912 is the annotated pixel-observation count across the inspected "
        "scans. Neither is an independent biological sample count."
    )

    st.subheader("Four inspected VNIR scan-to-pot mappings")
    st.dataframe(pd.DataFrame({
        "Scan ID": ["01_D", "04_D", "07_D", "10_D"],
        "Treatment": ["Infected", "Non-infected", "Infected", "Non-infected"],
        "Genotype": ["EPO_68", "EPO_68", "EPO_67", "EPO_67"],
        "Pot": [1, 4, 7, 10]
    }), width="stretch", hide_index=True)
    st.warning(
        "Treatment is confounded with scan identity in this four-scan subset. "
        "These observations do not independently establish a disease-related "
        "spectral effect."
    )

    st.subheader("Missing values and corrected-NPZ provenance")
    st.markdown("""
    - Baseline data contained 7,559 missing values.
    - The corrected NPZ contained 8,282 NaN values, including 723 values
      corresponding to the raw ignore value `4095`.
    - Corrected-NPZ processing provenance remains incomplete.
    """)

    st.subheader("Unresolved issues")
    st.markdown("""
    - Biological experimental unit and grouping hierarchy.
    - Complete longitudinal tracking across pots, leaves and dates is unverified.
    - Label mapping and relationship between labels and observation dates.
    - Independent group counts and class balance.
    - Calibration provenance: current values are described as raw intensity.
    - Exact annotation-mask alignment and biological correspondence with
      SWIR/RGB.
    - Standard reflectance-based NDVI/NDRE claims are not justified by
      current evidence.
    """)

    st.caption(
        "Current suitability: conditional descriptive raw-intensity analysis "
        "only. Do not call VNIR values calibrated reflectance without "
        "supporting provenance."
    )


# SWIR SECTION
with swir_tab:
    st.header("Short-Wave Infrared (SWIR)")

    st.write("**Crop:** Durum wheat")
    st.write("**Disease:** Septoria tritici blotch")

    c1, c2, c3 = st.columns(3)
    c1.metric("Spectral bands", "256")
    c2.metric("Leaf metadata records", "279")
    c3.metric("Coordinate CSVs located", "259")

    c1, c2 = st.columns(2)
    c1.metric("Expected coordinate CSV IDs not located", "20")
    c2.metric("Pot-side scan IDs matched to metadata groups", "96")

    st.subheader("Metadata evidence")
    st.markdown("""
    - Official dataset DOI: `10.57745/WVP0FJ`.
    - `Data_description.csv`: 279 leaf metadata records, 48 pots and
      96 pot-side groups.
    - Genotypes: EPO_67 and EPO_68.
    - Treatments: Infected and Non-infected.
    - Treatment counts reported: 139 infected and 140 non-infected.
    - Confidence levels: 246 records at confidence 1 and 33 at confidence 2.
    - `SWIR_data.csv` contains aggregate collection counts by pot, date and side.
    - A folder-placement anomaly was identified for scan `18_D`.
    - The 20 missing coordinate CSVs are missing annotations in the inspected
      archive; they are not proof that the corresponding scans are missing.
    """)

    st.subheader("Reflectance and intensity caution")
    st.warning(
        "The inspected archived `.hyspex` files were described as "
        "dark-current-corrected intensity. The publication describes "
        "reflectance calculation using dark and Spectralon SRS99 white "
        "references, but matching reference files and calibration operations "
        "have not been verified as available and linked to these scans."
    )

    st.write(
        "**Permitted wording:** descriptive exploratory analysis of archived "
        "dark-current-corrected intensity values, without treating them as "
        "verified reflectance."
    )

    st.subheader("Unresolved issues")
    st.markdown("""
    - Reference-file and calibration provenance.
    - Completeness of the 20 missing coordinate CSV identifiers.
    - Metadata-to-scan and metadata-to-coordinate correspondence.
    - Biological grouping and annotation alignment; scan-to-pot-side
      correspondence does not establish independent biological samples.
    """)

    st.caption(
        "Current suitability: conditional metadata/annotation review and "
        "descriptive intensity EDA. Do not reconstruct reflectance or begin "
        "model training until the relevant evidence and approvals are in place."
    )


st.divider()
st.caption(
    "TerraSpectra | Dataset Information | Research status: 6 December 2026. "
    "Findings remain subject to further verification."
)
