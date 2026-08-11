import pandas as pd


# Required columns from the FailSense AI dataset
REQUIRED_COLUMNS = [
    "Product Model",
    "Serial Range",
    "Service Date",
    "Symptom Description",
    "Repair/Fix Information"
]


def validate_data(df):
    """
    Check whether the uploaded CSV contains
    all required columns.
    """

    missing_columns = []

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            missing_columns.append(column)

    return missing_columns


def clean_data(df):
    """
    Clean and standardize the service data.
    """

    # Create a copy so the original data is not changed
    df = df.copy()

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Remove leading/trailing spaces from text columns
    text_columns = [
        "Product Model",
        "Serial Range",
        "Symptom Description",
        "Repair/Fix Information"
    ]

    for column in text_columns:

        if column in df.columns:
            df[column] = (
                df[column]
                .fillna("")
                .astype(str)
                .str.strip()
            )

    # Convert service date into proper date format
    if "Service Date" in df.columns:

        df["Service Date"] = pd.to_datetime(
            df["Service Date"],
            errors="coerce"
        )

    # Remove completely empty rows
    df = df.dropna(
        how="all"
    )

    # Create combined text for NLP analysis
    df["Analysis Text"] = (
        df["Symptom Description"].fillna("")
        + " "
        + df["Repair/Fix Information"].fillna("")
    )

    return df