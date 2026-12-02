# TerraSpectra — Consolidated Dataset Suitability Comparison

**Prepared:** 2 December 2026  
**Purpose:** Consolidate available VNIR, SWIR, and RGB evidence and recommend a scientifically defensible project scope.  
**Status:** Evidence review and recommendation; not a record of completed model experiments.

## 1. Executive summary

The Wheat Septoria hyperspectral dataset is the project's documented primary candidate. The current evidence supports continued dataset-level investigation and descriptive exploratory data analysis (EDA), but does not yet support claims of validated early disease detection, disease forecasting, multimodal fusion, or a completed disease classifier.

VNIR and SWIR should be assessed independently first. They cover different wavelength regions and have different acquisition, annotation, and calibration concerns. RGB suitability cannot be concluded because an RGB investigation report or source-level evidence was not located in the repository search performed for this review.

**Recommended immediate scope:** dataset suitability assessment, metadata/annotation reconciliation, quality checks, and clearly labeled descriptive analysis. Classification is a conditional next phase. Forecasting and fusion remain unapproved.

## 2. Evidence status terminology

- **Verified in inspected project evidence:** directly checked in the local report, metadata, archive inventory, or code inventory described here.
- **Reported:** stated in a project report or dataset publication, but not independently re-established in this review.
- **Inferred:** a cautious interpretation of verified/reported facts.
- **Unresolved:** evidence is insufficient; do not present as fact.

## 3. Dataset-level comparison

| Dimension | VNIR | SWIR | RGB |
|---|---|---|---|
| Candidate source | Wheat Septoria dataset | Wheat Septoria dataset | Candidate(s) listed in readiness checklist; exact selected source unresolved |
| Disease/crop | Durum wheat / Septoria tritici blotch, as reported | Durum wheat / Septoria tritici blotch, as reported | Not verified from source evidence |
| Local evidence | `docs/VNIR_FEATURE_EXTRACTION.md` | `docs/SWIR_DATASET_ACCESS_INVESTIGATION_2026-11-26.md` | No dedicated RGB suitability report located |
| Wavelength/acquisition | VNIR report describes 216 spectral bands; raw intensity, not established reflectance | Archive configuration reports 256 bands, approximately 964.18–2494.39 nm; dark-current-corrected intensity, reflectance provenance unresolved | RGB has three visible color channels; source, image count, labels, and acquisition conditions unresolved |
| Annotation/sample structure | Report describes 1,024 samples and 272,912 annotated pixel samples; pixel count is not biological sample count | 279 leaf metadata records; 259 leaf-coordinate CSVs in inspected archive; 20 annotation CSV IDs not found | Independent sample unit, labels, and image-to-plant links unresolved |
| Temporal evidence | Multiple scan/date references are reported; a validated future-holdout forecasting design has not been established | Publication reports 18 observation dates; local `SWIR_data.csv` is aggregate collection metadata, not a ready individual-leaf longitudinal table | Temporal structure not verified |
| Calibration | Not established as calibrated reflectance | Publication describes dark and Spectralon reference method; downloaded archive files inspected were described as dark-current-corrected intensity. Calibration/reference correspondence not verified in archive | Camera calibration/lighting/color normalization unknown |
| Current suitability | Conditional descriptive analysis only; classification requires further validation | Conditional metadata/annotation review and descriptive intensity analysis; reflectance interpretation and training not approved | Not assessable until source and evidence are supplied |
| Fusion suitability | Not approved | Not approved | Not approved |

## 4. VNIR findings

### 4.1 Evidence available

The VNIR feature-extraction report states:
- 1,024 samples and 272,912 annotated pixel samples were reported.
- Ten leaf annotation files were examined.
- The pixel-level table has 272,912 rows and 220 columns: 216 spectral-band columns plus four metadata columns.
- Band correlations and smoothing were explored.
- Savitzky–Golay smoothing was evaluated but not applied to the primary dataset.
- Feature/correlation results are exploratory and are not established as predictive of disease.

### 4.2 Limitations and unresolved issues

