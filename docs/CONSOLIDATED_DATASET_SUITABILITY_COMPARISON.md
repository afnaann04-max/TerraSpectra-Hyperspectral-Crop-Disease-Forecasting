# TerraSpectra — Consolidated Dataset Suitability Comparison

**Prepared:** 2 December 2026
**Last revised:** 8 December 2026
**Purpose:** Consolidate available VNIR, SWIR, and RGB evidence and recommend a scientifically defensible project scope.  
**Status:** Evidence review and recommendation; not a record of completed model experiments.

## 1. Executive summary

The Wheat Septoria hyperspectral dataset is the project's documented primary candidate. The current evidence supports continued dataset-level investigation and descriptive exploratory data analysis (EDA), but does not yet support claims of validated early disease detection, disease forecasting, multimodal fusion, or a completed disease classifier.

VNIR and SWIR should be assessed independently first. They cover different wavelength regions and have different acquisition, annotation, and calibration concerns. RGB suitability has been investigated separately for three candidate datasets. Fahma's preliminary source-based review is distinct from Afnan's archive-level assessment dated 27–29 November 2026. Afnan's assessment reports substantial exact Train–Test content overlap and cross-class label conflicts in CCMT; exact duplicate groups, including two visually confirmed cross-stage conflicts, in Rice Sheath Blight; and mask, dimension, duplicate-annotation, biological-independence and asset-rights issues in NWRD. These findings support conditional exploratory use only. The supplied CCMT Test partition is unsuitable for independent evaluation, and biological independence has not been established for any of the three datasets. Afnan's archive-level findings are attributed to Afnan's assessment and are not represented as Fahma's local archive inspections.

**Recommended immediate scope:** dataset suitability assessment, metadata/annotation reconciliation, quality checks, and clearly labeled descriptive analysis. Classification is a conditional next phase. Forecasting and fusion remain unapproved.

## 2. Evidence status terminology

- **Verified in inspected project evidence:** directly checked in the local report, metadata, archive inventory, or code inventory described here.
- **Reported:** stated in a project report or dataset publication, but not independently re-established in this review.
- **Inferred:** a cautious interpretation of verified/reported facts.
- **Unresolved:** evidence is insufficient; do not present as fact.

## 3. Dataset-level comparison

