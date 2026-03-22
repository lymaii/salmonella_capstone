import pandas as pd


def main() -> None:
    # File paths
    input_path = "data/raw/metabolomics_lowmg_vs_highmg.csv"
    output_path = "data/cleaned/metabolomics_cleaned.csv"

    # Load raw data
    df = pd.read_csv(input_path)

    # Rename unclear first column
    df = df.rename(columns={"Unnamed: 0": "metabolite"})

    # Remove the extra label row
    df = df[df["metabolite"] != "Label"].copy()

    # Columns used for the main comparison
    low_mg_cols = ["B4_1", "B4_2", "B4_3"]
    high_mg_cols = ["B1_1", "B1_2", "B1_3"]
    value_cols = low_mg_cols + high_mg_cols

    # Convert measurement columns to numeric
    for col in value_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Check for missing values after conversion
    missing_counts = df[value_cols].isna().sum()
    print("Missing values after numeric conversion:")
    print(missing_counts)

    # Create summary columns
    df["mean_lowMg"] = df[low_mg_cols].mean(axis=1)
    df["mean_highMg"] = df[high_mg_cols].mean(axis=1)
    df["difference_low_minus_high"] = df["mean_lowMg"] - df["mean_highMg"]

    # Save cleaned output
    df.to_csv(output_path, index=False)

    # Print quick confirmation
    print(f"\nSaved cleaned metabolomics file to: {output_path}")
    print("\nPreview of cleaned data:")
    print(
        df[
            [
                "metabolite",
                "mean_lowMg",
                "mean_highMg",
                "difference_low_minus_high",
            ]
        ].head()
    )


if __name__ == "__main__":
    main()