- Pixel observations are nested within leaves and possibly plants/acquisitions; they are not independent biological samples.
- The biological experimental unit and grouping hierarchy must be established before splitting or modeling.
- VNIR values are described as raw intensity; do not call them calibrated reflectance without provenance.
- Standard reflectance-based NDVI/NDRE claims are not justified by the current report.
- Class balance, independent group counts, and the relationship between labels and observation dates need confirmation.
- Exact annotation-mask alignment and biological correspondence with SWIR/RGB have not been established.

### 4.3 Recommendation

Allow read-only validation and descriptive band/intensity analysis with explicit raw-intensity terminology. Do not treat pixel-level correlation as evidence of disease prediction. Classification requires a defensible sample unit, label audit, group-aware validation, and a suitable independent test set.

## 5. SWIR findings

### 5.1 Evidence available

The SWIR investigation reports:
- Official dataset DOI: `10.57745/WVP0FJ`.
- Publication: Latchoumane et al. (2025), *Early detection of Zymoseptoria tritici infection on wheat leaves using hyperspectral imaging data*, Data in Brief 59, 111404, DOI `10.1016/j.dib.2025.111404`.
- `Data_description.csv`: 279 leaf metadata records; 48 pots; 96 pot-side groups; genotypes EPO_67/EPO_68; treatments Infected/Non-infected; confidence levels 1/2.
- Treatment counts reported in the investigation: 139 infected and 140 non-infected metadata leaves; confidence 1: 246; confidence 2: 33.
- `SWIR_data.csv` contains aggregate collection counts by pot/date/side; blanks and `NA` have different documented meanings.
- 96 scan IDs matched 96 pot-side metadata groups.
- 259 leaf-coordinate CSVs were found for 279 leaf metadata records; 20 expected coordinate CSVs were not found in the inspected archive.
- A folder-placement anomaly was found for scan `18_D`.
- Coordinate order was corrected according to the publication: column 1 is vertical/line and column 2 horizontal/sample. The earlier out-of-range finding was corrected; `24_G_leaf3` had zero out-of-range coordinates under the documented convention.

### 5.2 Calibration and reflectance caution

The publication describes reflectance calculation using dark and Spectralon SRS99 white reference measurements. The downloaded `.hyspex` files examined in the investigation were described as dark-current-corrected intensity. Header values such as `CalibAvailable=1` and `Number of background=200` do not by themselves prove that the corresponding white/dark reference files and calibration operation are available and linked to these archived scans.

A filename search of the inspected archive did not locate members with calibration/reference-related terms. This does not rule out embedded, differently named, or external calibration records.

**Permitted wording:** “descriptive exploratory analysis of archived dark-current-corrected intensity values, without treating them as verified reflectance.”

### 5.3 Recommendation

Metadata and annotation review plus conditional descriptive intensity EDA may proceed. Do not perform or claim reflectance transformation, calibration, disease feature selection, preprocessing approval, model training, or forecasting until provenance, annotation completeness, biological grouping, and target are resolved.

The 20 missing coordinate CSVs are missing annotations in the inspected archive, not proof that the corresponding scans are missing. Do not substitute other leaf annotations.

## 6. RGB evidence status

The readiness checklist names possible RGB candidates (including NWRD Wheat Rust, CCMT Tomato, and Rice Sheath Blight), but the reviewed evidence does not establish which RGB dataset was selected or whether any has been downloaded and validated.

Not verified:
- source and license for the selected RGB dataset;
- crop/disease alignment with the wheat Septoria target;
- sample count and label definition;
- independent plant/plot grouping;
- acquisition dates and temporal structure;
- image quality, class balance, and image-to-leaf/plant correspondence.

**Recommendation:** RGB is not currently eligible for consolidated quantitative comparison, fusion, or model training. Afnan should provide the selected source, report, and validation evidence. Until then, label RGB “candidate / evidence pending,” not “validated.”

## 7. Cross-modal fusion

