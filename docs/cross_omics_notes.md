# Cross-Omics Notes

## 1. Shared Comparison

This project is comparing wild-type *Salmonella* responses under low magnesium versus high magnesium conditions across three separate omics datasets:
- RNA-seq
- proteomics
- metabolomics

These datasets should be treated as complementary evidence layers rather than as a single matched-sample table.

For now, the safest use of this page is to collect cross-omics patterns without over-interpreting direction or mechanism.

Important caution points:
- The metabolomics comparison direction is explicitly captured by `difference_low_minus_high`.
- The RNA-seq `log2FoldChange` direction should still be confirmed before making strong cross-omics direction claims.
- The proteomics `log2_foldchange` direction and exact group interpretation should also still be confirmed.

## 2. Strongest RNA Signals

The current RNA-seq top-hit outputs are:
- `data/processed/rnaseq_top_up.csv`
- `data/processed/rnaseq_top_down.csv`

The strongest positive RNA-seq signals in the current processed output include:
- `STM14_RS10215`
- `STM14_RS10220`
- `mgtC`
- `pagL`
- `STM14_RS25180`

The strongest negative RNA-seq signals in the current processed output include:
- `btsT`
- `zinT`
- `fimA`
- `STM14_RS02960`
- `STM14_RS21940`

At this stage, these are best treated as the most extreme transcript-level changes in the current ranking output. Direction should be kept provisional until the sign convention is fully confirmed against the original RNA-seq comparison.

## 3. Strongest Proteomics Signals

The current proteomics top-hit outputs are:
- `data/processed/proteomics_top_up.csv`
- `data/processed/proteomics_top_down.csv`

The strongest positive proteomics signals in the current processed output include:
- `pqaA`
- `arnD`
- `basS`
- `yjdB`
- `sarA`

The strongest negative proteomics signals in the current processed output include:
- `proV`
- `nrdH`
- `flgD`
- `yjiY`
- `fliD`

These appear to be the largest-magnitude protein-level shifts in the current first-pass WT-focused subset. As with RNA-seq, the direction of the comparison should be treated carefully until the proteomics groups are fully verified.

## 4. Strongest Metabolomics Signals

The current metabolomics top-hit outputs are:
- `data/processed/metabolomics_top_up_lowMg.csv`
- `data/processed/metabolomics_top_down_lowMg.csv`

The strongest metabolites currently higher in low Mg include:
- Glycinamide ribonucleotide
- L-Cystine
- AICAR
- Uracil
- Cystathionine

The strongest metabolites currently lower in low Mg include:
- Homocitrulline
- D-Gluconate 6-phosphate
- Trehalose 6-phosphate
- dTDP
- CDP

Among the three datasets, metabolomics currently has the clearest direction label because it is based on `difference_low_minus_high`.

## 5. Repeated Themes Across Datasets

Some naming patterns already suggest that certain signals may be worth comparing across datasets, but this should remain descriptive for now.

Early repeated themes worth checking:
- magnesium-responsive or stress-associated names
- membrane or envelope-associated genes/proteins
- transport-related signals
- virulence-associated or regulatory names
- nucleotide-related metabolite changes

These are only working observations based on names in the current top-hit outputs. They are not yet claims of confirmed pathway-level agreement.

## 6. Candidate Hypotheses

Possible hypotheses to investigate later:
- some low-magnesium responses may appear in both RNA-seq and proteomics outputs
- a subset of high-ranking RNA and protein signals may reflect related stress-response or envelope-associated programs
- some metabolite shifts may align with transcript or protein changes in broader functional categories
- the strongest signals across datasets may converge on a smaller set of biologically important response themes

These should stay as candidate hypotheses only until identifier matching and directionality are confirmed more carefully.

## 7. Open Questions

- What is the exact sign direction of `log2FoldChange` in the RNA-seq results relative to low Mg versus high Mg?
- What is the exact comparison represented by `log2_foldchange` in the proteomics file?
- Should any excluded identifier columns from the RNA-seq file be brought back for easier matching?
- Is there a reliable way to connect proteomics `gene_name` values to RNA-seq symbols or locus tags?
- Which cross-omics matches can be supported directly by shared identifiers rather than interpretation by name alone?
- Are there specific metabolite-to-gene or metabolite-to-protein links that can be justified from the current outputs without overreaching?
- Should the next step be a lightweight integrated summary table, or is it better to continue with manual notes first?
