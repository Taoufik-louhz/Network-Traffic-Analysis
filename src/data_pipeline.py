from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "UNSW_NB15_training-set.csv"


def load_data():
    """Load the UNSW-NB15 training dataset."""
    df = pd.read_csv(DATA_PATH)
    return df
    
def check_data_quality(df):
    """Check missing values, duplicate rows, and data dimensions."""

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    print("\nData Quality Report")
    print("-------------------")
    print("Missing values:", missing_values)
    print("Duplicate rows:", duplicate_rows)
    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

def clean_data(df):
    """Prepare network traffic data for analysis."""

    df = df.copy()

    # Remove exact duplicate records, if any
    df = df.drop_duplicates()

    # Check that traffic labels are valid
    df = df[df["label"].isin([0, 1])]

    # Check that duration, packets, and bytes are non-negative
    numeric_columns = ["dur", "spkts", "dpkts", "sbytes", "dbytes"]

    for column in numeric_columns:
        df = df[df[column] >= 0]

    return df
    
if __name__ == "__main__":
    df = load_data()

    print("Dataset loaded successfully!")
    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])
    
    check_data_quality(df)

        # Clean the dataset
    cleaned_df = clean_data(df)

    print("\nData Cleaning Results")
    print("---------------------")
    print("Rows before cleaning:", len(df))
    print("Rows after cleaning:", len(cleaned_df))
    print("Rows removed:", len(df) - len(cleaned_df))

        # Save the cleaned dataset
    OUTPUT_PATH = PROJECT_DIR / "data" / "UNSW_NB15_cleaned.csv"

    cleaned_df.to_csv(OUTPUT_PATH, index=False)

    print("\nCleaned dataset saved successfully!")
    print("Output file:", OUTPUT_PATH)