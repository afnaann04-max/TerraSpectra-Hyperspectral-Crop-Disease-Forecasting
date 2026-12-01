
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
    "Compare the characteristics, research objectives "
    "and investigation status of the three data modalities."
)

st.info(
    "RGB, VNIR and SWIR represent different data modalities. "
    "Their findings should not be treated as directly interchangeable."
)

# Comparison table
st.subheader("1. Dataset Characteristics")

comparison = pd.DataFrame({
    "Feature": [
        "Data modality",
        "Crop",
        "Disease",
        "Data type",
        "Research objective",
        "Metadata identified",
        "Current status"
    ],
    "RGB": [
        "Visible colour imaging",
        "Wheat, tomato and rice",
        "Multiple crop diseases",
        "2D colour images and masks",
        "Classification and segmentation investigation",
        "Dataset-specific documentation",
        "Dataset investigation completed; suitability conditional"
    ],
    "VNIR": [
        "Visible and Near-Infrared",
        "Durum wheat",
        "Septoria tritici blotch",
        "Hyperspectral measurements",
        "Spectral pattern analysis",
        "VNIR_data.csv",
        "Metadata identified; raw data verification pending"
    ],
    "SWIR": [
        "Short-Wave Infrared",
        "Durum wheat",
        "Septoria tritici blotch",
        "Hyperspectral measurements",
        "Spectral pattern analysis",
        "SWIR_data.csv",
        "Metadata identified; raw data verification pending"
    ]
})

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)


# RGB summary
st.subheader("2. RGB Investigation Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("NWRD image-mask pairs", "100")
    st.caption("90 training and 10 testing pairs")

with col2:
    st.metric("CCMT augmented images", "27,168")
    st.caption("21,723 Train and 5,445 Test")

with col3:
    st.metric("Rice original images", "1,609")
    st.caption("Six reported severity folders")


# Hyperspectral comparison
st.subheader("3. Hyperspectral Experimental Context")

hyperspectral = pd.DataFrame({
    "Parameter": [
        "Crop",
        "Disease",
        "Genotypes",
        "Treatments",
        "Observation period",
        "Metadata file"
    ],
    "VNIR": [
        "Durum wheat",
        "Septoria tritici blotch",
        "EPO_67 and EPO_68",
        "Inoculated and non-inoculated",
        "Approximately -1 to 20 days",
        "VNIR_data.csv"
    ],
    "SWIR": [
        "Durum wheat",
        "Septoria tritici blotch",
        "EPO_67 and EPO_68",
        "Inoculated and non-inoculated",
        "Approximately -1 to 20 days",
        "SWIR_data.csv"
    ]
})

st.dataframe(
    hyperspectral,
    use_container_width=True,
    hide_index=True
)


# Investigation status
st.subheader("4. Investigation Status")

status_data = pd.DataFrame({
    "Area": ["RGB", "VNIR", "SWIR"],
    "Metadata / source investigation": [
        "Documented",
        "Partially documented",
        "Partially documented"
    ],
    "Raw data verification": [
        "Completed for inspected RGB archives",
        "Pending",
        "Pending"
    ],
    "Model evaluation": [
        "Not completed",
        "Not completed",
        "Not completed"
    ]
})

st.dataframe(
    status_data,
    use_container_width=True,
    hide_index=True
)


# Key observations
st.subheader("5. Key Observations")

st.markdown("""
- RGB datasets contain conventional colour images and have
  separate crop-specific investigation findings.
- VNIR and SWIR are separate hyperspectral modalities
  associated with the durum wheat experiment.
- The available hyperspectral metadata does not establish
  that raw spectral measurements have been verified.
- RGB findings cannot be used as evidence of hyperspectral
  model performance.
- Model training and performance evaluation remain pending.
""")

st.warning(
    "Dataset comparison is based on currently documented "
    "investigation evidence. It does not establish which "
    "modality performs better for disease detection."
)

st.caption("TerraSpectra | Dataset Comparison | 2026")
