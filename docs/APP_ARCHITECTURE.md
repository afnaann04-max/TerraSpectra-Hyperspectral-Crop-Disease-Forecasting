
# TerraSpectra – Application Architecture

## 1. Project Overview

TerraSpectra is a research-oriented web application for presenting crop disease dataset investigations, hyperspectral metadata information, research methodology and documented findings.

The application is developed using Python and Streamlit.

The current version focuses on research documentation and dataset comparison. It does not provide validated disease prediction or forecasting.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application programming |
| Streamlit | Web application framework |
| Pandas | Tabular data handling |
| NumPy | Numerical operations |
| Plotly | Planned interactive visualizations |
| Pillow | Image handling |
| Git and GitHub | Version control |
| Streamlit Community Cloud | Application hosting and deployment |

## 3. Application Architecture

The application follows a lightweight, multi-page architecture.

### Main Components

- `app.py`: Home page and application entry point.
- `pages/`: Individual application pages.
- `components/sidebar.py`: Shared navigation component.
- `.streamlit/config.toml`: Application theme and interface configuration.
- `requirements.txt`: Python dependencies.
- `assets/`: Directory reserved for application assets.

## 4. Application Pages

| Page | File | Purpose |
|---|---|---|
| Home | `app.py` | Project introduction and overview |
| Dataset Information | `2_Dataset_Information.py` | RGB, VNIR and SWIR information |
| Dataset Comparison | `3_Dataset_Comparison.py` | Comparison of dataset characteristics |
| Investigation Findings | `4_Investigation_Findings.py` | Documented verification findings |
| Methodology | `5_Methodology.py` | Proposed research and evaluation workflow |
| Limitations & References | `6_Limitations_and_References.py` | Research limitations and sources |

## 5. Dataset Architecture

The application presents three separate data modalities.

### RGB Imaging

- NWRD – Wheat Rust
- CCMT – Tomato
- Rice Sheath Blight

### VNIR Hyperspectral

- Crop: Durum wheat
- Disease: Septoria tritici blotch
- Metadata: `VNIR_data.csv`

### SWIR Hyperspectral

- Crop: Durum wheat
- Disease: Septoria tritici blotch
- Metadata: `SWIR_data.csv`

RGB, VNIR and SWIR are maintained as separate research categories. Multimodal fusion is not currently implemented.

## 6. Navigation Architecture

A reusable sidebar component provides navigation across all six pages.

The component is implemented in:

`components/sidebar.py`

The `render_sidebar()` function provides:

- TerraSpectra branding
- Navigation links
- Active page indication
- Consistent sidebar styling

Streamlit's automatic sidebar navigation is disabled through application configuration.

## 7. User Interface Design

The application uses a dark-green and white research dashboard theme.

Main design elements:

- Deep-green sidebar
- Green gradient home banner
- White content cards
- Light neutral background
- Green headings and highlights
- Responsive Streamlit layout

Theme configuration is maintained in `.streamlit/config.toml`.

## 8. Data Handling and Visualization

Pandas and NumPy are included for data processing.

Plotly is included for future interactive visualizations.

Pillow is included for image handling.

At the current stage, the application primarily presents documented findings and dataset summaries. Raw hyperspectral visualization has not yet been implemented.


## 9. Deployment Architecture

**Deployment platform:** Streamlit Community Cloud.

**Deployment status:** Successfully deployed and publicly accessible.

### Deployment Configuration

- Source repository: TerraSpectra-Hyperspectral-Crop-Disease-Forecasting
- GitHub account: afnaann04-max
- Deployment branch: Afnan
- Application entry point: `app.py`
- Python version: 3.13
- Dependencies: Defined in `requirements.txt`
- Theme configuration: `.streamlit/config.toml`

### Live Application

https://terraspectra-hyperspectral-crop-disease-forecasting-gtprjxgurk.streamlit.app/

The deployed application was opened and manually checked. All six application pages were accessible and displayed correctly.

## 10. Current Implementation Status

| Component | Status |
|---|---|
| Streamlit environment | Implemented |
| Home page | Implemented |
| Dataset Information | Implemented |
| Dataset Comparison | Implemented |
| Investigation Findings | Implemented |
| Methodology | Implemented |
| Limitations & References | Implemented |
| Shared navigation | Implemented |
| Theme configuration | Implemented |
| Scientific visualizations | Pending review |
| Architecture documentation | Completed |
| Manual application testing | Passed |
| Automated application testing | Not implemented |
| Deployment | Successfully deployed |

## 11. Research and Technical Limitations

- Raw VNIR and SWIR measurements have not been verified in the inspected repository.
- Metadata-to-file mapping remains pending.
- Model training and evaluation are not completed.
- Disease forecasting capabilities are not implemented.
- Visualization claims must be supported by verified source data.

## 12. Conclusion

The initial TerraSpectra application provides a structured interface for presenting dataset investigation findings, experimental metadata, research methodology and scientific limitations.

Further development will focus on scientific visualization, additional data verification, model development, and future research validation. The initial web application is deployed on Streamlit Community Cloud and publicly accessible.