| Dimension | VNIR | SWIR | RGB - CCMT Tomato | RGB - Rice Sheath Blight | RGB - NWRD Wheat Rust |
|---|---|---|---|---|---|
| Candidate source | Wheat Septoria dataset | Wheat Septoria dataset | Mendeley Data, DOI `10.17632/bwh3zbpkpv.1` | Mendeley Data, DOI `10.17632/489spnkhp5.1` | Zenodo, DOI `10.5281/zenodo.21672928` |
| Disease/crop | Durum wheat / Septoria tritici blotch, as reported | Durum wheat / Septoria tritici blotch, as reported | Tomato; five reported classes | Rice / sheath blight; six severity stages | Wheat / stripe rust segmentation |
| Local evidence | `[Hiba branch: VNIR progress report](https://github.com/afnaann04-max/TerraSpectra-Hyperspectral-Crop-Disease-Forecasting/blob/Hiba/docs/VNIR_PROGRESS_REPORT_2026-11-25.md)` | `docs/SWIR_DATASET_ACCESS_INVESTIGATION_2026-11-26.md` | Fahma's source investigation; Afnan's archive findings reviewed separately | Fahma's source investigation; Afnan's archive findings reviewed separately | Fahma's source investigation; Afnan's archive findings reviewed separately |
| Wavelength/acquisition | 216 spectral bands; raw intensity, not established reflectance | 256 bands, approximately 964.18-2494.39 nm; dark-current-corrected intensity, reflectance provenance unresolved | RGB images; acquisition and color-normalization details require further review | RGB field images; iPhone 6s reported; lighting and color consistency unresolved | High-resolution RGB field images; natural backgrounds and variable illumination reported |
| Annotation/sample structure | 1,024 spatial samples per line across 1,370 lines per inspected scan; 272,912 annotated pixel observations reported; pixel observations are not independent biological samples | 279 leaf metadata records; 259 leaf-coordinate CSVs; 20 annotation CSV IDs not found | 5,805 raw and 27,168 augmented Tomato entries in Afnan archive assessment; two cross-class exact-content conflict groups | 1,609 images; six severity stages; seven exact duplicate groups, including two visually confirmed cross-stage conflicts | 100 RGB images and 100 masks; one dimension mismatch; one exact duplicate RGB pair with different masks |
| Temporal evidence | Four inspected scans map to four pots; complete longitudinal tracking across pots, leaves, and dates has not been verified; future-holdout design not established | Publication reports 18 dates; local `SWIR_data.csv` is aggregate collection metadata | No verified biological longitudinal structure | Filename patterns suggest repeated observation groups; biological identities unconfirmed | Temporal and biological grouping not verified |
| Calibration/quality | Not established as calibrated reflectance | Calibration/reference correspondence not verified in archive | 4,084 unique exact Train-Test shared contents (4,085 matching file pairs); label conflicts and separate dHash similarity concerns | Seven exact duplicate groups; two cross-stage pairs visually confirmed; correct severity labels unresolved | Binary values 0 and 255 verified; intended rust/non-rust classes documented, numeric mapping unresolved; one dimension mismatch and different masks for identical RGB images |
| Current suitability | Conditional descriptive analysis only; classification requires further validation | Conditional metadata/annotation review and descriptive intensity analysis; reflectance interpretation and training not approved | Conditional exploratory five-class classification; supplied Test partition unsuitable for independent evaluation | Conditional exploratory six-stage severity classification; duplicate-label conflicts and biological grouping unresolved | Conditional exploratory segmentation; annotation, biological-independence and asset-rights issues unresolved |
| Licence/reuse evidence | Dataset-specific licence and reuse terms were not assessed in this comparison | Dataset-specific licence and reuse terms were not assessed in this comparison | CC BY 4.0 reported in the source review; verify dataset-specific terms before reuse | Mendeley record and NLM catalogue list CC BY 4.0 | NLM catalogue lists CC BY 4.0; Zenodo rights information remains unreconciled; verify before redistribution or modification |
| Fusion suitability | Not approved | Not approved | Not approved | Not approved | Not approved |

## 4. VNIR findings

### 4.1 Evidence available

Hiba's VNIR progress report (2026-11-25) documents the following:
- Each inspected scan has 1,370 lines, 1,024 spatial samples per line, and 216 spectral bands. The four inspected scans cover ten leaves and 272,912 annotated pixel observations; these counts do not represent independent biological samples.
- Ten leaf annotation files were examined.
- The pixel-level table has 272,912 rows and 220 columns: 216 spectral-band columns plus four metadata columns.
- Band correlations and smoothing were explored.
- Savitzky–Golay smoothing was evaluated but not applied to the primary dataset.
- Feature/correlation results are exploratory and are not established as predictive of disease.

### 4.2 Limitations and unresolved issues

