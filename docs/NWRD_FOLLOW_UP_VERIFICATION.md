# NWRD Wheat Rust – Source and Follow-up Verification Report

**Project:** TerraSpectra – RGB Dataset Investigation  
**Initial Investigation Date:** 17 November 2026  
**Follow-up Verification Date:** 7 December 2026  
**Dataset:** NUST Wheat Rust Disease Dataset (NWRD)

## 1. Dataset Identification

- **Dataset Name:** NUST Wheat Rust Disease Dataset (NWRD)
- **DOI:** 10.5281/zenodo.21672928
- **Official Source:** https://zenodo.org/records/21672928
- **Research Paper:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10422341/
- **Official GitHub Repository:** https://github.com/dll-ncai/NUST-Wheat-Rust-Disease-NWRD
- **Institutional Download Page:** https://dll.seecs.nust.edu.pk/downloads/
- **Archive:** NWRD.zip
- **Reported Archive Size:** 608.9 MB
- **Version:** 1.0
- **Publication Date:** 4 August 2023

## 2. Source and Access Verification

The official Zenodo record lists the NWRD.zip archive for download. The dataset is publicly listed and does not indicate an access-permission application requirement.

The official GitHub repository also identifies the institutional NUST download page.

The institutional download page timed out during the initial investigation. Its current accessibility was not independently confirmed.

### Updated download status

**Download status: COMPLETED**

The archive was downloaded and inspected locally.

- Local archive: `C:\Users\Afnan\Downloads\NWRD.zip`
- Reported size: approximately 608.9 MB
- Archive integrity check: Passed
- ZIP entries: 206, including six directory entries
- Actual files: 200

### Archive authenticity verification

The local archive's MD5 checksum was calculated and compared with the checksum listed on Zenodo.

| Verification | Result |
|---|---|
| Local MD5 | `7b9193efebe1ed8c60b10c9f05d11e14` |
| Official Zenodo MD5 | `7b9193efebe1ed8c60b10c9f05d11e14` |
| Checksum match | Yes |
| ZIP integrity | Passed (`testzip()` returned `None`) |

**Finding:** The local archive matches the published Zenodo archive according to its MD5 checksum. The identified dimension mismatch is therefore present in the verified published archive, rather than being explained by a different or corrupted local download.

## 3. Licence and Usage Conditions

The Zenodo Rights section displays:

Copyright (C) 2023 The Authors.

No specific dataset licence, such as CC BY 4.0, is clearly identified in the accessible record.

The associated research paper is open access under a Creative Commons Attribution (CC BY) licence. This paper licence must not be assumed to apply automatically to the separate dataset archive.

The official GitHub repository displays an MIT licence for its source code. This does not automatically establish that the dataset images and masks have the same licence.

**Licence status: NOT VERIFIED**

**Pending:** Obtain explicit confirmation of dataset reuse, redistribution and modification permissions from the authors.

## 4. Dataset Characteristics

| Characteristic | Verified or reported information |
|---|---|
| Dataset name | NUST Wheat Rust Disease Dataset |
| Number of images | 100 |
| Image type | RGB |
| Main disease | Wheat stripe rust |
| Dataset task | Semantic segmentation |
| Image format | JPG |
| Mask format | PNG |
| Segmentation classes | Rust and non-rust |
| Collection location | NARC, Islamabad, Pakistan |
| Collection period | 2021–2022 |
| Wheat variety | Not specified |

The dataset contains multiple wheat leaves in each field image, including healthy and rust-affected leaves.

The official description reports image resolutions including 6016 × 4000 and 4608 × 3456 pixels. Local inspection also identified images with other dimensions.

## 5. Labels and Annotation Information

NWRD is a binary semantic segmentation dataset.

| Class | Definition |
|---|---|
| Rust | Pixels representing visible wheat stripe rust |
| Non-rust | Healthy leaves, stems, soil, shadows and other non-rust regions |

The official Zenodo description identifies the annotations as manually prepared, pixel-level binary segmentation masks.

The local archive inspection confirmed:

- PNG masks use grayscale mode (`L`).
- The inspected masks contain exactly two pixel values: `0` and `255`.
- This is consistent with a binary mask representation.

The intended meaning, according to the official dataset description, is:

- `255`: Rust-affected pixels.
- `0`: Non-rust pixels.

A separate CSV or Excel annotation file was not found in the inspected archive structure.

## 6. Image Collection Conditions

According to the research paper and official dataset description:

- The wheat crop was cultivated from November 2021 and harvested in May 2022.
- Images were collected at the National Agricultural Research Centre (NARC), Islamabad, Pakistan.
- Images were captured during morning and afternoon periods.
- Natural field and weather conditions were represented.
- Images include aerial, ground and front views.
- The dataset includes different viewing distances, illumination conditions, crop densities and complex backgrounds.

The specific wheat variety, camera model, camera settings and exact image-level collection dates are not specified in the accessible documentation.

## 7. Actual Archive Folder Structure

The downloaded archive was inspected directly.

