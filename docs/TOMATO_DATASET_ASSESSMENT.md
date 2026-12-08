
# TerraSpectra – Tomato RGB Dataset Assessment

## 1. Dataset Overview

**Dataset Name:** Dataset for Crop Pest and Disease Detection  
**Source:** Mendeley Data  
**Published:** 27 April 2023  
**Version:** 1  
**DOI:** 10.17632/bwh3zbpkpv.1  
**License:** CC BY 4.0

This dataset contains RGB images collected from local farms in Ghana for crop pest and disease detection.

## 2. Dataset Composition

The dataset covers four crops:

- Cashew
- Cassava
- Maize
- Tomato

According to the dataset description:

| Dataset Type | Number of Images |
|---|---:|
| Raw images | 24,881 |
| Augmented images | 102,976 |
| Raw tomato images | 5,435 |
| Augmented tomato images | 27,178 |

The complete dataset download size is approximately 7.86 GB.

## 3. Tomato Disease Classes

The Tomato dataset contains five classes:

1. Healthy
2. Leaf blight
3. Leaf curl
4. Septoria leaf spot
5. Verticillium wilt

These classes can support a multi-class tomato disease classification task.

## 4. Folder Structure

The Mendeley repository displays two main folders:

- Raw Data
- CCMT Dataset-Augmented

The augmented Tomato folder contains:

- train_set
- test_set

The training and testing folders contain class-wise subfolders.

## 5. Image Characteristics

- Image format: JPG
- Image dimensions vary.
- Reported dimensions include 400 × 400, 487 × 1080, 1080 × 518, 3024 × 4032 and 4032 × 3024 pixels.
- Images were captured under different backgrounds and illumination conditions.

## 6. Relevance to TerraSpectra

This dataset is a potential source for the Tomato RGB image classification pipeline.

It provides healthy and disease-affected tomato images across five classes.

It can be evaluated for training and testing a tomato disease classification model.

## 7. Limitations and Checks Required

Before using this dataset, the following checks are required:

- Download and inspect the selected Tomato images.
- Verify the number of images in each class.
- Check image quality and corrupted files.
- Identify duplicate or near-duplicate images.
- Inspect the existing training and testing split.
- Check for possible data leakage between training and testing sets.
- Confirm whether the raw or augmented dataset will be used.

The dataset description alone does not confirm that the existing split is free from data leakage.

## 8. Current Status

**Status: Archive-Level Verification Completed — Suitability Review Pending**

The initial dataset assessment and follow-up archive verification have been completed for the selected Tomato classes.

Verified findings include raw and augmented image counts for Leaf Curl and Septoria Leaf Spot, corrected augmented counts, filename pattern differences, and exact-image overlap between training and testing sets.

The verification identified **4,084 exact-image matches between the augmented training and testing sets**, indicating that the existing split has significant data leakage concerns.

The augmented Tomato archive count was verified as 27,168, while the published dataset description reports 27,178. The remaining 10-image discrepancy is unresolved.

Original-to-augmented image lineage has not been established. Images have not been extracted or visually inspected.

**Current decision:** The dataset remains a candidate for further evaluation, but the existing train/test split should not be used as a reliable leakage-free evaluation split without further investigation.

## 9. Dataset Reference

Mensah Kwabena, P., et al. (2023). Dataset for Crop Pest and Disease Detection. Mendeley Data, Version 1.

https://doi.org/10.17632/bwh3zbpkpv.1

## 10. Follow-Up Verification – 21 November 2026

### 10.1 Corrected Augmented Image Count

A recheck of the archive confirmed the following counts:

| Class | Raw Images | Augmented Train | Augmented Test | Augmented Total |
|---|---:|---:|---:|---:|
| Leaf Curl | 518 | 2,050 | 532 | 2,582 |
| Septoria Leaf Spot | 2,743 | 9,373 | 2,340 | 11,713 |

The previously reported Septoria augmented count of 11,703 was incorrect. The verified count is 11,713.

The corrected total augmented Tomato archive count is 27,168, compared with the published count of 27,178. The remaining difference is 10 images.

### 10.2 Original and Augmented Filename Investigation

Original Leaf Curl filenames were observed in the Raw Data folder, with examples such as:

- leaf curl100_.jpg
- leaf curl101_.jpg
- leaf curl102_.jpg

Augmented training filenames were observed in the CCMT Dataset-Augmented folder, with examples such as:

- 0tomato_train_leaf curl.JPG
- 1000tomato_train_leaf curl.JPG
- 1001tomato_train_leaf curl.JPG

The observed filename patterns differ. The filenames do not provide a clear direct mapping between original images and their augmented versions.

