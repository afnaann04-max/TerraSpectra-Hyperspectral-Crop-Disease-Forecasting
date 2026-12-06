
import streamlit as st
from components.sidebar import render_sidebar

st.set_page_config(
    page_title="TerraSpectra | Crop Disease Research",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f4f7f4;
}

[data-testid="stHeader"] {
    background-color: #123c2c;
}

[data-testid="stSidebar"] {
    background-color: #123c2c;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #123c2c, #246b4b);
    padding: 42px 38px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 10px;
}

.hero p {
    color: #e0eee5;
    font-size: 17px;
}

.section-title {
    color: #174b35;
    font-size: 25px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.dataset-card {
    background: white;
    border-left: 5px solid #28734d;
    border-radius: 12px;
    padding: 22px;
    min-height: 155px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05);
}

.dataset-card h3 {
    color: #174b35;
    margin-bottom: 10px;
}

.dataset-card p {
    color: #4c5d53;
    font-size: 15px;
}

.status-card {
    background: #e5efe8;
    border-radius: 12px;
    padding: 18px;
    color: #174b35;
}

.notice {
    background: #e5efe8;
    border-left: 5px solid #28734d;
    border-radius: 8px;
    padding: 18px;
    color: #174b35;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)


render_sidebar()

# Hero section
st.markdown("""
<div class="hero">
    <h1>🌿 TerraSpectra</h1>
    <p>Hyperspectral Crop Disease Forecasting</p>
    <p>
        Exploring crop disease-related spectral patterns
        through RGB imaging and hyperspectral research.
    </p>
</div>
""", unsafe_allow_html=True)


# Introduction
st.markdown(
    '<div class="section-title">About the Project</div>',
    unsafe_allow_html=True
)

st.write("""
TerraSpectra is a research project investigating imaging
and hyperspectral data for crop disease analysis.

The project explores different data modalities to understand
their characteristics, suitability and potential applications
in crop disease research.
""")


# Dataset cards
st.markdown(
    '<div class="section-title">Dataset Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="dataset-card">
        <h3>📷 RGB Imaging</h3>
        <p>
            Investigation of field images for crop disease
            classification and segmentation.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dataset-card">
        <h3>🔬 VNIR Data</h3>
        <p>
            Visible and Near-Infrared hyperspectral data
            investigation.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="dataset-card">
        <h3>🌈 SWIR Data</h3>
        <p>
            Short-Wave Infrared hyperspectral data
            investigation.
        </p>
    </div>
    """, unsafe_allow_html=True)


# Research workflow
st.markdown(
    '<div class="section-title">Research Workflow</div>',
    unsafe_allow_html=True
)

workflow = [
    "Dataset Investigation",
    "Metadata Analysis",
    "Data Validation",
    "Preprocessing",
    "Model Development",
    "Evaluation"
]

cols = st.columns(3)

for index, step in enumerate(workflow):
    with cols[index % 3]:
        st.markdown(
            f"**{index + 1}. {step}**"
        )


# Project status
st.markdown(
    '<div class="section-title">Current Project Status</div>',
    unsafe_allow_html=True
)

status_col1, status_col2 = st.columns(2)

with status_col1:
    st.markdown("""
    <div class="status-card">
        <h4>Research</h4>
        <p>Dataset investigation and documentation are ongoing; application validation and review are in progress.</p>
    </div>
    """, unsafe_allow_html=True)

with status_col2:
    st.markdown("""
    <div class="status-card">
        <h4>Application</h4>
        <p>
            Initial application development and deployment are completed.
            Scientific content integration is ongoing.
            Final testing and corrections are pending.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
# Scientific limitation notice
st.markdown("""
<div class="notice">
    <strong>Research Notice</strong><br><br>
    This application presents dataset investigation findings
    and proposed research methodologies. Model training,
    validated prediction results and disease forecasting
    capabilities are not yet available.
</div>
""", unsafe_allow_html=True)


st.markdown("---")
st.caption(
    "TerraSpectra | Hyperspectral Crop Disease Forecasting | 2026"
)
