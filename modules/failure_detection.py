import pandas as pd


# Keywords used to identify common failure modes
FAILURE_KEYWORDS = {

    "POWER FAILURE": [
        "no power",
        "not power",
        "won't start",
        "will not start",
        "does not start",
        "doesn't start",
        "not turn on",
        "does not turn on",
        "no electricity",
        "power button",
        "power board",
        "power connection"
    ],

    "DISPLAY FAILURE": [
        "display",
        "screen",
        "blank screen",
        "black screen",
        "screen flicker",
        "flickering",
        "display panel",
        "display cable"
    ],

    "OVERHEATING": [
        "overheat",
        "overheating",
        "very hot",
        "high temperature",
        "temperature warning",
        "cooling fan",
        "cooling system"
    ],

    "BATTERY FAILURE": [
        "battery",
        "does not hold charge",
        "not holding charge",
        "drains quickly",
        "battery drains",
        "charging is not working",
        "charging problem"
    ]
}


def detect_failure_mode(text):
    """
    Detect a failure mode from the service record text.
    """

    text = str(text).lower()

    # Check each failure category
    for failure_mode, keywords in FAILURE_KEYWORDS.items():

        for keyword in keywords:

            if keyword in text:
                return failure_mode

    # If no category matches
    return "OTHER"


def add_failure_modes(df):
    """
    Add a Failure Mode column to the dataset.
    """

    df = df.copy()

    df["Failure Mode"] = df["Analysis Text"].apply(
        detect_failure_mode
    )

    return df


def get_failure_summary(df):
    """
    Count how many records belong to each failure mode.
    """

    summary = (
        df["Failure Mode"]
        .value_counts()
        .reset_index()
    )

    summary.columns = [
        "Failure Mode",
        "Count"
    ]

    return summary