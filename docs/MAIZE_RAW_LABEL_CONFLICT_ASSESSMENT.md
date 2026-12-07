# Maize Raw Dataset - Label Conflict Assessment

## 1. Investigation Objective

Investigate exact duplicate images assigned to different class folders in the raw Maize dataset of the CCMT dataset.

The objective is to identify potential label inconsistencies and assess their implications for supervised crop disease classification.

## 2. Dataset Scope

- Dataset: CCMT
- Crop: Maize
- Source directory: Raw Data/CCMT Dataset/Maize
- Total raw images: 5,358
- Unique image hashes: 5,111

## 3. Exact Duplicate Analysis

SHA-256 hashing was used to identify identical image files across different class folders.

Results:
- Cross-class exact duplicate groups: 220
- These groups contain images assigned to more than one class.
- Duplicate detection establishes identical image content, but does not establish which class label is correct.

## 4. Conflicting Class Combinations

| Conflicting classes | Groups |
|---|---:|
| Leaf blight + Leaf spot | 171 |
| Leaf blight + Streak virus | 31 |
| Leaf spot + Streak virus | 17 |
| Healthy + Leaf spot | 1 |
| **Total** | **220** |

The dominant conflict is between Leaf blight and Leaf spot, accounting for 171 groups.

## 5. Visual Inspection

A contact sheet was generated for the first five conflicting groups.

File:
`reports/maize_conflict_contact_sheet.png`

Visual observations:
- The paired images in the inspected groups appear identical.
- The first group contains an image labelled Healthy and Leaf spot.
- Several groups contain identical images labelled Leaf blight and Leaf spot.
- Some inspected images show visible leaf damage or spots.

Visual inspection supports the existence of duplicate-label conflicts. It does not establish the scientifically correct disease diagnosis.

## 6. Data Quality Implications

These findings indicate a label-quality concern in the raw Maize dataset.

Potential consequences:
- Incorrect supervised learning targets.
- Confusion between visually similar disease classes.
- Reduced reliability of model evaluation.
- Risk of misleading classification results.

The existing labels should not be automatically changed based only on duplicate detection.

## 7. Limitations

- Only the first five conflicting groups were visually inspected.
- All 220 groups have not been individually reviewed by a crop disease expert.
- The correct labels have not been independently verified.
- Exact duplicate analysis does not detect all visually similar or transformed duplicate images.
- No claim is made that all 220 groups contain incorrectly labelled images.

## 8. Recommendations

1. Preserve the original dataset and labels.
2. Keep a record of all conflicting image groups.
3. Review conflicts using reliable source annotations or qualified domain expertise.
4. Do not automatically relabel or delete conflicting images.
5. Exclude unresolved conflicting groups from any training or evaluation experiment that requires verified labels, or clearly document their treatment.
6. Reassess dataset suitability after label verification.

## 9. Conclusion

The Maize raw dataset contains 220 cross-class exact-duplicate groups across four class combinations. The majority involve Leaf blight and Leaf spot.

This is a significant data-quality concern that must be considered before using the dataset for reliable supervised classification.

The investigation identifies potential label inconsistencies; it does not determine the correct labels.
