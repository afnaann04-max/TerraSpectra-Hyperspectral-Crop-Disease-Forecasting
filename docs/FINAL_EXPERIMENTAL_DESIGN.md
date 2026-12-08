# TerraSpectra — Final Experimental Design

**Prepared:** 3 December 2026
**Last revised:** 7 December 2026
**Status:** Recommended staged design; not evidence that experiments have been completed.
**Related document:** `docs/CONSOLIDATED_DATASET_SUITABILITY_COMPARISON.md`

## 1. Purpose and scope

This document defines a conservative experimental plan based on the available VNIR and SWIR investigations and three separately investigated RGB candidate datasets. RGB evidence includes Fahma's source-level investigation and Afnan's subsequent archive-level verification. Archive-level findings are attributed to Afnan and are not presented as Fahma's independent archive inspection.

The RGB candidates represent different crops and research tasks. They are not assumed to correspond to the Wheat Septoria hyperspectral samples.

### Current project phase

The immediate phase is:
1. dataset/source and metadata verification;
2. annotation and data-quality audit;
3. modality-specific descriptive EDA;
4. scientific limitations and application documentation.

Classification is conditional on passing the readiness gates below. Forecasting, early-detection performance claims, and multimodal fusion are not approved in the current evidence state.

## 2. Research questions

### Current questions
- What data, metadata, labels, and annotations are actually available in each modality?
- What quality, completeness, acquisition, and calibration limitations affect analysis?
- What descriptive differences are visible in the available measurements, without claiming predictive validity?

### Conditional future question
- Can a model distinguish pre-defined healthy and infected biological units on independent groups, using a defensible split and evaluation?

### Not yet an experimental question
- Can the project forecast future disease progression or combine VNIR/SWIR/RGB to improve prediction? These require temporal identity/future outcome or verified paired modalities, respectively.

## 3. Dataset and modality plan

### 3.1 VNIR
Use Hiba's VNIR progress report on the Hiba branch (`docs/VNIR_PROGRESS_REPORT_2026-11-25.md`) as the current exploratory report. The report describes 216 spectral bands and 272,912 annotated pixel observations. Preserve raw-intensity terminology unless calibration evidence establishes reflectance.

Do not treat pixels as independent biological samples. Confirm the plant/pot/leaf/acquisition hierarchy and label mapping before any inferential or predictive experiment.

The four inspected scans map as follows: 01_D — infected, EPO_68, pot 1; 04_D — non-infected, EPO_68, pot 4; 07_D — infected, EPO_67, pot 7; and 10_D — non-infected, EPO_67, pot 10. Treatment is confounded with scan identity in this subset, and complete longitudinal tracking across pots, leaves, and dates remains unresolved.

The report records 7,559 baseline missing values and 8,282 NaN values in the corrected NPZ, including 723 corresponding to raw ignore value 4095. Corrected-NPZ processing provenance is incomplete. These values require documented handling before any future experiment.

### 3.2 SWIR
Use the investigation in `docs/SWIR_DATASET_ACCESS_INVESTIGATION_2026-11-26.md`. The inspected archive contains 279 unique leaf metadata identifiers and 259 coordinate CSV files. Filename-level reconciliation matched all 259 coordinate CSV identifiers to metadata records. Twenty metadata identifiers have no corresponding coordinate CSV in the inspected archive; no extra or duplicate coordinate identifiers were found. This is an annotation-file gap and does not establish that 20 scans or leaves are missing.

The 20 metadata identifiers without coordinate CSVs are: 04_D_leaf2, 04_G_leaf3, 10_D_leaf1, 13_D_leaf2, 13_D_leaf3, 21_G_leaf3, 24_D_leaf3, 25_G_leaf2, 26_D_leaf3, 27_D_leaf1, 28_G_leaf2, 32_D_leaf3, 32_G_leaf2, 32_G_leaf3, 33_D_leaf1, 35_D_leaf2, 45_D_leaf2, 46_G_leaf2, 47_D_leaf2, 47_G_leaf1

The 96 inspected scan IDs matched 96 pot-side metadata groups. This correspondence does not establish 96 independent biological units or complete leaf-level tracking. Biological grouping and the relationship between scans, pot-sides, leaves, and observation dates remain unresolved.

Dimensional checks support an inferred coordinate order of column 1 = line/vertical and column 2 = sample/horizontal: this interpretation produces zero out-of-bounds coordinates across all 259 CSV files, whereas the reverse interpretation produces 37 out-of-bounds rows in `24_G_leaf3`. The official CSV column meanings and order remain unconfirmed. No CSV values were modified.

A folder-placement anomaly affects scan `18_D`: its raw `.hyspex`, header `.hdr`, and JPG files are located under `18_G`, while the three `18_D` leaf-coordinate CSV files are located under `18_D`. The reason for this discrepancy remains unresolved.