- Pixel observations are nested within leaves and possibly plants/acquisitions; they are not independent biological samples.
- The four inspected scan-to-pot mappings are: 01_D (infected, EPO_68, pot 1); 04_D (non-infected, EPO_68, pot 4); 07_D (infected, EPO_67, pot 7); and 10_D (non-infected, EPO_67, pot 10).
- In this four-scan subset, treatment is confounded with scan identity; the observations do not independently establish a disease-related spectral effect.
- Complete longitudinal tracking across pots, leaves, and observation dates has not been verified.
- The report records 7,559 missing values in the baseline data. The corrected NPZ contains 8,282 NaN values, including 723 corresponding to raw ignore value 4095. Corrected-NPZ processing provenance remains incomplete.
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
- 96 scan IDs matched 96 pot-side metadata groups. This is scan-to-pot-side correspondence, not evidence of 96 independent biological units or complete leaf-level tracking.
- Filename-level reconciliation of Data_description.csv against the inspected archive found 259 matching coordinate CSV identifiers out of 279 unique metadata identifiers. Twenty metadata identifiers have no corresponding coordinate CSV in the archive; no extra or duplicate coordinate identifiers were found.
- The 20 metadata identifiers without coordinate CSVs are: 04_D_leaf2, 04_G_leaf3, 10_D_leaf1, 13_D_leaf2, 13_D_leaf3, 21_G_leaf3, 24_D_leaf3, 25_G_leaf2, 26_D_leaf3, 27_D_leaf1, 28_G_leaf2, 32_D_leaf3, 32_G_leaf2, 32_G_leaf3, 33_D_leaf1, 35_D_leaf2, 45_D_leaf2, 46_G_leaf2, 47_D_leaf2, 47_G_leaf1
- A folder-placement anomaly affects scan `18_D`: its raw `.hyspex`, header `.hdr`, and JPG files are under `18_G`, while its three leaf-coordinate CSV files are under `18_D`. The reason remains unresolved.
- Dimensional checks support an inferred coordinate order of column 1 = line/vertical and column 2 = sample/horizontal. This interpretation produces zero out-of-bounds coordinates across all 259 CSV files, whereas the reverse interpretation produces 37 out-of-bounds rows in `24_G_leaf3`. The official CSV column meanings and order remain unconfirmed. No CSV values were modified.

### 5.2 Calibration and reflectance caution

The publication describes reflectance calculation using dark and Spectralon SRS99 white reference measurements. The downloaded `.hyspex` files examined in the investigation were described as dark-current-corrected intensity. Header values such as `CalibAvailable=1` and `Number of background=200` do not by themselves prove that the corresponding white/dark reference files and calibration operation are available and linked to these archived scans.

A filename search of the inspected archive did not locate members with calibration/reference-related terms. This does not rule out embedded, differently named, or external calibration records.

**Permitted wording:** “descriptive exploratory analysis of archived dark-current-corrected intensity values, without treating them as verified reflectance.”

### 5.3 Recommendation

Metadata and annotation review plus conditional descriptive intensity EDA may proceed. Do not perform or claim reflectance transformation, calibration, disease feature selection, preprocessing approval, model training, or forecasting until provenance, annotation completeness, biological grouping, and target are resolved.

The 20 metadata identifiers without corresponding coordinate CSVs represent an annotation-file gap in the inspected archive, not proof that the corresponding leaves or scans are missing. Do not substitute other leaf annotations.


## 6. RGB evidence and dataset suitability

### 6.1 Evidence sources and scope

RGB candidates investigated:
- CCMT Crop Pest and Disease Dataset — Mendeley Data, DOI `10.17632/bwh3zbpkpv.1`.
- Rice Sheath Blight Severity Dataset — Mendeley Data, DOI `10.17632/489spnkhp5.1`.
- NWRD Wheat Rust Disease Dataset — Zenodo, DOI `10.5281/zenodo.21672928`.

Evidence considered includes:
1. Fahma's independent source-based investigation in `docs/RGB_DATASET_INDEPENDENT_INVESTIGATION_FAHMA.md`.
2. Afnan's RGB Dataset Suitability Assessment dated 27-29 November 2026, together with its four supporting RGB verification reports, reviewed separately.

The later archive-level findings are attributed to Afnan's reports; they are not represented as independent local inspections performed by Fahma. Afnan's archive-level findings have been incorporated into this comparison. Her original assessment and four supporting RGB verification reports may still require separate integration into this repository.

These RGB datasets represent different crops, diseases, annotation structures, and research tasks. They are not interchangeable with the Wheat Septoria hyperspectral dataset.

### 6.2 CCMT — Crop Pest and Disease Dataset

**Source:** Mendeley Data, DOI `10.17632/bwh3zbpkpv.1`
**Publication:** DOI `10.1016/j.dib.2023.109306`
**Reported licence:** CC BY 4.0.

Fahma's initial source-based report describes the complete four-crop dataset as containing 24,881 raw images and 102,976 augmented images across 22 classes.

