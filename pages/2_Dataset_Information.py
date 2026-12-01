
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

        st.write("**Investigation findings:**")
        st.markdown("""
        - 100 RGB images and 100 corresponding mask files.
        - One image-mask dimension mismatch was identified.
        - Two identical RGB images were found with different masks.
        - No exact RGB image overlap was identified between Train and Test.
        - The mask class interpretation remains unresolved.
        """)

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

        st.write("**Investigation findings:**")
        st.markdown("""
        - Exact duplicate image content was identified across Train and Test.
        - Two cross-class label conflict groups were identified.
        - The supplied Test set is unsuitable for independent evaluation
          without resolving the overlap.
        - Biological sample independence has not been established.
        """)

    with st.expander("3. Rice Sheath Blight"):
        st.write("**Data type:** RGB rice disease images")
        st.metric("Reported original images", "1,609")

        st.write("**Investigation findings:**")
        st.markdown("""
        - Six disease severity folders are reported.
        - Duplicate image groups were identified.
        - The severity scale and exact image-to-label mapping
          require further verification.
        - Biological sample independence remains unresolved.
        """)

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

    st.subheader("Current investigation status")
    st.markdown("""
    - VNIR metadata file identified.
    - A Python script for processed VNIR feature validation is available.
    - The script checks missing values, duplicate rows,
      constant columns, statistics and highly correlated features.
    """)

    st.warning(
        "Raw VNIR measurements, spectral bands, image dimensions "
        "and metadata-to-file mapping have not yet been verified "
        "in the inspected repository."
    )


# SWIR SECTION
with swir_tab:
    st.header("Short-Wave Infrared (SWIR)")

    st.write("**Crop:** Durum wheat")
    st.write("**Disease:** Septoria tritici blotch")

    c1, c2 = st.columns(2)
    c1.metric("Genotypes", "EPO_67 and EPO_68")
    c2.metric("Treatments", "2")

    st.subheader("Experimental information")
    st.markdown("""
    - Inoculated and non-inoculated treatments
    - Observation period: Approximately -1 to 20 days
      post-inoculation
    - Metadata file: `SWIR_data.csv`
    """)

    st.subheader("Current investigation status")
    st.markdown("""
    - SWIR metadata file identified.
    - Experimental information is documented in the
      hyperspectral metadata analysis.
    """)

    st.warning(
        "Raw SWIR measurements, spectral bands, image dimensions "
        "and metadata-to-file mapping have not yet been verified "
        "in the inspected repository."
    )


st.divider()
st.caption(
    "TerraSpectra | Dataset Information | Research findings "
    "are subject to further verification."
)