The publication describes reflectance calculation using dark and Spectralon SRS99 white reference measurements. The inspected archived `.hyspex` files were described as dark-current-corrected intensity. `CalibAvailable=1` and 200 background frames do not establish that the required reference measurements and calibration procedure are available and linked to the archived scans. Reflectance status and calibration provenance therefore remain unresolved.

Permitted now: read-only metadata/annotation validation and carefully labeled descriptive EDA of archived dark-current-corrected intensity values, without treating them as verified reflectance.

Not permitted by this design until evidence is resolved: reflectance claims or transformation, approved preprocessing or feature extraction, model training, or forecasting.

### 3.3 RGB

Three RGB candidates have now been investigated separately. Refer to `docs/CONSOLIDATED_DATASET_SUITABILITY_COMPARISON.md` for the detailed evidence and limitations. Afnan's archive-level verification findings are attributed to Afnan.

**CCMT Tomato — five-class classification candidate**
- Source: Mendeley Data, DOI `10.17632/bwh3zbpkpv.1`.
- The archive investigation reports 5,805 raw and 27,168 augmented Tomato entries across five classes.
- Exact Train-Test content overlap, cross-class label conflicts, and incomplete raw-to-augmented lineage were identified.
- Reliable plant/leaf biological identifiers have not been established. The supplied Test split is not approved for independent evaluation.
- Publication and archive counts differ; the discrepancy remains unresolved.

**Rice Sheath Blight — six-stage severity classification candidate**
- Source: Mendeley Data, DOI `10.17632/489spnkhp5.1`.
- The investigation reports 1,609 images across six severity stages.
- Exact duplicate groups and visually confirmed cross-stage duplicate pairs with conflicting stage labels were identified.
- Biological independence and the complete severity-label standard remain unresolved.

**NWRD Wheat Rust — image segmentation candidate**
- Source: Zenodo, DOI `10.5281/zenodo.21672928`.
- The investigation reports 100 RGB images and 100 corresponding masks.
- One image-mask dimension mismatch and a duplicate RGB image pair with differing masks were identified.
- Mask semantic mapping, biological independence, and dataset redistribution rights remain unresolved.

These are conditional exploratory candidates, not approved validated independent experiments. Their tasks must remain separate from the primary Wheat Septoria hyperspectral investigation. Apply dataset-specific evidence and readiness checks before any experiment.
### 3.4 Modality separation
Treat VNIR and SWIR as separate modalities and analyze them independently. Do not merge their tables or assume one-to-one leaf/sample correspondence. Keep the three RGB candidates as separate exploratory tasks with dataset-specific readiness gates; do not combine them with each other or imply correspondence with the Wheat Septoria hyperspectral samples. Any future multimodal fusion must use verified paired biological units and group splits that keep all modalities from a unit in the same partition.

## 4. Stage 0 — Evidence and data-readiness audit

Before analysis, create or update a machine-readable audit table with one row per dataset/modality and fields:
- source URL/DOI and license evidence;
- downloaded version, archive/file checksum where applicable;
- crop, disease, genotype, treatment, label definition;
- biological unit and group identifiers;
- observation/acquisition date and time point;
- modality, sensor, spectral range/band count or RGB channels;
- calibration/reference provenance;
- image/annotation availability and missingness;
- quality/confidence flags;
- permitted analysis and unresolved issues.

Reconcile published dataset counts with local files. Clearly distinguish published totals, local archive totals, annotation counts, scans, leaves, pots, and independent biological units. Never equate these quantities without evidence.

### Gate 0
Proceed to descriptive analysis only when source, files, labels, and units are sufficiently understood to describe the data correctly. If any element remains unresolved, document it and restrict the analysis accordingly.

## 5. Stage 1 — Descriptive EDA and quality analysis

Conduct separate EDA for each modality.

### 5.1 Metadata and label summaries
- counts by treatment/label, genotype, date, pot/side/leaf, and confidence;
- missing, blank, NA, invalid, or duplicated records;
- distribution of observations per biological group;
- available dates and repeated-measure structure;
- annotation availability and missing annotation identifiers.

Report the denominator and unit for every count.

### 5.2 VNIR descriptive analysis
- verify array/table shape and band metadata;
- summarize band-wise distributions and missing/invalid values;
- plot selected raw-intensity profiles with sample/group identifiers;
- describe correlation/redundancy as exploratory;
- document that pixel-level rows are nested and not independent.

Do not call intensity values reflectance or report standard reflectance indices unless calibration and wavelength provenance support them.

