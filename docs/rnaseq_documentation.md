# RNA-seq Documentation

## 1. Dataset Overview
- File name: rnaseq_lowmg_vs_highmg.csv
- File path: data/raw/rnaseq_lowmg_vs_highmg.csv
- What this dataset measures: RNA-seq differential expression results for wild-type Salmonella under different magnesium conditions.
- Main biological comparison: the reported low Mg versus high Mg RNA-seq comparison in wild-type Salmonella.

## 2. Experimental Meaning
- The RNA-seq file appears to already be a differential expression results table rather than a raw count matrix.
- Each row likely represents one gene or gene feature.
- The file already includes key comparison columns such as `baseMean`, `log2FoldChange`, `lfcSE`, `stat`, `pvalue`, and `padj`.
- This RNA-seq dataset is a separate experiment from the metabolomics and proteomics datasets.
- It should be treated as condition-level evidence rather than as a matched sample-level multi-omics table.
- The file includes multiple identifier and annotation columns, some of which appear partially redundant, such as `gene_id`, `gene_id_1`, and `gene_id_2`.

## 3. Raw File Structure
- What each row represents: likely one gene or gene feature.
- What each column represents:
  - `Unnamed: 0` = likely the main row identifier
  - `baseMean` = average expression level across the comparison
  - `log2FoldChange` = direction and size of expression change
  - `lfcSE` = standard error of the log2 fold change
  - `stat` = test statistic
  - `pvalue` = raw p-value
  - `padj` = adjusted p-value
  - `symbol` = gene symbol when available
  - `entrez_ID` = identifier field
  - `GenBank` = GenBank accession
  - `geneName` = descriptive gene or protein name
  - `gene_id`, `gene_id_1`, `gene_id_2` = additional gene identifier columns that appear partially overlapping
- Main comparison in this file: the reported RNA-seq low Mg versus high Mg comparison.
- Things that looked confusing or messy:
  - the raw file included an `Unnamed: 0` column that likely serves as the main row identifier
  - the file contained multiple gene identifier columns that appeared partially redundant
  - the `symbol` column appeared to contain missing values represented by `.`
  - `pvalue` and `padj` were stored as `object` rather than numeric values even though they represent numeric statistical results

## 4. Structural Cleaning Performed
- Created a first-pass cleaned RNA-seq subset with 4868 rows and 11 columns.
- Renamed `Unnamed: 0` to `locus_tag` for clarity.
- Retained key identifier/annotation columns and the main differential expression statistic columns.
- Converted `pvalue` and `padj` from `object` to numeric values.
- Checked data types in the cleaned RNA subset.
- Result: identifier/annotation columns remained text, while the main statistical columns were numeric.

## 5. Derived Summary Columns
- No additional mean or difference columns were created in the first pass.
- Reason: the file already includes direct differential expression summary columns such as `baseMean`, `log2FoldChange`, `lfcSE`, `stat`, `pvalue`, and `padj`.
- These retained columns already summarize the reported RNA-seq comparison.

## 6. Ranking / Initial Results
- Ranked genes by `log2FoldChange` to identify the strongest increases and decreases in the reported RNA-seq comparison.
- Used `padj` alongside `log2FoldChange` to inspect the strength and significance of transcript-level changes.
- Initial ranking showed genes with strongly positive `log2FoldChange` values and genes with strongly negative `log2FoldChange` values, indicating large transcript-level shifts across the reported comparison.

## 7. Cleaned Dataset Meaning
- What each row represents now: one gene or gene feature.
- What columns are being kept:
  - `locus_tag`
  - `symbol`
  - `entrez_ID`
  - `GenBank`
  - `geneName`
  - `baseMean`
  - `log2FoldChange`
  - `lfcSE`
  - `stat`
  - `pvalue`
  - `padj`
- What this cleaned version can be used for:
  - ranking genes by transcript-level change in the reported comparison
  - identifying strongly upregulated and downregulated genes
  - later comparison with proteomics and metabolomics results

## 8. Observations
- The `symbol` column contains some missing values represented by `.`
- The `entrez_ID` column contains some missing values
- The main statistical columns had no missing values in the first-pass check before conversion
- After numeric conversion, `pvalue` and `padj` each contained 2 missing values
- This is a small number of missing values, but it should still be noted for downstream filtering or ranking

## 9. Outputs Saved
- Saved the first-pass cleaned RNA-seq subset as `data/cleaned/rnaseq_cleaned.csv`
- Reloaded the saved file to confirm that the cleaned output was written correctly

## 10. Notes / Open Questions
- Confirm whether the sign direction of `log2FoldChange` should be interpreted as low Mg relative to high Mg or the reverse
- Decide later whether any of the excluded overlapping gene ID columns should be retained for cross-dataset matching
- Use the cleaned and ranked RNA-seq output later for comparison with proteomics and metabolomics