Fusion is not approved at this stage. Matching crop/disease names or shared publication source is insufficient. Before fusion, establish:
1. same biological unit or documented paired specimen;
2. compatible disease labels and treatment definitions;
3. valid VNIR–SWIR–RGB correspondence at sample level;
4. acquisition time alignment appropriate to the task;
5. modality-specific calibration and preprocessing provenance;
6. missing-modality handling and independent group split that keeps all paired modalities together.

If these conditions cannot be met, conduct separate modality analyses and compare their limitations descriptively.

## 8. Classification suitability

A healthy-versus-infected classifier is a **conditional future experiment**, not an approved current result. Before training:
- define the biological independent unit (plant, pot, leaf, or other unit justified by the experimental design);
- reconcile treatment labels, confidence levels, and observation dates;
- establish independent group counts and class balance;
- define the prediction time point and intended use;
- split by biological/acquisition group before any learned preprocessing;
- fit learned preprocessing only on training data;
- tune only with training/validation data and evaluate once on an independent grouped test set;
- report balanced accuracy, per-class precision/recall, F1, confusion matrix, and uncertainty where feasible; avoid accuracy alone.

The existing group-aware split and evaluation utilities are technical groundwork, not evidence that a valid model has been trained.

## 9. Forecasting and early detection

The dataset publication reports observations across multiple dates, but that alone does not establish a forecasting task. Forecasting requires a defined future outcome and a split that evaluates later observations without leakage from the same plant/pot/leaf or acquisition group.

A valid future design must specify:
- prediction origin and forecast horizon;
- target outcome at a later time;
- longitudinal identity linking observations to the same biological unit;
- time-ordered train/validation/test partitions, with biological groups held out;
- sufficient independent units and dates;
- comparison against simple baselines.

“Early detection” also requires a pre-specified early time point or symptom stage and evidence that the model detects disease before the chosen reference condition. Until these requirements are met, describe early detection and forecasting as research motivation/future work, not demonstrated capability.

## 10. Application/dashboard recommendation

The project overview proposes an interactive dashboard. The code inventory reviewed for this task contained tested data/scientific utilities but did not locate application UI files in the searched formats. This does not rule out code in an unsearched location.

Recommended initial dashboard:
- dataset/modality status and evidence labels;
- metadata counts with source and unit clearly stated;
- annotation availability and quality findings;
- descriptive band/intensity summaries;
- wavelength range and data-provenance warnings;
- separate VNIR and SWIR views;
- dataset limitations and unresolved issues.

Do not display “disease prediction,” “forecast,” “reflectance,” or fused outputs as operational features until scientifically approved models and validation exist. Afnan should review the proposed dashboard against this scope and share the application/feature plan for direct review.

## 11. Documentation inconsistencies to resolve

1. `PROJECT_OVERVIEW.md` calls the dataset selected but still pending validation; keep this status explicit.
2. The overview's published counts (3,326 leaves, 1,175 VNIR and 1,175 SWIR images, 18 dates) must not be confused with locally inspected annotation counts.
3. Readiness checklist SWIR status should be reconciled with the completed SWIR investigation report.
4. RGB candidates in the checklist are not evidence of a selected or validated RGB dataset.
5. Project title and objectives use forecasting language; add a scope note that forecasting is not currently demonstrated.
6. Proposed models (Random Forest, SVM, 3D-CNN, Vision Transformer) are not completed experiments. Select models only after sample unit, data shape, sample size, and compute suitability are established.
7. Ensure the comparison, experimental design, checklist, dataset research, VNIR report, SWIR report, tracker, and application all use consistent “verified/reported/inferred/unresolved” terminology.

## 12. Final recommendation

**Current approved scope recommendation:** wheat Septoria dataset suitability and validation; modality-specific metadata/quality analysis; descriptive VNIR and SWIR EDA using accurate raw-intensity terminology; documentation and a transparent dataset-explorer dashboard.

**Conditional future scope:** grouped healthy/infected classification after independent biological units, labels, and calibration/provenance are confirmed.

**Not currently approved:** disease forecasting, early-detection performance claims, reflectance-based indices from unverified intensity data, cross-modal fusion, or deployment of model predictions.

This recommendation prioritizes reproducibility and scientific validity over adding unverified model complexity.