Filename-based augmentation lineage therefore remains unverified. No image extraction or visual inspection was performed during this check.

### 10.3 Data Leakage Finding

The previously conducted exact-image comparison identified 4,084 exact image matches between the augmented training and testing sets.

This indicates substantial exact-image overlap between the two splits. The existing train/test split should not be considered leakage-free.

### 10.4 Updated Verification Status

- [x] Raw Leaf Curl count verified
- [x] Augmented Leaf Curl train/test counts verified
- [x] Raw Septoria Leaf Spot count verified
- [x] Augmented Septoria Leaf Spot train/test counts rechecked
- [x] Corrected total augmented Tomato count
- [x] Original and augmented filename patterns inspected
- [x] Filename-based lineage limitation documented
- [x] Previously identified train/test exact-image overlap retained
- [ ] Remaining 10-image publication/archive discrepancy resolved
- [ ] Original-to-augmented image lineage established

### 10.5 Scope and Limitations

This follow-up was conducted through archive filename listing and count verification. Images were not extracted or visually inspected. No preprocessing, feature engineering, or model training was performed.


## 11. Raw-to-Augmented Exact-Content Lineage Verification — 26 November 2026

### 11.1 Verification Method

A reproducible script was used to calculate SHA-256 hashes directly from ZIP archive entry content streams.

Script:

`scripts/verify_ccmt_raw_to_augmented_lineage.py`

Images were not extracted or modified during this hash comparison.

### 11.2 Verified Results

| Measurement | Result |
|---|---:|
| Raw image entries | 5,805 |
| Train image entries | 21,723 |
| Test image entries | 5,445 |
| Unique raw SHA-256 values | 5,351 |
| Unique matched raw SHA-256 values | 4,385 |
| Raw entries with exact augmented matches | 4,771 |
| Raw entries without exact augmented matches | 1,034 |
| Raw-to-augmented exact file pairs | 6,202 |
| Train exact-match pairs | 4,651 |
| Test exact-match pairs | 1,551 |
| Class-label agreement pairs | 6,200 |
| Class-label disagreement pairs | 2 |

### 11.3 Interpretation

The comparison establishes exact binary-content matches between raw and augmented archive entries.

However, the 1,034 raw entries without exact matches cannot automatically be considered absent from the augmented dataset. They may have undergone transformations that change their file contents.

Exact hash matching does not establish complete original-to-augmented lineage.

### 11.4 Cross-Class Label Disagreements

Two raw-to-augmented matching pairs were identified with different class labels.

Both disagreements share the same SHA-256 value:

`4e69cc3e3073bd2336e75447aab0a14e8476bb6916c14d9d1557ead234708c6e`

| Raw class | Raw filename | Augmented class | Augmented filename |
|---|---|---|---|
| Leaf blight | `leaf blight1315_.jpg` | Septoria leaf spot | `8911tomato_train_septoria leaf spot.JPG` |
| Septoria leaf spot | `septoria leaf spot47_.jpg` | Leaf blight | `4449tomato_train_leaf blight.JPG` |

The same binary image content is therefore represented under both Leaf blight and Septoria leaf spot labels in the raw and augmented datasets.

The correct biological label remains unresolved. No relabelling has been performed.

### 11.5 Supporting Evidence

- `reports/ccmt_raw_to_augmented/ccmt_raw_to_augmented_summary.json`
- `reports/ccmt_raw_to_augmented/ccmt_raw_to_augmented_exact_matches.csv`
- `scripts/verify_ccmt_raw_to_augmented_lineage.py`

### 11.6 Limitations and Remaining Work

- Exact matches do not identify transformed versions of original images.
- Unmatched raw entries require further investigation.
- The correct labels for the conflicting image content require visual and, ideally, author verification.
- Biological sample identity cannot be established without suitable sample identifiers or supporting metadata.

**Verification status:** Exact-content comparison completed
**Lineage status:** Partial; complete original-to-augmented lineage not established
**Label status:** Two disagreement pairs identified; correctness unresolved

## 12. Cross-Class Perceptual Similarity and Visual Verification — 8 December 2026

### 12.1 Objective

A follow-up investigation was conducted to examine non-exact Train/Test image matches across different Tomato disease classes.

The objective was to identify visually similar candidate pairs that may represent the same original photograph or transformed versions of the same image.

### 12.2 Method

The investigation used a 64-bit Difference Hash (dHash).

- Image conversion: Grayscale
- Resize: 9 × 8 using Pillow LANCZOS
- Comparison: Horizontal adjacent-pixel differences
- Distance metric: Hamming distance
- Candidate threshold: 8
- Exact SHA-256 Test matches were excluded before this analysis.

