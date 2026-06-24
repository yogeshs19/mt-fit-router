import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MT Fit Router",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 MT Fit Router")
st.caption("Mock UI for Challenge 2 – Translation Provider Selection Engine")

st.info(
    "This is a mock evaluation dashboard. Provider A, B, and C are sample providers. "
    "The same structure can later be connected to real MT/LLM APIs."
)

# -----------------------------
# Mock provider registry
# -----------------------------

provider_registry = pd.DataFrame([
    {
        "Provider": "Provider A",
        "Mode": "Mock/API ready",
        "Best For": "Documentation, low cost",
        "UI Quality": 7,
        "Doc Quality": 9,
        "Japanese Quality": 7,
        "Placeholder Safety": 7,
        "DNT Safety": 6,
        "Privacy": 8,
        "Cost": 9,
        "Latency": 7,
        "Status": "Available"
    },
    {
        "Provider": "Provider B",
        "Mode": "Mock/API ready",
        "Best For": "UI, Japanese, placeholders",
        "UI Quality": 9,
        "Doc Quality": 7,
        "Japanese Quality": 9,
        "Placeholder Safety": 9,
        "DNT Safety": 9,
        "Privacy": 8,
        "Cost": 6,
        "Latency": 8,
        "Status": "Available"
    },
    {
        "Provider": "Provider C",
        "Mode": "Mock/API ready",
        "Best For": "Balanced and faster output",
        "UI Quality": 8,
        "Doc Quality": 8,
        "Japanese Quality": 8,
        "Placeholder Safety": 8,
        "DNT Safety": 8,
        "Privacy": 7,
        "Cost": 8,
        "Latency": 9,
        "Status": "Available"
    }
])

comparison_table = pd.DataFrame([
    {"Criteria": "Japanese quality", "Weight": "20%", "Provider A": 7, "Provider B": 9, "Provider C": 8},
    {"Criteria": "UI quality", "Weight": "20%", "Provider A": 7, "Provider B": 9, "Provider C": 8},
    {"Criteria": "Placeholder safety", "Weight": "20%", "Provider A": 7, "Provider B": 9, "Provider C": 8},
    {"Criteria": "DNT safety", "Weight": "15%", "Provider A": 6, "Provider B": 9, "Provider C": 8},
    {"Criteria": "Privacy", "Weight": "10%", "Provider A": 8, "Provider B": 8, "Provider C": 7},
    {"Criteria": "Cost", "Weight": "10%", "Provider A": 9, "Provider B": 6, "Provider C": 8},
    {"Criteria": "Latency", "Weight": "5%", "Provider A": 7, "Provider B": 8, "Provider C": 9},
    {"Criteria": "Final score", "Weight": "100%", "Provider A": 73, "Provider B": 88, "Provider C": 82}
])

run_log = pd.DataFrame([
    {
        "Run ID": "RUN-001",
        "Date/Time": "24-Jun 20:10",
        "Source Lang": "EN",
        "Target Lang": "JA",
        "Content Type": "UI",
        "Provider": "Provider A",
        "Test Set": "UI-50",
        "Avg QE Score": 0.72,
        "Placeholder Pass %": "82%",
        "DNT Pass %": "76%",
        "Avg Latency": "1.8s",
        "Cost Estimate": "Low",
        "Human Review": "Yes",
        "Status": "Not selected"
    },
    {
        "Run ID": "RUN-002",
        "Date/Time": "24-Jun 20:12",
        "Source Lang": "EN",
        "Target Lang": "JA",
        "Content Type": "UI",
        "Provider": "Provider B",
        "Test Set": "UI-50",
        "Avg QE Score": 0.86,
        "Placeholder Pass %": "98%",
        "DNT Pass %": "95%",
        "Avg Latency": "2.2s",
        "Cost Estimate": "Medium",
        "Human Review": "Yes",
        "Status": "Selected"
    },
    {
        "Run ID": "RUN-003",
        "Date/Time": "24-Jun 20:14",
        "Source Lang": "EN",
        "Target Lang": "JA",
        "Content Type": "UI",
        "Provider": "Provider C",
        "Test Set": "UI-50",
        "Avg QE Score": 0.80,
        "Placeholder Pass %": "91%",
        "DNT Pass %": "88%",
        "Avg Latency": "1.4s",
        "Cost Estimate": "Low",
        "Human Review": "Yes",
        "Status": "Backup"
    }
])

segment_log = pd.DataFrame([
    {
        "String ID": "login.timeout",
        "Source": "Session expires in {0} minutes",
        "Provider": "Provider B",
        "Output Status": "Good",
        "QE Score": 0.91,
        "Placeholder Check": "Pass",
        "DNT Check": "Pass",
        "Decision": "Accept"
    },
    {
        "String ID": "delete.confirm",
        "Source": "Click DELETE to continue",
        "Provider": "Provider B",
        "Output Status": "Review",
        "QE Score": 0.82,
        "Placeholder Check": "Pass",
        "DNT Check": "Pass",
        "Decision": "Human review"
    },
    {
        "String ID": "cpu.warning",
        "Source": "CPU usage is above threshold",
        "Provider": "Provider B",
        "Output Status": "Good",
        "QE Score": 0.88,
        "Placeholder Check": "Pass",
        "DNT Check": "Pass",
        "Decision": "Accept"
    },
    {
        "String ID": "path.info",
        "Source": "File saved in /opt/logs",
        "Provider": "Provider B",
        "Output Status": "Review",
        "QE Score": 0.79,
        "Placeholder Check": "Pass",
        "DNT Check": "Pass",
        "Decision": "Human review"
    }
])

# -----------------------------
# Sidebar input form
# -----------------------------

