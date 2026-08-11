import streamlit as st
import pandas as pd
import plotly.express as px
from modules.preprocessing import validate_data, clean_data
from modules.failure_detection import (
    add_failure_modes,
    get_failure_summary
)
from modules.insights import generate_insights

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FailSense AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)
# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "data" not in st.session_state:
    st.session_state.data = None

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background-color: #f7f9fc;
    }

    /* Main title */
    .main-title {
        font-size: 42px;
        font-weight: 700;
        color: #172033;
        margin-bottom: 5px;
    }

    /* Subtitle */
    .subtitle {
        font-size: 18px;
        color: #64748b;
        margin-bottom: 25px;
    }

    /* Cards */
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e5e7eb;
        box-shadow: 0px 3px 10px rgba(0, 0, 0, 0.05);
    }

    /* Section heading */
    .section-title {
        font-size: 25px;
        font-weight: 650;
        color: #172033;
        margin-top: 20px;
        margin-bottom: 10px;
    }

    /* Small text */
    .small-text {
        color: #64748b;
        font-size: 14px;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## ⚙️ FailSense AI")

    st.markdown(
        "### Intelligent Field Returns Failure Analysis"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "📊 Dashboard",
            "📤 Upload Data",
            "⚠️ Failure Modes",
            "📈 Trends",
            "🔍 Evidence Explorer",
            "💡 AI Insights",
            "📄 Report"
        ]
    )

    st.divider()

    st.markdown("### About")

    st.caption(
        "FailSense AI helps engineering and field-service "
        "teams identify recurring product failure patterns "
        "from service data."
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">FailSense AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Field Returns Failure Analysis'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------
if page == "📊 Dashboard":

    if "data" in st.session_state and st.session_state.data is not None:

        data = st.session_state.data

        st.success("✅ Dataset loaded successfully")

        total_records = len(data)
        product_models = data["Product Model"].nunique()

        if "Failure Mode" in data.columns:
            failure_modes = data["Failure Mode"].nunique()
            affected_records = len(data[data["Failure Mode"].notna()])
        else:
            failure_modes = 0
            affected_records = 0

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Records", total_records)

        with col2:
            st.metric("Failure Modes", failure_modes)

        with col3:
            st.metric("Product Models", product_models)

        with col4:
            st.metric("Affected Records", affected_records)

    else:

        st.warning("Please upload a CSV file first.")

        st.markdown(
            '<div class="section-title">📊 Analysis Dashboard</div>',
            unsafe_allow_html=True
        )

        st.info(
            "Upload a service dataset to start failure analysis."
        )


    
    # Empty chart area
    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            '<div class="section-title">'
            'Failure Distribution'
            '</div>',
            unsafe_allow_html=True
        )

        st.info(
            "Failure distribution will appear here "
            "after data analysis."
        )

    with col2:

        st.markdown(
            '<div class="section-title">'
            'Failure Trends'
            '</div>',
            unsafe_allow_html=True
        )

        st.info(
            "Failure trends will appear here "
            "after data analysis."
        )


# --------------------------------------------------
# UPLOAD DATA
# --------------------------------------------------

elif page == "📤 Upload Data":

    st.markdown(
        '<div class="section-title">📤 Upload Service Data</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Upload a CSV file containing field-service "
        "or repair records."
    )

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            # Read CSV
            data = pd.read_csv(uploaded_file)
            st.session_state.data = data
            st.success(
                "✅ CSV file uploaded successfully!"
            )

            # Validate required columns
            missing_columns = validate_data(data)

            if missing_columns:

                st.error(
                    "❌ Required columns are missing:"
                )

                for column in missing_columns:
                    st.write(f"- {column}")

                st.warning(
                    "Please check your CSV column names."
                )

            else:

                st.success(
                    "✅ All required columns are present."
                )

                # Clean the data
                data = clean_data(data)

                # Detect failure modes
                data = add_failure_modes(data)

                # Save data in session
                st.session_state.data = data
                st.session_state.analysis_done = True

                st.success(
                    "✅ Data preprocessing and failure "
                    "detection completed!"
                )

                # Dataset information
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Total Records",
                        len(data)
                    )

                with col2:
                    st.metric(
                        "Product Models",
                        data["Product Model"].nunique()
                    )

                with col3:
                    st.metric(
                        "Failure Modes",
                        data["Failure Mode"].nunique()
                    )

                st.markdown("### Dataset Preview")

                st.dataframe(
                    data,
                    use_container_width=True
                )

                st.markdown("### Detected Failure Modes")

                summary = get_failure_summary(data)

                st.dataframe(
                    summary,
                    use_container_width=True
                )

        except Exception as error:

            st.error(
                f"❌ Unable to process the CSV file: {error}"
            )

    else:

        st.info(
            "Upload your CSV file to begin analysis."
        )

    

   

