# Metabolomics Documentation

## 1. Dataset Overview
- File name: metabolomics_lowmg_vs_highmg.csv
- File path: data/raw/metabolomics_lowmg_vs_highmg.csv
- What this dataset measures: metabolite abundance values for wild-type Salmonella grown under different magnesium conditions.
- Main biological comparison: low magnesium (0.01 mM Mg2+) versus high magnesium (10.0 mM Mg2+), corresponding to B4 versus B1.

## 2. Experimental Meaning
- B1 through B4 are condition labels tied to magnesium concentration.
  - B1 = 10.0 mM Mg2+
  - B2 = 1.0 mM Mg2+
  - B3 = 0.1 mM Mg2+
  - B4 = 0.01 mM Mg2+
- The suffixes `_1`, `_2`, and `_3` indicate replicate number.
- The values are interpreted as processed metabolite abundance values.
- Professor Pokorzynski described these values as processed values that may already be centered or scaled from prior processing.

## 3. Raw File Structure
- What each row represents: intended to represent one metabolite, but the raw file includes one extra row that is not a true metabolite measurement row.
- What each column represents:
  - `Unnamed: 0` = metabolite name / label column
  - `B4_1`, `B4_2`, `B4_3` = low Mg replicate values
  - `B1_1`, `B1_2`, `B1_3` = high Mg replicate values
- Column names observed: `Unnamed: 0`, `B4_1`, `B4_2`, `B4_3`, `B1_1`, `B1_2`, `B1_3`
- Things that looked messy/confusing:
  - the first column name was unclear
  - the first row contained `Label` and condition text rather than a real metabolite
  - all columns were initially stored as `object`

## 4. Structural Cleaning Performed
- Renamed `Unnamed: 0` to `metabolite`
- Removed the fake first row containing `Label`
- Converted the B4 and B1 measurement columns from `object` to numeric values
- Verified that after conversion:
  - `metabolite` stayed as text
  - `B4_1`, `B4_2`, `B4_3`, `B1_1`, `B1_2`, `B1_3` became `float64`
- Checked for missing values after numeric conversion
- Result of missing value check: no missing values (`NaN`) were introduced during conversion

## 5. Derived Summary Columns
- Added `mean_lowMg` by averaging the B4 replicate columns (`B4_1`, `B4_2`, `B4_3`)
- Added `mean_highMg` by averaging the B1 replicate columns (`B1_1`, `B1_2`, `B1_3`)
- Added `difference_low_minus_high`, calculated as `mean_lowMg - mean_highMg`
- Interpretation of `difference_low_minus_high`:
  - positive values indicate that a metabolite is higher in low Mg
  - negative values indicate that a metabolite is lower in low Mg

## 6. Ranking / Initial Results
- Ranked metabolites by `difference_low_minus_high` to identify the strongest changes between low Mg and high Mg conditions
- Metabolites with the largest positive values are higher in low Mg
- Metabolites with the largest negative values are lower in low Mg
- Initial ranking showed that some metabolites are strongly shifted upward in low Mg, while others are strongly shifted downward

## 7. Cleaned Dataset Meaning
- What each row represents now: one metabolite
- What columns are being kept:
  - `metabolite`
  - `B4_1`, `B4_2`, `B4_3`
  - `B1_1`, `B1_2`, `B1_3`
  - `mean_lowMg`
  - `mean_highMg`
  - `difference_low_minus_high`
- What this cleaned version can be used for:
  - comparing metabolite values between low Mg and high Mg
  - identifying metabolites with the strongest condition shifts
  - supporting later comparison with proteomics and RNA-seq results

## 8. Observations
- Some `mean_lowMg` and `mean_highMg` values appear to be mirrored opposites
- This suggests the original metabolite values may already be centered or scaled from prior processing

## 9. Outputs Saved
- Saved the cleaned metabolomics table as `data/cleaned/metabolomics_cleaned.csv`
- The cleaned file preserves the original replicate columns and includes summary columns for `mean_lowMg`, `mean_highMg`, and `difference_low_minus_high`

## 10. Notes / Open Questions
- Confirm whether the original metabolomics values are already normalized/scaled from prior processing
- Confirm whether any additional preprocessing is needed beyond this first structural cleaning pass
- Decide later whether any model-specific preprocessing is needed
- Use the cleaned and ranked metabolomics output later for comparison with proteomics and RNA-seq