### 5.3 SWIR descriptive analysis
- verify scan/header dimensions and wavelength arrays;
- summarize archived dark-current-corrected intensity with explicit wording;
- inspect metadata-to-scan and metadata-to-coordinate mappings;
- report the 20 metadata identifiers without coordinate CSVs using the reconciled identifier list;
- report the `18_D` placement anomaly and annotation alignment as unresolved;
- do not infer missing scans from missing coordinate CSVs.

Do not reconstruct reflectance from the publication equation unless the correct dark and white reference measurements are available, linked to the scans, and the procedure is reviewed and approved.

### 5.4 EDA outputs
Recommended outputs:
- reproducible summary tables;
- data-quality/missingness report;
- modality-specific plots;
- dataset limitations and decision log;
- scripts/notebooks with read-only input handling.

EDA is descriptive. Do not select features based on test data or describe observed group differences as validated disease biomarkers.

## 6. Stage 2 — Conditional classification protocol

Classification may begin only after Gate 1 is approved.

### Gate 1: classification readiness
Confirm and document:
1. independent biological experimental unit;
2. group identifiers linking repeated scans, leaves, pixels, patches, and modalities;
3. label validity and confidence policy;
4. class counts at the independent-unit level;
5. acquisition date and intended prediction time;
6. calibration/provenance and preprocessing decision;
7. enough independent groups for meaningful train/validation/test partitions;
8. a pre-specified primary metric and baseline.

If these cannot be established, do not train or report performance.

### 6.1 Target and observation unit
Primary candidate target: healthy/non-infected versus infected, only if metadata and scientific review confirm that labels are suitable.

Use one row per justified independent unit for a tabular experiment, or a group of observations linked to that unit. If pixel/patch data are used, aggregate or model them with a design that prevents pixels/patches from crossing partitions. The biological unit—not the number of pixels—determines independent sample size.

### 6.2 Group-aware splitting
- Define grouping before splitting (e.g., plant/pot/leaf, as supported by metadata).
- Keep all repeated observations from a group in one partition.
- Prefer a group-aware train/validation/test design; use `GroupShuffleSplit`, `GroupKFold`, or `StratifiedGroupKFold` only when their assumptions and class/group counts fit.
- A 70/15/15 train/validation/test allocation is a proposed starting point only. Apply it at the justified independent biological-group level, if the available group counts and class distribution support it; do not force this ratio when they do not.
- If dates are part of the task, use a time-aware holdout in addition to biological grouping.
- Record group IDs and split assignments.
- If too few independent groups exist, report that reliable independent evaluation is not possible.

Never split random pixels, patches, or scans from the same biological unit across train and test.

### 6.3 Preprocessing and leakage prevention
1. Split groups before fitting learned preprocessing.
2. Fit scaling, imputation, feature selection, dimensionality reduction, and other learned transformations on training data only.
3. Apply fitted transformations unchanged to validation/test data.
4. Use a pipeline where practical.
5. Tune model parameters using training/validation data only.
6. Evaluate the selected model once on the untouched independent test set.

Any calibration correction must be a scientifically documented instrument/data procedure, not a statistical transformation fitted using test labels.

### 6.4 Baselines and candidate models
Start with a simple, interpretable baseline and only then compare more complex models.

Potential candidates, subject to data readiness:
- majority-class baseline;
- logistic regression or a simple linear classifier;
- Random Forest;
- SVM.

3D-CNN or Vision Transformer should be considered only if the independent sample size, spatial/spectral structure, compute, and timeline justify them. Model complexity is not itself a project achievement.

Do not claim that any model was trained or selected until actual experiment outputs exist.

### 6.5 Metrics
Report:
- balanced accuracy;
- per-class precision and recall;
- macro F1 (and class-wise F1 where useful);
- confusion matrix;
- ROC-AUC or PR-AUC only where valid for the class structure and test size;
- uncertainty intervals or group-level variability where feasible.

Do not rely on accuracy alone. Include class prevalence and the independent-unit denominator.

### 6.6 RGB-specific readiness requirements

The classification protocol described in this section applies primarily to the wheat hyperspectral dataset. The RGB datasets must be assessed independently and must not inherit the wheat dataset's readiness status or experimental assumptions.

- CCMT: Resolve exact duplicate overlap, cross-class label conflicts, incomplete raw-to-augmented lineage, and the absence of verified biological identifiers before considering an independent classification experiment.
- Rice Sheath Blight: Resolve duplicate-group handling, cross-stage label inconsistencies, severity-label interpretation, and the absence of verified biological identifiers before considering classification.
- NWRD: Resolve mask class mapping, annotation validity, image-mask consistency, duplicate handling, and biological independence before considering segmentation. If these conditions are met, evaluate segmentation using suitable metrics such as Intersection over Union (IoU) and Dice score.

Each RGB experiment requires its own documented target, independent grouping strategy, data split, and evaluation protocol. No RGB model training or validated performance claim is approved at this stage.