# --------------------------------------------------
# FAILURE MODES
# --------------------------------------------------

elif page == "⚠️ Failure Modes":

    st.markdown(
        '<div class="section-title">'
        '⚠️ Failure Modes'
        '</div>',
        unsafe_allow_html=True
    )

    if st.session_state.data is None:

        st.warning(
            "Please upload a CSV file first."
        )

    else:

        data = st.session_state.data

        summary = get_failure_summary(data)

        st.write(
            "The following failure modes were detected "
            "from the service records."
        )

        # Display failure cards
        for _, row in summary.iterrows():

            failure_mode = row["Failure Mode"]
            count = row["Count"]

            st.metric(
                label=failure_mode,
                value=f"{count} records"
            )

        st.markdown("### Failure Distribution")

        # Create chart
        fig = px.bar(
            summary,
            x="Failure Mode",
            y="Count",
            title="Failure Mode Frequency",
            text="Count"
        )

        fig.update_layout(
            xaxis_title="Failure Mode",
            yaxis_title="Number of Records"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# --------------------------------------------------
# TRENDS
# --------------------------------------------------

elif page == "📈 Trends":

    st.markdown(
        '<div class="section-title">📈 Failure Trends</div>',
        unsafe_allow_html=True
    )

    if st.session_state.data is None:

        st.warning("Please upload a CSV file first.")

    else:

        data = st.session_state.data.copy()

        # Make sure date is in correct format
        data["Service Date"] = pd.to_datetime(
            data["Service Date"],
            errors="coerce"
        )

        # Remove invalid dates
        trend_data = data.dropna(
            subset=["Service Date"]
        )

        if len(trend_data) == 0:

            st.error(
                "No valid service dates were found in the CSV."
            )

        else:

            # Group records by month and failure mode
            trend = (
                trend_data
                .groupby([
                    pd.Grouper(
                        key="Service Date",
                        freq="ME"
                    ),
                    "Failure Mode"
                ])
                .size()
                .reset_index(name="Count")
            )

            st.markdown("### Failure Frequency Over Time")

            fig = px.line(
                trend,
                x="Service Date",
                y="Count",
                color="Failure Mode",
                markers=True,
                title="Failure Trends Over Time"
            )

            fig.update_layout(
                xaxis_title="Service Date",
                yaxis_title="Number of Failures"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("### Trend Data")

            st.dataframe(
                trend,
                use_container_width=True
            )
# --------------------------------------------------
# EVIDENCE EXPLORER
# --------------------------------------------------

elif page == "🔍 Evidence Explorer":

    st.markdown(
        '<div class="section-title">'
        '🔍 Evidence Explorer'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Explore service records supporting each "
        "detected failure pattern."
    )

    if st.session_state.data is None:

        st.warning("Please upload a CSV file first.")

    else:

        data = st.session_state.data

        failure_modes = sorted(
            data["Failure Mode"].unique()
        )

        selected_mode = st.selectbox(
            "Select a failure mode",
            failure_modes
        )

        evidence = data[
            data["Failure Mode"] == selected_mode
        ]

        st.success(
            f"{len(evidence)} service records found "
            f"for {selected_mode}"
        )

        st.dataframe(
            evidence[
                [
                    "Product Model",
                    "Serial Range",
                    "Service Date",
                    "Symptom Description",
                    "Repair/Fix Information",
                    "Failure Mode"
                ]
            ],
            use_container_width=True
        )

# --------------------------------------------------
# AI INSIGHTS
# --------------------------------------------------


elif page == "💡 AI Insights":

    st.markdown(
        '<div class="section-title">'
        '💡 AI-Assisted Insights'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Engineering investigation suggestions "
        "based on detected failure patterns."
    )

    if st.session_state.data is None:

        st.warning(
            "Please upload a CSV file first."
        )

    else:

        data = st.session_state.data

        insights = generate_insights(data)

        st.success(
            "✅ Analysis completed successfully."
        )

        st.markdown("### 🔎 Key Findings")

        for i, insight in enumerate(insights, start=1):

            st.info(
                f"**Insight {i}:** {insight}"
            )

        st.markdown("### 📊 Failure Summary")

        summary = (
            data["Failure Mode"]
            .value_counts()
            .reset_index()
        )

        summary.columns = [
            "Failure Mode",
            "Count"
        ]

        st.dataframe(
            summary,
            use_container_width=True
        )

# --------------------------------------------------
# REPORT
# --------------------------------------------------

elif page == "📄 Report":

    st.markdown(
        '<div class="section-title">'
        '📄 Engineering Report'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Generate an engineering analysis report "
        "containing failure modes, trends, evidence "
        "and insights."
    )

    if st.session_state.data is None:

        st.warning(
            "Please upload a CSV file first."
        )

    else:

        data = st.session_state.data

        if st.button(
            "📄 Generate Report",
            type="primary"
        ):

            # Failure summary
            summary = (
                data["Failure Mode"]
                .value_counts()
                .reset_index()
            )

            summary.columns = [
                "Failure Mode",
                "Count"
            ]

            # Generate insights
            insights = generate_insights(data)

            # Build report text
            report = ""

            report += "FAILSENSE AI - ENGINEERING ANALYSIS REPORT\n"
            report += "=" * 55
            report += "\n\n"

            report += "1. DATASET SUMMARY\n"
            report += "-" * 30
            report += "\n"

            report += (
                f"Total service records: {len(data)}\n"
            )

            report += (
                f"Product models: "
                f"{data['Product Model'].nunique()}\n"
            )

            report += (
                f"Failure modes detected: "
                f"{data['Failure Mode'].nunique()}\n\n"
            )

            report += "2. FAILURE MODES\n"
            report += "-" * 30
            report += "\n"

            for _, row in summary.iterrows():

                report += (
                    f"{row['Failure Mode']}: "
                    f"{row['Count']} records\n"
                )

            report += "\n"

            report += "3. ENGINEERING INSIGHTS\n"
            report += "-" * 30
            report += "\n"

            for insight in insights:

                report += f"- {insight}\n"

            report += "\n"

            report += "4. REPRESENTATIVE EVIDENCE\n"
            report += "-" * 30
            report += "\n"

            evidence_columns = [
                "Product Model",
                "Service Date",
                "Symptom Description",
                "Failure Mode"
            ]

            evidence = data[
                evidence_columns
            ].head(10)

            for _, row in evidence.iterrows():

                report += (
                    f"Product: {row['Product Model']}\n"
                )

                report += (
                    f"Date: {row['Service Date']}\n"
                )

                report += (
                    f"Symptom: "
                    f"{row['Symptom Description']}\n"
                )

                report += (
                    f"Failure Mode: "
                    f"{row['Failure Mode']}\n"
                )

                report += "\n"

            report += "=" * 55
            report += "\nGenerated by FailSense AI"

            st.success(
                "✅ Engineering report generated!"
            )

            st.download_button(
                label="⬇️ Download Report",
                data=report,
                file_name="failsense_engineering_report.txt",
                mime="text/plain"
            )

            st.markdown("### Report Preview")

            st.text_area(
                "Generated Report",
                report,
                height=500
            )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    "<center>"
    "<small>"
    "FailSense AI • IntelliForge • Hackathon MVP"
    "</small>"
    "</center>",
    unsafe_allow_html=True
)