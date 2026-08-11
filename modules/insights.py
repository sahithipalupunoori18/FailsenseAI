def generate_insights(df):

    insights = []

    if df is None or len(df) == 0:
        return insights

    failure_counts = df["Failure Mode"].value_counts()

    most_common_failure = failure_counts.index[0]
    most_common_count = failure_counts.iloc[0]

    insights.append(
        f"The most frequently reported failure is "
        f"{most_common_failure}, with "
        f"{most_common_count} service records."
    )

    product_counts = df["Product Model"].value_counts()

    most_affected_product = product_counts.index[0]
    product_count = product_counts.iloc[0]

    insights.append(
        f"{most_affected_product} has the highest number "
        f"of service records ({product_count})."
    )

    total_records = len(df)

    percentage = (
        most_common_count / total_records
    ) * 100

    insights.append(
        f"{most_common_failure} represents "
        f"{percentage:.1f}% of all analyzed service records."
    )

    insights.append(
        f"Recommended investigation: investigate the "
        f"common causes associated with {most_common_failure}."
    )

    return insights