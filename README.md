# 🌿 TerraSpectra – Hyperspectral Crop Disease Forecasting

**A research-oriented Data Science and Machine Learning project for investigating crop disease datasets and exploring hyperspectral analysis approaches.**

## 1. Project Overview

TerraSpectra investigates the potential of RGB and hyperspectral imaging data for crop disease analysis and forecasting.

The project focuses on dataset investigation, data quality assessment, application development, and the preparation of suitable methodologies for future machine learning experiments.

The current application presents research findings and dataset information. Model training and validated disease forecasting are not yet implemented.

## 2. Project Objectives

- Investigate RGB and hyperspectral crop disease datasets.
- Examine dataset structure, labels, formats, and availability.
- Identify duplicate images, label conflicts, and potential data leakage.
- Assess dataset suitability for machine learning.
- Develop a web-based research and analytics application.
- Prepare methodologies for future model development and evaluation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Pillow | Image processing |
| Git & GitHub | Version control |

## 4. Datasets Under Investigation

### RGB Datasets

**NWRD – Wheat Rust**
- Investigated for image and mask structure.
- 100 RGB images and 100 corresponding mask files inspected.
- One image-mask dimension mismatch identified.
- Duplicate image content with different masks requires consideration.

**CCMT – Tomato**
- Five reported disease/health classes.
- 5,805 raw images and 27,168 augmented Train/Test entries in the inspected archive.
- Exact duplicate content and cross-class label conflicts identified.
- Supplied Test data has substantial overlap with Train data.

**Rice Sheath Blight**
- 1,609 original JPG images reported.
- Six severity folders reported.
- Duplicate images and unresolved severity-label mapping require further verification.

### Hyperspectral Dataset

**Wheat Septoria Hyperspectral Dataset**
- VNIR and SWIR data are investigated separately.
- Metadata describes durum wheat genotypes EPO_67 and EPO_68.
- Includes inoculated and non-inoculated experimental conditions.
- Observation period is approximately -1 to 20 days post-inoculation.
- Raw measurement data and metadata-to-sample mapping require further verification.

## 5. Application Features

The Streamlit application currently includes:

1. **Home** – Project introduction and research overview.
2. **Dataset Information** – Information about RGB, VNIR, and SWIR datasets.
3. **Dataset Comparison** – Comparison of dataset characteristics and investigation status.
4. **Investigation Findings** – Summary of dataset verification and quality findings.
5. **Methodology** – Proposed research workflow and model evaluation approach.
6. **Limitations & References** – Research limitations and supporting references.

## 6. Project Structure

```text
TerraSpectra-Hyperspectral-Crop-Disease-Forecasting/
│
├── app.py
├── requirements.txt
├── README.md
│
├── components/
│   └── sidebar.py
│
├── pages/
│   ├── 2_Dataset_Information.py
│   ├── 3_Dataset_Comparison.py
│   ├── 4_Investigation_Findings.py
│   ├── 5_Methodology.py
│   └── 6_Limitations_and_References.py
│
├── docs/
│   ├── APP_ARCHITECTURE.md
│   ├── HYPERSPECTRAL_METADATA_ANALYSIS.md
│   ├── MODEL_EVALUATION_PLAN.md
│   ├── RGB_DATASET_SUITABILITY_ASSESSMENT.md
│   └── ...
│
├── research/
│   └── RGB/
│
├── reports/
│
├── scripts/
│
└── .streamlit/
    └── config.toml
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/afnaann04-max/TerraSpectra-Hyperspectral-Crop-Disease-Forecasting.git
```

### Step 2: Navigate to the project

```bash
cd TerraSpectra-Hyperspectral-Crop-Disease-Forecasting
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 8. Research Methodology

The project follows these main stages:

1. Dataset source investigation.
2. Dataset structure and inventory verification.
3. Data quality and label consistency assessment.
4. Duplicate and data leakage investigation.
5. Dataset suitability assessment.
6. Application development and research visualization.
7. Future model development and evaluation, subject to data readiness.

Proposed machine learning approaches and evaluation metrics are documented in `docs/MODEL_EVALUATION_PLAN.md`. They are research plans, not completed experiments.

## 9. Current Project Status

| Component | Status |
|---|---|
| RGB dataset investigation | Completed |
| Hyperspectral metadata investigation | Initial analysis documented |
| Dataset suitability assessment | Documented |
| Streamlit application | Initial version implemented |
| Application architecture documentation | Created |
| Model training | Not started |
| Prediction and forecasting validation | Not completed |
| Deployment | Successfully deployed on Streamlit Community Cloud |
## Live Application

**TerraSpectra Web Application:**

https://terraspectra-hyperspectral-crop-disease-forecasting-gtprjxgurk.streamlit.app/

## 10. Important Limitations

- The RGB datasets are not substitutes for hyperspectral measurements.
- VNIR and SWIR must remain separate unless sample correspondence is verified.
- Some dataset labels and sample-level relationships remain unresolved.
- Data leakage and duplicate-content issues affect the interpretation of some RGB datasets.
- No validated disease prediction or forecasting model is currently available.

## 11. Documentation

Detailed research records, verification reports, methodology, and architecture documentation are available in the `docs/` directory.

## 12. Project Information

**Project:** TerraSpectra – Hyperspectral Crop Disease Forecasting

**Domain:** Data Science and Machine Learning

**Application:** Streamlit

**Repository:** [GitHub – TerraSpectra](https://github.com/afnaann04-max/TerraSpectra-Hyperspectral-Crop-Disease-Forecasting)

---

*TerraSpectra is an ongoing research and development project. All findings and implementation status should be interpreted according to the documented verification evidence.*