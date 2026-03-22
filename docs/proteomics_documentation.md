# Proteomics Documentation

## 1. Dataset Overview
- File name: proteomics_lowmg_vs_highmg.csv
- File path: data/raw/proteomics_lowmg_vs_highmg.csv
- What this dataset measures: protein abundance values and comparison statistics for Salmonella under different magnesium conditions.
- Main biological comparison: first-pass focus is the reported wild-type-related comparison represented by the proteomics summary statistics.

## 2. Experimental Meaning
- The proteomics dataset is a separate experiment from the metabolomics and RNA-seq datasets.
- This means it should not be treated as the same matched sample set as the other omics layers.
- The main condition comparison for this project is wild-type Salmonella under low Mg versus high Mg.
- The proteomics file may include additional mutant-strain data that is not needed for the first phase of analysis.
- For the first phase of analysis, the focus is on the wild-type-related comparison only.
- Mutant-related abundance groups can be ignored for now.
- The file already appears to contain summary comparison statistics, including `log2_foldchange`, `foldchange`, `p_value`, and `adj_p_value`.
- The proteomics values are believed to already be normalized, although this may still need to be confirmed later.

## 3. Raw File Structure
- What each row represents: likely one protein or protein feature.
- What each column represents:
  - `protein` = protein identifier
  - `gene_name` = associated gene name
  - `description` = protein description
  - `log2_foldchange` = log2 fold change for the main comparison
  - `foldchange` = fold change for the main comparison
  - `p_value` and `adj_p_value` = statistical significance columns
  - `abundance_...` columns = replicate abundance values for different sample groups
- Column names observed: includes identifier columns, summary statistic columns, normalization/imputation-related columns, and abundance columns for multiple sample groups.
- Things that looked messy/confusing:
  - the raw file included an `Unnamed: 0` column that likely represents a saved index rather than meaningful biological data
  - the file contains more than one experimental group, including likely mutant strains
  - the abundance columns include `abundance_lon_*`, `abundance_wt_ctr_*`, and several mutant-related groups such as `abundance_mgta_mgtcb_*`, `abundance_phop_*`, `abundance_ppk_*`, and `abundance_ppx_*`
  - the exact meanings of `abundance_lon_*` and `abundance_wt_*` still need to be clarified
  - the main remaining question is how to interpret `abundance_wt_*` relative to `abundance_lon_*` and `abundance_wt_ctr_*`

## 4. Structural Cleaning Performed
- Excluded the `Unnamed: 0` column from the first-pass cleaned subset.
- Excluded mutant-related abundance groups from the first-pass cleaned subset.
- Excluded `abundance_wt_*` from the first cleaned version because its role in the comparison is still unclear.
- Kept identifier columns, key comparison/statistic columns, and the `abundance_lon_*` and `abundance_wt_ctr_*` replicate columns.
- Created a first-pass WT-focused proteomics subset using identifier columns, comparison statistic columns, and the `abundance_lon_*` and `abundance_wt_ctr_*` replicate columns.
- Created a first-pass WT-focused proteomics subset with 2876 rows and 21 columns.
- Checked data types in the cleaned subset.
- Result: identifier/annotation columns remained text, while the main comparison and abundance columns were already numeric.
- Checked for missing values in the main WT comparison columns and key summary statistic columns.
- Result: no missing values were found in the checked columns.
- Observation: unlike the metabolomics file, the first-pass cleaned proteomics subset did not require numeric conversion for the main WT comparison columns because they were already stored as numeric values.

## 5. Derived Summary Columns
- No additional mean or difference columns were created in the first pass.
- Reason: the file already includes direct comparison/statistic columns such as `log2_foldchange`, `foldchange`, `p_value`, and `adj_p_value`.
- These retained columns already summarize the reported protein-level comparison.

## 6. Ranking / Initial Results
- Ranked proteins by `log2_foldchange` to identify the strongest increases and decreases in the reported WT comparison.
- Used `adj_p_value` alongside `log2_foldchange` and `foldchange` to inspect the strength and significance of protein-level changes.
- Initial ranking showed proteins with strongly positive `log2_foldchange` values and proteins with strongly negative `log2_foldchange` values, indicating large shifts across the reported comparison.
- In the first-pass interpretation, proteins with positive `log2_foldchange` appear higher in the `lon` group relative to the `wt_ctr` group.
- Proteins with negative `log2_foldchange` appear lower in the `lon` group relative to the `wt_ctr` group.

## 7. Cleaned Dataset Meaning
- What each row represents now: one protein or protein feature.
- What columns are being kept:
  - identifier columns:
    - `protein`
    - `gene_name`
    - `description`
  - comparison/statistic columns:
    - `imputed`
    - `imputed_wt`
    - `imputed_wt_ctr`
    - `log2_foldchange`
    - `foldchange`
    - `average_expression`
    - `proportional_expression`
    - `p_value`
    - `adj_p_value`
    - `limma_t_statistic`
    - `limma_B_statistic`
    - `normalization`
  - WT-related abundance columns:
    - `abundance_lon_1`
    - `abundance_lon_2`
    - `abundance_lon_3`
    - `abundance_wt_ctr_1`
    - `abundance_wt_ctr_2`
    - `abundance_wt_ctr_3`
- What this cleaned version can be used for:
  - ranking proteins by change in the reported comparison
  - comparing WT-related abundance patterns
  - supporting later comparison with metabolomics and RNA-seq results

## 8. Observations
- The `log2_foldchange` values appear to match the abundance pattern between `abundance_lon_*` and `abundance_wt_ctr_*`.
- In the rows inspected so far, strongly positive `log2_foldchange` values correspond to much higher `abundance_lon_*` values than `abundance_wt_ctr_*` values.
- This suggests that `abundance_lon_*` is likely the higher-expression group in the reported comparison and `abundance_wt_ctr_*` is likely the control/comparison group.
- For the first pass, `abundance_lon_*` and `abundance_wt_ctr_*` are the most relevant WT-related abundance groups to keep.
- This is still being treated as a working interpretation rather than a final confirmed mapping.

## 9. Outputs Saved
- Saved the first-pass WT-focused proteomics subset as `data/cleaned/proteomics_cleaned.csv`.
- Reloaded the saved file to confirm that the cleaned output was written correctly.

## 10. Notes / Open Questions
- Confirm the exact interpretation of `abundance_lon_*`, `abundance_wt_*`, and `abundance_wt_ctr_*`.
- Confirm whether the proteomics values are already normalized.
- Decide later whether the excluded `abundance_wt_*` columns are useful for future analysis.
- Use the cleaned and ranked proteomics output later for comparison with metabolomics and RNA-seq.