For visual verification, cross-class candidate pairs with dHash distance 0–3 were selected.

A separate script generated four contact sheets containing the 13 candidate pairs:

`create_tomato_contact_sheets.py` (project root)

### 12.3 Candidate Pair Results

| Measurement | Result |
|---|---:|
| Non-exact Test images | 1,361 |
| Candidate pairs at dHash distance ≤8 | 550 |
| Cross-class candidate pairs at dHash distance ≤3 | 13 |
| Strong visual matches | 12 |
| Uncertain visual match | 1 |
| Clearly different pairs | 0 |

The 13 pairs are candidate comparisons, not 13 independent original-image groups. Some Test images appear in multiple pairs.

### 12.4 Visual Review Findings

The 13 candidate pairs were reviewed using four generated contact sheets.

| Pair | Test class | Train class | dHash distance | Visual assessment |
|---|---|---|---:|---|
| 1 | Verticulium wilt | Leaf curl | 1 | Strong visual match |
| 2 | Verticulium wilt | Septoria leaf spot | 1 | Strong visual match |
| 3 | Verticulium wilt | Leaf curl | 1 | Strong visual match |
| 4 | Verticulium wilt | Leaf curl | 1 | Strong visual match |
| 5 | Leaf blight | Septoria leaf spot | 2 | Strong visual match |
| 6 | Leaf curl | Verticulium wilt | 2 | Strong visual match |
| 7 | Leaf curl | Verticulium wilt | 2 | Strong visual match |
| 8 | Verticulium wilt | Leaf curl | 2 | Strong visual match |
| 9 | Leaf blight | Septoria leaf spot | 3 | Uncertain; not a clear match |
| 10 | Septoria leaf spot | Verticulium wilt | 3 | Strong visual match |
| 11 | Septoria leaf spot | Leaf curl | 3 | Strong visual match |
| 12 | Verticulium wilt | Leaf curl | 3 | Strong visual match |
| 13 | Verticulium wilt | Leaf curl | 3 | Strong visual match |

### 12.5 Important Repeated Image Observations

Some Test images appeared in multiple candidate pairs:

- `550tomato_valid_verticulium wilt.JPG` appeared in Pairs 1 and 13.
- `736tomato_valid_verticulium wilt.JPG` appeared in Pairs 2, 3, 5 and 10.
- `523tomato_valid_leaf curl.JPG` appeared in Pairs 7 and 8.

These repeated appearances mean that candidate-pair counts must not be interpreted as counts of unique photographs or independent leakage groups.

Several candidate images showed very similar leaf shapes, damage patterns, orientation and background details despite being stored under different class labels.

### 12.6 Interpretation

The visual review provides additional evidence of possible cross-class image overlap between the augmented Train and Test sets.

The 12 strong visual matches are consistent with identical or transformed versions of photographs being present under different class labels.

However, perceptual similarity and visual inspection alone cannot establish:

- Definitive original-to-augmented image lineage.
- Which disease label is biologically correct.
- Whether the images represent the same physical plant or leaf specimen.
- Complete biological independence between Train and Test samples.

No labels were changed, and no images were deleted or automatically reassigned.

### 12.7 Supporting Evidence

- `reports/ccmt_hash_overlap/ccmt_dhash_candidate_summary.json`
- `reports/ccmt_hash_overlap/ccmt_dhash_candidate_pairs_le8.csv`
- `reports/ccmt_hash_overlap/ccmt_cross_class_top13_contact_sheet.jpg`
- `reports/ccmt_hash_overlap/tomato_cross_class_review_1.jpg`
- `reports/ccmt_hash_overlap/tomato_cross_class_review_2.jpg`
- `reports/ccmt_hash_overlap/tomato_cross_class_review_3.jpg`
- `reports/ccmt_hash_overlap/tomato_cross_class_review_4.jpg`
- `create_tomato_contact_sheets.py`

### 12.8 Updated Dataset Suitability Decision

The existing Tomato Train/Test split has substantial exact-image overlap and additional visually similar cross-class candidates.

Therefore, the existing split should not be used as an independent, leakage-free evaluation split.

A defensible evaluation requires further original-image grouping, resolution of conflicting labels where possible, and a group-based split. Biological sample independence remains unverified.

**Verification status:** Perceptual candidate analysis and preliminary visual review completed.

**Visual review:** 12 strong matches and 1 uncertain pair among 13 cross-class candidates.

**Label status:** Unresolved; no automatic relabelling performed.

**Leakage status:** Existing Train/Test split is unsuitable for claiming independent evaluation.

