import pandas as pd


def main() -> None:
    # File paths
    input_path = "data/raw/proteomics_lowmg_vs_highmg.csv"
    output_path = "data/cleaned/proteomics_cleaned.csv"

    # Load raw data
    df = pd.read_csv(input_path)

    # Keep only the first-pass WT-focused columns
    keep_cols = [
        "protein",
        "gene_name",
        "description",
        "imputed",
        "imputed_wt",
        "imputed_wt_ctr",
        "log2_foldchange",
        "foldchange",
        "average_expression",
        "proportional_expression",
        "p_value",
        "adj_p_value",
        "limma_t_statistic",
        "limma_B_statistic",
        "normalization",
        "abundance_lon_1",
        "abundance_lon_2",
        "abundance_lon_3",
        "abundance_wt_ctr_1",
        "abundance_wt_ctr_2",
        "abundance_wt_ctr_3",
    ]

    prot_clean = df[keep_cols].copy()

    # Main columns to check for missing values
    important_cols = [
        "log2_foldchange",
        "foldchange",
        "p_value",
        "adj_p_value",
        "abundance_lon_1",
        "abundance_lon_2",
        "abundance_lon_3",
        "abundance_wt_ctr_1",
        "abundance_wt_ctr_2",
        "abundance_wt_ctr_3",
    ]

    missing_counts = prot_clean[important_cols].isna().sum()
    print("Missing values in main WT comparison/stat columns:")
    print(missing_counts)

    # Save cleaned output
    prot_clean.to_csv(output_path, index=False)

    # Print quick confirmation
    print(f"\nSaved cleaned proteomics file to: {output_path}")
    print("\nPreview of cleaned data:")
    print(
        prot_clean[
            [
                "protein",
                "gene_name",
                "log2_foldchange",
                "foldchange",
                "adj_p_value",
            ]
        ].head()
    )


if __name__ == "__main__":
    main()