Afnan's subsequent investigation focuses on the Tomato subset:
- 5,805 raw Tomato entries in the inspected archive.
- 27,168 augmented entries: 21,723 Train and 5,445 Test.
- Five classes: Healthy, Leaf blight, Leaf curl, Septoria leaf spot, and Verticillium wilt.

The publication's Tomato counts differ from the inspected archive: 5,435 raw and 27,178 augmented images. This discrepancy remains unresolved.

**Integrity and leakage findings reported by Afnan:**
- 4,084 unique image contents were shared between Train and Test by exact SHA-256 hash.
- 4,084 Test entries had an exact Train content match; the number of matching file pairs was 4,085 because one shared hash had multiple Train files.
- 1,361 Test entries had no exact Train match.
- Two exact-content cross-class label-conflict groups were identified. Their correct labels remain unresolved.
- Raw-to-augmented exact lineage was partial: 4,771 raw entries had exact augmented matches, while 1,034 did not.
- Earlier dHash analysis: 361 of the 1,361 Test entries without exact Train matches had at least one Train candidate at Hamming distance <= 8. Six candidate pairs were visually inspected; five appeared to show the same photograph and one appeared different. This was a selected visual review, not a representative estimate of the overall duplicate rate.
- Separate supplementary dHash analysis using a different Pillow-based implementation identified 550 candidate Train-Test pairs at distance <= 8: 312 same-class and 238 cross-class pairs. Thirteen cross-class pairs had distance <= 3. Eight Test images had a nearest dHash distance of zero. These are similarity candidates, not confirmed exact duplicates.
- The two dHash analyses use different implementations and must remain separate. Their candidate counts must not be added to the exact SHA-256 duplicate counts or combined into a single duplicate-rate estimate.
- Reliable plant, leaf, or specimen identifiers were not established.

**Suitability:** Conditional candidate for exploratory five-class Tomato image classification. The supplied Test partition is unsuitable for independent evaluation because of exact Train-Test content overlap. A new content-grouped split may be investigated only after label conflicts and lineage issues are reviewed. Biological independence remains unresolved.

### 6.3 Rice Sheath Blight Severity Dataset

**Source:** Mendeley Data, DOI `10.17632/489spnkhp5.1`
**Reported licence:** CC BY 4.0.

The dataset contains 1,609 JPG images assigned to six severity stages. Its documentation describes field images, expert-reviewed severity labels, and severity criteria involving lesion extent, height progression, and symptom colour intensity.

**Verification findings reported by Afnan:**
- Image dimensions differ from the README description: 1,528 images are 4032 × 3024 and 81 are 3024 × 3024, while the README reports 3024 × 4032.
- Seven exact duplicate groups were identified by SHA-256.
- Five duplicate groups have the same stage label; two contain cross-stage duplicates.
- Two cross-stage duplicate pairs were visually confirmed as identical images, but their correct Stage-2 versus Stage-3 labels remain unresolved.
- Filename-based analysis identified 292 candidate image-number/location groups. Of these, 187 span multiple dates and 184 span multiple severity stages. These are candidate observation groups only; filename patterns do not establish confirmed plant, leaf, or specimen identities.
- No supplied independent train/test split or verified biological independent unit was established.

The documentation reports expert review, but this does not independently validate every image-stage assignment. The exact numerical severity standard and reproducibility of all stage boundaries remain unresolved.

**Suitability:** Conditional candidate for exploratory six-stage severity classification. Exact duplicates must be grouped or excluded, cross-stage label conflicts require review, and biological grouping must be established before independent evaluation.

### 6.4 NWRD — NUST Wheat Rust Disease Dataset

**Source:** Zenodo, DOI `10.5281/zenodo.21672928`
**Publication:** DOI `10.3390/s23156942`.

The dataset contains 100 RGB field images and 100 corresponding PNG masks and is intended for semantic segmentation of wheat rust-affected regions.

