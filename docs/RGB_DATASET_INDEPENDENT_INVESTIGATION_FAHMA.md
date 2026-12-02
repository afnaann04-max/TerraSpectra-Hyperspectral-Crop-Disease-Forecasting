# TerraSpectra — Independent RGB Dataset Investigation

**Project:** TerraSpectra — Hyperspectral Crop Disease Forecasting
**Investigator:** Fahma
**Branch:** Fahma
**Investigation date:** 2 December 2026
**Status:** Preliminary — source review started; local dataset verification pending

## 1. Purpose

This investigation independently evaluates RGB image datasets that may be relevant to the TerraSpectra crop disease research project.

The purpose is to determine whether each dataset is suitable for a clearly defined research role, based on its original documentation, publication, dataset structure, labels, and evaluation reliability.

RGB datasets will not automatically be considered equivalent to hyperspectral datasets. Their suitability must be assessed according to the project objective and the information each dataset actually contains.

## 2. Investigation Principles

The following principles will be followed:

- Use original dataset records and associated research publications as primary sources.
- Do not use another team member's assessment as evidence.
- Distinguish source-reported information from findings obtained through local file inspection.
- Do not assume that augmented images are independent original samples.
- Do not assume that folder names establish valid biological labels.
- Do not assume that a supplied train/test split is independent without verification.
- Do not approve a dataset for training or evaluation until its suitability has been assessed.
- Preserve the distinction between RGB, VNIR, and SWIR data.

## 3. Dataset Investigations

### 3.1 CCMT — Crop Pest and Disease Dataset

**Original dataset record:**
https://data.mendeley.com/datasets/bwh3zbpkpv/1

**Publication:**
https://doi.org/10.1016/j.dib.2023.109306

#### Source-reported information

The publication describes a dataset collected from farms in Ghana, covering cashew, cassava, maize, and tomato.

The publication reports:

- 24,881 raw images
- 102,976 augmented images
- 22 classes across the four crops
- Raw and augmented image collections
- Images covering plant parts, pests, and disease-related symptoms

The dataset record states that the images were validated by expert plant virologists and provides a CC BY 4.0 license.

#### Preliminary research questions

1. Are the raw images and augmented images clearly separated?
2. Can augmented images be traced to their original images?
3. Do the supplied training and testing partitions contain related images?
4. Are there exact duplicates or visually similar images across partitions?
5. Are all class labels appropriate for the intended task?
6. Does the dataset support a meaningful role in the TerraSpectra research objective?

#### Preliminary status

Source review started. Local image inventory, duplicate analysis, and split verification have not yet been completed.

### 3.2 Rice Sheath Blight Severity Dataset

**Original dataset record:**
https://data.mendeley.com/datasets/489spnkhp5/1

**Dataset title:**
Colour-Mix Augmentation Dataset for Rice Sheath Blight Severity Estimation

#### Source-reported information

The dataset record describes original field images of rice plants affected by sheath blight.

The record reports:

- 1,609 original images
- Six disease severity levels
- Images collected under natural field conditions
- Images captured using an iPhone 6s camera
- Collection from rice fields in Kottekkad, Kuttur, Thrissur, Kerala, India
- Expert-reviewed severity classification
- CC BY 4.0 license

The record describes severity assessment based on lesion extent, lesion height progression, and symptom colour intensity.

#### Preliminary research questions

1. What are the exact definitions of the six severity classes?
2. Is the severity scale fully documented and reproducible?
3. Are image-level labels linked to individual files?
4. Are images from the same plant, observation period, or location identifiable?
5. Can related images be kept within the same evaluation group?
6. Does the dataset support severity estimation or only classification of the supplied labels?

#### Preliminary status

Source review started. Local file inventory, label mapping, duplicate analysis, and biological grouping checks remain pending.

### 3.3 NWRD — NUST Wheat Rust Disease Dataset

**Dataset record:**
https://zenodo.org/records/21672928

**Publication:**
https://doi.org/10.3390/s23156942

#### Source-reported information

The NWRD dataset was developed for semantic segmentation of wheat stripe rust in field images.

The publication and dataset record describe:

- 100 high-resolution wheat field images
- Multiple leaves within individual scenes
- Natural field backgrounds and varying illumination
- Annotated disease regions
- RGB images and corresponding binary segmentation masks

The dataset is intended for identifying rust-affected regions within field images rather than only assigning a single image-level disease label.

#### Preliminary research questions

1. Does every image have a corresponding mask?
2. Do image and mask filenames match correctly?
3. Do image and mask dimensions match?
4. What pixel values represent diseased and non-diseased regions?
5. Are masks valid binary annotations?
6. Are image-mask pairs preserved during any train/test partition?
7. Does the dataset support a segmentation role in TerraSpectra?

#### Preliminary status

Source review started. Local image-mask correspondence, mask-value interpretation, and split independence remain pending.

## 4. Preliminary Suitability Position

At this stage, no dataset is approved for independent model evaluation.

The source documentation provides useful information about the datasets, but source descriptions alone cannot establish:

- absence of duplicate or related samples across evaluation partitions;
- biological independence of images;
- correctness of all file-level labels;
- reliability of image-mask pairing;
- suitability for the project's hyperspectral research objective.

A final suitability decision will be made only after the required local verification is completed.

## 5. References

1. CCMT dataset publication. *Data in Brief*, 2023. https://doi.org/10.1016/j.dib.2023.109306
2. CCMT dataset record. Mendeley Data. https://data.mendeley.com/datasets/bwh3zbpkpv/1
3. Colour-Mix Augmentation Dataset for Rice Sheath Blight Severity Estimation. Mendeley Data, 2025. https://doi.org/10.17632/489spnkhp5.1
4. NUST Wheat Rust Disease Dataset. Zenodo. https://zenodo.org/records/21672928
5. The NWRD Dataset: An Open-Source Annotated Segmentation Dataset of Diseased Wheat Crop. *Sensors*, 2023. https://doi.org/10.3390/s23156942

---

**Document status:** Preliminary source-based investigation. No local dataset verification or final dataset approval has been completed.