## 7. Stage 3 — Early detection and forecasting (future work)

This stage is not approved until longitudinal evidence and the future target are defined.

Specify:
- biological unit tracked across dates;
- prediction origin and horizon;
- outcome measured at a future date;
- early-stage criterion or symptom reference;
- time-ordered train/validation/test periods;
- biological groups held out to prevent repeated-measure leakage;
- baseline such as persistence or prevalence-based prediction;
- metrics appropriate to the future outcome.

A collection of multiple dates is not automatically a forecasting dataset. Do not use future observations from the same unit in training when evaluating an earlier prediction origin. Do not claim early detection without a pre-defined early time point and independent evidence.

## 8. Stage 4 — Multimodal fusion (future work)

Fusion requires:
- verified VNIR/SWIR/RGB source and label compatibility;
- paired sample or biological-unit correspondence;
- compatible acquisition timing;
- documented modality-specific calibration/preprocessing;
- missing-modality policy;
- a group split shared across all paired modalities;
- comparison against separate single-modality baselines.

If correspondence is absent, report separate modality results; do not concatenate unrelated samples or match by approximate filename/date alone.

## 9. Dashboard / application design

The initial dashboard should be a transparent dataset explorer:
- project/data readiness status;
- source and license references;
- counts with explicit units;
- metadata and annotation completeness;
- modality-specific quality summaries;
- VNIR raw-intensity and SWIR dark-current-corrected-intensity visualizations;
- wavelength/band information and provenance warnings;
- limitations and unresolved decisions.

If RGB candidates are included for exploratory display after project approval, give each dataset a separate section:
- CCMT Tomato: five-class dataset description, source, counts, duplicate/label warnings, and split limitations;
- Rice Sheath Blight: six-stage dataset description, source, counts, duplicate/label warnings, and biological-independence limitations;
- NWRD Wheat Rust: segmentation dataset description, source, image/mask counts, mask and annotation warnings, and license limitations.

Do not combine these RGB datasets, imply correspondence with VNIR/SWIR samples, or present their results as validated Wheat Septoria performance.

Prediction interface:
- keep disabled or clearly labeled "planned / not validated" until a model passes Gate 1 and independent evaluation;
- show model version, training data scope, target, evaluation results, and limitations if later enabled;
- do not label outputs as diagnosis or forecasting without validated evidence.

Afnan should confirm the latest application changes, implemented pages and features, test results, deployment status, and relevant commit or diff. The updated application should then be reviewed against this scientific scope.

## 10. Implementation and reproducibility

- Keep raw datasets immutable; perform analysis on derived outputs.
- Record source version, file checksum, code version, environment, random seed, and split assignments.
- Keep exploratory outputs separate from approved experiment outputs.
- Add tests for data validation, group splitting, metric calculation, and prediction input/output contracts.
- Use existing tested utilities as implementation groundwork, but do not treat passing unit tests as scientific validation.
- Record decisions and approvals in the tracker.
- Do not overwrite another team member's report; submit suggested corrections for their review.

## 11. Decision gates and deliverables

| Gate | Required evidence | Deliverable / decision |
|---|---|---|
| 0 — Dataset readiness | Source, labels, file/annotation mapping, units, provenance | Dataset audit; descriptive EDA allowed within limitations |
| 1 — Classification readiness | Independent groups, valid target, adequate counts, split plan, preprocessing plan | Approved classification protocol or documented no-go |
| 2 — Model evaluation | Reproducible grouped experiment and untouched test results | Model comparison with metrics and limitations |
| 3 — Forecasting readiness | Longitudinal identity, future target/horizon, temporal holdout | Forecasting protocol or no-go |
| 4 — Fusion readiness | Paired samples, compatible labels/timing, shared groups | Fusion experiment or modality-specific analysis |
| 5 — Application readiness | Validated outputs, traceable model/version, appropriate UI warnings | Dashboard release review |

## 12. Current decisions (4 December 2026)

- **Proceed:** dataset suitability comparison, metadata/annotation audit, read-only quality checks, descriptive VNIR and SWIR EDA with accurate intensity terminology, documentation, dataset-explorer dashboard.
- **Conditional:** healthy/infected classification after Gate 1.
- **Not approved:** reflectance interpretation/transformation from unverified archive provenance; model training before independent-unit and split approval; forecasting/early-detection claims; multimodal fusion; deployment of unvalidated predictions.
- **RGB:** three separate conditional exploratory candidates have been investigated. CCMT Tomato and Rice Sheath Blight classification, and NWRD Wheat Rust segmentation, remain subject to their dataset-specific unresolved issues and readiness checks. None is approved as a validated independent experiment.
- **Final status:** this document is a proposed experimental design. It does not claim completed training, validated predictions, forecasting, or fusion.