**Verification findings reported by Afnan:**
- All 100 RGB images have filename-stem mask counterparts.
- One RGB-mask pair has mismatched dimensions: `train/images/101.jpg` is 3612 × 3456, while its mask is 3593 × 3435.
- All 100 masks are grayscale and contain only pixel values 0 and 255. Every mask contains non-zero white foreground pixels; the measured white-pixel coverage ranges from approximately 0.03125% to 2.98851%.
- The masks' intended rust/non-rust semantics are described in the publication and dataset documentation, but the numerical mapping of 0 and 255 to those classes is not explicitly established. Non-zero foreground pixels do not independently validate annotation correctness.
- The intended semantic meaning of the two pixel values is documented, but the exact 0/255 class mapping remains unresolved.
- One exact duplicate RGB pair exists in the training partition: `15.jpg` and `32.jpg`. Their masks differ, and the validity of those annotations remains unresolved.
- No exact RGB duplicate was identified across Train and Test. This does not establish biological independence.
- No verified plant or specimen identifiers were established.
- Licence evidence conflicts: the NLM catalogue lists CC BY 4.0, while the Zenodo record does not clearly establish the same licence for the archive. The GitHub code licence must not be assumed to cover dataset assets.

**Suitability:** Conditional candidate for exploratory wheat rust segmentation. Resolve the mask mapping, dimension mismatch, duplicate-image annotation discrepancy, biological independence, and dataset redistribution rights before final use.

### 6.5 Consolidated RGB recommendation

| Dataset | Potential research task | Current suitability |
|---|---|---|
| CCMT Tomato | Five-class RGB classification | Conditional exploratory candidate; supplied split rejected for independent evaluation |
| Rice Sheath Blight | Six-stage RGB severity classification | Conditional exploratory candidate; duplicate and label issues unresolved |
| NWRD Wheat Rust | RGB semantic segmentation | Conditional exploratory candidate; mask, duplicate, independence, and licence issues unresolved |

None of these RGB datasets is currently approved as a validated independent evaluation dataset.

Their results must not be combined with VNIR or SWIR results as though they share the same crop, disease, biological samples, labels, or acquisition conditions.

RGB may have a separate exploratory or demonstration role in TerraSpectra, subject to explicit project approval. It does not establish hyperspectral disease-detection performance or justify multimodal fusion.


## 7. Cross-modal fusion

Fusion is not approved at this stage. Matching crop/disease names or shared publication source is insufficient. Before fusion, establish:
1. same biological unit or documented paired specimen;
2. compatible disease labels and treatment definitions;
3. valid VNIR–SWIR–RGB correspondence at sample level;
4. acquisition time alignment appropriate to the task;
5. modality-specific calibration and preprocessing provenance;
6. missing-modality handling and independent group split that keeps all paired modalities together.

If these conditions cannot be met, conduct separate modality analyses and compare their limitations descriptively.

## 8. Classification and computer-vision suitability

The candidate datasets represent different prediction tasks and must not be combined into one classification experiment.

**Wheat Septoria - conditional binary classification**

A healthy-versus-infected experiment is a possible future task. It requires confirmation of independent biological units, treatment labels, observation dates, and calibration/provenance. The current VNIR and SWIR evidence does not establish a validated independent evaluation dataset.

**CCMT Tomato - conditional five-class classification**

The archive investigation reports five Tomato classes. Exact Train/Test content overlap and unresolved label conflicts make the supplied Test partition unsuitable for independent evaluation. Any future experiment requires label and duplicate review, lineage assessment, and a newly justified content-grouped split. Biological independence remains unresolved.

**Rice Sheath Blight - conditional six-stage severity classification**

The dataset provides six reported severity stages. Exact duplicate groups and visually confirmed cross-stage duplicate pairs require review before modelling. Biological independence and the reliability of individual severity assignments also require further verification.

**NWRD Wheat Rust - conditional image segmentation**

This dataset is intended for image segmentation using RGB images and masks, not the same classification task as the other candidates. Mask semantics, the image-mask dimension mismatch, duplicate-image annotation consistency, biological independence, and redistribution rights must be resolved before training.

