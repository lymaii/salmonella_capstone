import pandas as pd


def main() -> None:
    # File paths
    input_path = "data/raw/rnaseq_lowmg_vs_highmg.csv"
    output_path = "data/cleaned/rnaseq_cleaned.csv"

    # Load raw data
    df = pd.read_csv(input_path)

    # Keep the first-pass cleaned RNA columns
    keep_cols = [
        "Unnamed: 0",
        "symbol",
        "entrez_ID",
        "GenBank",
        "geneName",
        "baseMean",
        "log2FoldChange",
        "lfcSE",
        "stat",
        "pvalue",
        "padj",
    ]

    rna_clean = df[keep_cols].copy()

    # Rename the main row identifier column
    rna_clean = rna_clean.rename(columns={"Unnamed: 0": "locus_tag"})

    # Convert pvalue and padj to numeric
    rna_clean["pvalue"] = pd.to_numeric(rna_clean["pvalue"], errors="coerce")
    rna_clean["padj"] = pd.to_numeric(rna_clean["padj"], errors="coerce")

    # Check missing values in key statistical columns
    important_cols = ["baseMean", "log2FoldChange", "lfcSE", "stat", "pvalue", "padj"]
    missing_counts = rna_clean[important_cols].isna().sum()
    print("Missing values in main RNA/stat columns:")
    print(missing_counts)

    # Save cleaned output
    rna_clean.to_csv(output_path, index=False)

    # Print quick confirmation
    print(f"\nSaved cleaned RNA-seq file to: {output_path}")
    print("\nPreview of cleaned data:")
    print(
        rna_clean[
            ["locus_tag", "symbol", "geneName", "baseMean", "log2FoldChange", "padj"]
        ].head()
    )


if __name__ == "__main__":
    main()