```text
NWRD.zip
├── train/
│   ├── images/
│   └── masks/
└── test/
    ├── images/
    └── masks/
```

### Actual file counts

| Folder | File count |
|---|---:|
| `train/images` | 90 JPG |
| `train/masks` | 90 PNG |
| `test/images` | 10 JPG |
| `test/masks` | 10 PNG |
| **Total images** | **100** |
| **Total masks** | **100** |
| **Total actual files** | **200** |

The archive contains 206 ZIP entries because six entries represent directories rather than actual files.

### File formats

| Format | Count |
|---|---:|
| JPG | 100 |
| PNG | 100 |

The actual folder counts match the documented 90% train-plus-validation and 10% test arrangement.

The archive does not contain a separate validation directory. The official research implementation describes a validation split that can be created from the training data.

## 8. Image-Mask Filename Verification

All image filenames were compared with their corresponding mask filenames separately within the train and test folders.

| Split | Images | Masks | Matching pairs | Missing masks | Extra masks |
|---|---:|---:|---:|---:|---:|
| Train | 90 | 90 | 90 | 0 | 0 |
| Test | 10 | 10 | 10 | 0 | 0 |
| **Total** | **100** | **100** | **100** | **0** | **0** |

**Finding:** All 100 RGB images have corresponding PNG masks with matching filename identifiers.

Filename correspondence does not independently establish pixel-level alignment or annotation correctness.

## 9. Image-Mask Dimension Verification

All 100 image-mask pairs were checked for matching dimensions.

| Verification | Result |
|---|---:|
| Total pairs checked | 100 |
| Matching dimensions | 99 |
| Dimension mismatches | 1 |

### Identified mismatch

| File | Dimensions |
|---|---|
| `train/images/101.jpg` | 3612 × 3456 |
| `train/masks/101.png` | 3593 × 3435 |

The mask is smaller than its corresponding RGB image.

The archive MD5 checksum matches the official Zenodo checksum. Therefore, this mismatch is present in the exact published archive.

**Action required:** Do not automatically resize or modify this mask. Its alignment must be investigated before sample 101 is used for segmentation training or evaluation.

## 10. Binary Mask Pixel Analysis

Three masks were initially inspected to check their pixel representation.

| Mask | Mode | Unique pixel values |
|---|---|---|
| `train/masks/101.png` | L | 0, 255 |
| `train/masks/100.png` | L | 0, 255 |
| `test/masks/25.png` | L | 0, 255 |
| `test/masks/29.png` | L | 0, 255 |

The masks use a binary representation with background value 0 and foreground value 255.

The foreground pixel counts were also examined.

| Mask | Total pixels | Background pixels | Foreground pixels |
|---|---:|---:|---:|
| `test/masks/25.png` | 24,064,000 | 23,987,799 | 76,201 |
| `test/masks/29.png` | 24,064,000 | 23,979,549 | 84,451 |
| `train/masks/101.png` | 12,342,? | 12,301,195 | 40,760 |

The foreground values are consistent with the official binary rust-mask description.

## 11. Foreground-Background Distribution

All 100 masks were analysed to calculate the percentage of foreground pixels.

| Measurement | Result |
|---|---:|
| Total masks analysed | 100 |
| Average foreground percentage | 0.5737% |
| Minimum foreground percentage | 0.0312% |
| Maximum foreground percentage | 2.9885% |
| Average background percentage | 99.4263% |

### Lowest foreground percentages

| Mask | Foreground pixels | Foreground percentage |
|---|---:|---:|
| `train/masks/22.png` | 7,520 | 0.0312% |
| `train/masks/12.png` | 9,131 | 0.0379% |
| `train/masks/83.png` | 9,116 | 0.0572% |
| `train/masks/128.png` | 9,843 | 0.0618% |
| `train/masks/73.png` | 12,682 | 0.0796% |

### Highest foreground percentages

| Mask | Foreground pixels | Foreground percentage |
|---|---:|---:|
| `train/masks/19.png` | 719,154 | 2.9885% |
| `train/masks/24.png` | 666,469 | 2.7696% |
| `train/masks/138.png` | 408,716 | 2.5665% |
| `train/masks/117.png` | 378,725 | 2.3781% |
| `train/masks/92.png` | 344,632 | 2.1641% |

### Interpretation

The dataset has a strong foreground-background imbalance. Rust-annotated pixels represent approximately 0.5737% of all mask pixels on average.

This is an important consideration for segmentation model development.

Pixel accuracy alone would be insufficient for evaluating model performance because a model could predict mostly background pixels and still achieve high accuracy.

Suitable evaluation metrics to consider include:

- Dice coefficient
- Intersection over Union (IoU)
- Rust-class precision
- Rust-class recall
- Rust-class F1 score

These are proposed evaluation measures, not results from a model trained in this investigation.

## 12. Visual Mask Inspection

The original image and binary mask for sample 101 were exported from the verified ZIP archive and visually inspected.

### Files inspected

- `train/images/101.jpg`
- `train/masks/101.png`