For any future model experiment:
- define the biological independent unit where applicable;
- reconcile labels, confidence levels, and observation dates;
- establish independent group counts and class balance;
- define the prediction target and intended use;
- split by biological/acquisition/content group before learned preprocessing, as appropriate to the task;
- fit learned preprocessing only on training data;
- tune using training/validation data and evaluate once on a genuinely independent test set;
- report task-appropriate metrics, per-class results, confusion matrices where applicable, and uncertainty where feasible.

The existing group-aware split and evaluation utilities are technical groundwork, not evidence that a valid model has been trained. No RGB or wheat model-training experiment is approved by this comparison alone.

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

The project overview proposes an interactive dashboard. Afnan's application architecture documentation and seven application source files have been reviewed for this task. The review identified scientific-content corrections and scope restrictions, but did not establish that every proposed feature is implemented or working. The live Streamlit deployment has not yet been directly verified. Application implementation, testing, and deployment status require confirmation from Afnan.

Recommended initial dashboard:
- dataset/modality status and evidence labels;
- metadata counts with source and unit clearly stated;
- annotation availability and quality findings;
- descriptive band/intensity summaries;
- wavelength range and data-provenance warnings;
- separate VNIR and SWIR views;
- dataset limitations and unresolved issues.

If RGB datasets are subsequently approved for exploratory inclusion, present each dataset as a separate, clearly identified section with its own task, labels, evidence status, and limitations. Do not combine RGB results with wheat VNIR/SWIR analysis or imply sample-level correspondence.

Do not display disease prediction, forecasting, reflectance-derived outputs, or fused outputs as operational features until the relevant scientific methods and validation have been approved. Afnan should confirm the latest application changes, implemented pages and features, test results, deployment status, and relevant commit or code changes. The scientific review should be repeated against the updated application before final approval.

## 11. Documentation inconsistencies to resolve

1. `PROJECT_OVERVIEW.md` calls the dataset selected but still pending validation; keep this status explicit.
2. The overview's published counts (3,326 leaves, 1,175 VNIR and 1,175 SWIR images, 18 dates) must not be confused with locally inspected annotation counts.
3. Readiness checklist SWIR status should be reconciled with the completed SWIR investigation report.
4. RGB findings from Afnan's archive-level assessment have been incorporated into this comparison and are distinguished from Fahma's preliminary source review. Afnan's original assessment and supporting reports may still require separate integration into the Fahma branch, preserving their original source attribution.
5. Project title and objectives use forecasting language; ensure the project overview and objectives explicitly state that forecasting is not currently demonstrated.
6. Proposed models (Random Forest, SVM, 3D-CNN, Vision Transformer) are not completed experiments. Select models only after sample unit, data shape, sample size, labels, and compute suitability are established for each task.
7. Ensure the comparison, experimental design, checklist, dataset research, VNIR report, SWIR report, RGB reports, tracker, and application all use consistent "verified/reported/inferred/unresolved" terminology.

## 12. Final recommendation

**Current scope recommendation based on available evidence:** wheat Septoria dataset suitability and validation; modality-specific metadata and quality analysis; descriptive VNIR and SWIR EDA using accurate raw-intensity terminology; documentation and a transparent dataset-explorer dashboard.

**Conditional future scope - wheat:** grouped healthy/infected classification only after independent biological units, labels, class balance, and calibration/provenance are sufficiently established.

**Conditional future scope - separate RGB investigations:**
- CCMT Tomato: exploratory five-class classification after label, duplicate, lineage, and split review.
- Rice Sheath Blight: exploratory six-stage severity classification after duplicate, label, and biological-independence review.
- NWRD Wheat Rust: exploratory segmentation after mask, image-dimension, duplicate-annotation, biological-independence, and licence issues are resolved.

These RGB investigations are separate candidate tasks. They are not approved for model training, independent performance claims, or fusion with the wheat hyperspectral datasets.

**Not currently approved:** disease forecasting, early-detection performance claims, reflectance-based indices from unverified intensity data, cross-modal fusion, or deployment of model predictions.

This recommendation prioritizes reproducibility and scientific validity over adding unverified model complexity.