st.sidebar.header("New Evaluation")

source_lang = st.sidebar.selectbox("Source language", ["EN"], index=0)
target_lang = st.sidebar.selectbox("Target language", ["JA", "DE", "FR", "ES", "KO"], index=0)
content_type = st.sidebar.selectbox("Content type", ["UI", "Documentation", "Release Notes", "Support KB"], index=0)
priority = st.sidebar.selectbox("Priority", ["Quality", "Cost", "Speed", "Balanced"], index=0)
risk_level = st.sidebar.selectbox("Risk level", ["Low", "Medium", "High"], index=2)
placeholder_sensitivity = st.sidebar.selectbox("Placeholder sensitivity", ["Low", "Medium", "High"], index=2)
dnt_sensitivity = st.sidebar.selectbox("DNT sensitivity", ["Low", "Medium", "High"], index=2)
privacy_level = st.sidebar.selectbox("Privacy level", ["Public", "Internal", "Confidential"], index=1)
test_set = st.sidebar.selectbox("Test set", ["UI-50", "DOC-100", "RN-25"], index=0)

run_button = st.sidebar.button("Run Evaluation")

# -----------------------------
# Main tabs
# -----------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. New Evaluation",
    "2. Provider Registry",
    "3. Evaluation Dashboard",
    "4. Provider Comparison",
    "5. Evaluation Logs"
])

with tab1:
    st.subheader("New Evaluation")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**Language and Content**")
        st.write(f"Source language: **{source_lang}**")
        st.write(f"Target language: **{target_lang}**")
        st.write(f"Content type: **{content_type}**")
        st.write(f"Test set: **{test_set}**")

    with col2:
        st.write("**Business Priority**")
        st.write(f"Priority: **{priority}**")
        st.write(f"Risk level: **{risk_level}**")
        st.write(f"Privacy level: **{privacy_level}**")

    with col3:
        st.write("**Localization Risk**")
        st.write(f"Placeholder sensitivity: **{placeholder_sensitivity}**")
        st.write(f"DNT sensitivity: **{dnt_sensitivity}**")
        st.write("Human review allowed: **Yes**")

    if run_button:
        st.success("Evaluation completed. Provider B is recommended for this mock run.")
    else:
        st.warning("Use the sidebar and click Run Evaluation to simulate the provider selection flow.")

with tab2:
    st.subheader("Provider Registry")

    st.write(
        "This screen shows available providers and their capability scores. "
        "For MVP, the providers are mock providers. Later, they can be replaced with real API adapters."
    )

    st.dataframe(provider_registry, use_container_width=True)

with tab3:
    st.subheader("Evaluation Dashboard")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Recommended Provider", "Provider B")
    col2.metric("Confidence Score", "88%")
    col3.metric("Backup Provider", "Provider C")
    col4.metric("Human Review", "Required")
    col5.metric("Auto-publish", "No")

    st.markdown("### Recommendation Reason")
    st.write(
        "Provider B is recommended because this job is Japanese UI content with high placeholder "
        "and DNT sensitivity. Provider B scored highest for Japanese quality, UI quality, "
        "placeholder safety, and DNT handling."
    )

    st.markdown("### Final Recommendation")
    recommendation = pd.DataFrame([
        {"Recommendation": "Recommended provider", "Result": "Provider B"},
        {"Recommendation": "Backup provider", "Result": "Provider C"},
        {"Recommendation": "Human PE required", "Result": "Yes"},
        {"Recommendation": "Auto-publish allowed", "Result": "No"},
        {"Recommendation": "Reason", "Result": "Best score for JA UI + placeholder/DNT safety"}
    ])
    st.dataframe(recommendation, use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Provider Comparison")

    st.write(
        "This screen compares providers using weighted criteria. "
        "The highest score becomes the recommended provider, and the second-best provider becomes the backup."
    )

    st.dataframe(comparison_table, use_container_width=True, hide_index=True)

    st.markdown("### Explainability View")

    explainability = pd.DataFrame([
        {"Decision Factor": "Target language", "Tool Finding": "Japanese quality score is weighted strongly."},
        {"Decision Factor": "Content type", "Tool Finding": "UI strings need concise and controlled output."},
        {"Decision Factor": "Placeholder risk", "Tool Finding": "High sensitivity, so placeholder safety is important."},
        {"Decision Factor": "DNT risk", "Tool Finding": "High sensitivity, so protected-token handling is important."},
        {"Decision Factor": "Cost", "Tool Finding": "Considered, but quality is the main priority."},
        {"Decision Factor": "Latency", "Tool Finding": "Considered, but not higher than quality and DNT safety."},
        {"Decision Factor": "Final decision", "Tool Finding": "Provider B selected. Provider C kept as backup."}
    ])
    st.dataframe(explainability, use_container_width=True, hide_index=True)

with tab5:
    st.subheader("Evaluation Logs")

    log_tab1, log_tab2 = st.tabs(["Run-level evaluation log", "Segment-level test log"])

    with log_tab1:
        st.write("This compares all providers tested for the same translation job.")
        st.dataframe(run_log, use_container_width=True, hide_index=True)

    with log_tab2:
        st.write("This gives string-level proof for the selected provider.")
        st.dataframe(segment_log, use_container_width=True, hide_index=True)

    st.download_button(
        label="Download Run-level Log CSV",
        data=run_log.to_csv(index=False).encode("utf-8"),
        file_name="run_level_evaluation_log.csv",
        mime="text/csv"
    )

    st.download_button(
        label="Download Segment-level Log CSV",
        data=segment_log.to_csv(index=False).encode("utf-8"),
        file_name="segment_level_test_log.csv",
        mime="text/csv"
    )