### Observations

- The RGB image shows wheat plants growing under natural field conditions.
- The mask contains sparse white regions against a black background.
- The mask has smaller dimensions than the corresponding RGB image.
- The mask's visual content is consistent with a sparse binary segmentation annotation.

The official dataset description identifies the white foreground regions as rust-affected pixels.

However, the separate visual inspection does not establish exact pixel-level alignment between the two files. Sample 101 remains unsuitable for training until its dimension and alignment issue is resolved.

## 13. Image Collection and Biological Independence

The official dataset documentation describes images collected at NARC, Islamabad, during the 2021–2022 wheat season.

The dataset contains multiple leaves within individual field images.

However, the available documentation and archive inspection do not establish:

- Unique plant identifiers.
- Unique plot identifiers.
- Independent biological sample identifiers.
- Whether multiple images were captured from the same plant or plot.
- Whether visually similar or duplicate images occur across the train and test groups.

The existing train/test directory split should therefore not automatically be considered a verified biological-independence split.

A separate duplicate and visual-similarity investigation is required before claiming leakage-safe model evaluation.

## 14. Research Implementation and Benchmark Information

The official GitHub repository provides a supervised semantic segmentation implementation.

The documented benchmark implementation includes:

- U-Net architecture.
- RGB input with three channels.
- Two segmentation output classes.
- 128 × 128 image patches.
- Patch stride of 32 in the example configuration.
- Focal loss.
- Precision, recall and F1-score metrics.
- Adaptive patching and adaptive patching with feedback.

The associated research paper reports an 80% training, 10% validation and 10% testing split for its benchmark experiments.

The paper reports the following rust-class results for adaptive patching with feedback and an input stride of 32:

| Metric | Reported benchmark |
|---|---:|
| Precision | 0.506 |
| Recall | 0.624 |
| F1 score | 0.557 |

These are results reported by the original research, not results produced by TerraSpectra.

They must not be presented as performance achieved by the TerraSpectra project.

## 15. Unresolved Questions

1. What are the explicit reuse, redistribution and modification permissions for the dataset archive?
2. Which wheat variety was used?
3. Which camera model and acquisition settings were used?
4. What are the biological sample or plant identifiers, if available?
5. Are there duplicate or near-duplicate images across the train and test groups?
6. Does the existing train/test split provide biological independence?
7. Can the dimension and alignment issue in sample 101 be resolved using author-provided information?
8. Is the institutional download page operational?
9. Can the original annotation instructions or annotation guidelines be obtained?

## 16. Dataset Suitability Assessment

| Assessment area | Status | Finding |
|---|---|---|
| Official source | Verified | Zenodo record identified |
| Archive authenticity | Verified | MD5 matches Zenodo |
| ZIP integrity | Passed | No corrupt ZIP entries |
| Folder structure | Verified | Train and test folders present |
| Image count | Verified | 100 JPG images |
| Mask count | Verified | 100 PNG masks |
| Filename matching | Passed | 100 matching pairs |
| Binary mask format | Verified | Pixel values 0 and 255 |
| Mask meaning | Documented | Rust and non-rust |
| Dimension consistency | Issue identified | One mismatched pair |
| Foreground distribution | Analysed | Average foreground 0.5737% |
| Biological independence | Unverified | Plant/plot identifiers unavailable |
| Train/test leakage | Unverified | Duplicate investigation pending |
| Dataset licence | Unverified | Author clarification required |

### Overall assessment

**NWRD is a promising candidate for RGB wheat stripe rust semantic segmentation research.**

Its strengths include:

- A verified original archive.
- 100 RGB images and 100 corresponding binary masks.
- Officially documented rust segmentation annotations.
- Complete filename correspondence.
- A published research implementation and benchmark.

However, the dataset is not yet fully cleared for model training and evaluation.

The dimension mismatch, severe foreground-background imbalance, unresolved biological independence, potential train/test leakage and unclear dataset reuse permissions must be considered.

**Recommendation:** Continue with dataset validation and preparation. Do not modify the original archive. Exclude sample 101 from model preparation until its alignment issue is resolved. Do not claim leakage-safe evaluation until biological grouping and duplicate checks have been completed.

## 17. Restrictions Followed

- The original NWRD archive was preserved unchanged.
- The archive was inspected without modifying or deleting original files.
- No automatic resizing of the mismatched mask was performed.
- No datasets were combined.
- No machine learning model was trained during this investigation.
- No TerraSpectra model accuracy or prediction results were generated.
- Original research benchmark results were kept separate from TerraSpectra results.

## 18. Sources

1. Zenodo official dataset record: https://zenodo.org/records/21672928
2. Research paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC10422341/
3. Official GitHub repository: https://github.com/dll-ncai/NUST-Wheat-Rust-Disease-NWRD
4. Official GitHub README: https://github.com/dll-ncai/NUST-Wheat-Rust-Disease-NWRD/blob/main/README.md
5. NUST institutional downloads page: https://dll.seecs.nust.edu.pk/downloads/

**End of report.**