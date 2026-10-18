
import streamlit as st
import pandas as pd
from pathlib import Path

# Dashboard configuration
st.set_page_config(
    page_title="Network Traffic Dashboard",
    layout="wide"
)

# Dataset location
DATA_PATH = Path(__file__).resolve().parent / "data" / "UNSW_NB15_cleaned.csv"

# Load the cleaned dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# Dashboard title
st.title("Network Traffic Analysis Dashboard")
st.write("UNSW-NB15 Dataset - Network Traffic Analysis")

# Main statistics
normal_count = (df["label"] == 0).sum()
attack_count = (df["label"] == 1).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(df):,}")
col2.metric("Normal Traffic", f"{normal_count:,}")
col3.metric("Attack Traffic", f"{attack_count:,}")

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head(10))

import plotly.express as px

# Traffic distribution
st.subheader("Normal vs Attack Traffic")

traffic_counts = pd.DataFrame({
    "Traffic Type": ["Normal", "Attack"],
    "Count": [normal_count, attack_count]
})

fig = px.pie(
    traffic_counts,
    names="Traffic Type",
    values="Count",
    title="Network Traffic Distribution",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

# Attack categories analysis
st.subheader("Attack Categories Distribution")

# Select only attack traffic
attacks_df = df[df["label"] == 1]

# Count each attack category
attack_counts = (
    attacks_df["attack_cat"]
    .value_counts()
    .reset_index()
)

attack_counts.columns = ["Attack Category", "Count"]

# Create interactive bar chart
fig_attacks = px.bar(
    attack_counts,
    x="Attack Category",
    y="Count",
    title="Distribution of Network Attack Categories",
    color="Count",
    color_continuous_scale="Blues"
)

fig_attacks.update_layout(
    xaxis_title="Attack Category",
    yaxis_title="Number of Attacks"
)

st.plotly_chart(fig_attacks, use_container_width=True)


# Protocol distribution analysis
st.subheader("Network Protocol Distribution")

# Interactive filter
top_n = st.selectbox(
    "Select number of protocols to display:",
    [5, 10, 20],
    index=1
)

# Count most common protocols
protocol_counts = (
    df["proto"]
    .value_counts()
    .head(top_n)
    .reset_index()
)

protocol_counts.columns = ["Protocol", "Count"]

# Interactive bar chart
fig_protocols = px.bar(
    protocol_counts,
    x="Protocol",
    y="Count",
    title=f"Top {top_n} Network Protocols",
    color="Count",
    color_continuous_scale="Blues"
)

st.plotly_chart(
    fig_protocols,
    use_container_width=True
)


# Interactive traffic duration analysis
st.subheader("Traffic Duration Analysis")

traffic_filter = st.selectbox(
    "Select traffic type:",
    ["All Traffic", "Normal Traffic", "Attack Traffic"]
)

# Apply selected filter
if traffic_filter == "Normal Traffic":
    duration_df = df[df["label"] == 0].copy()
elif traffic_filter == "Attack Traffic":
    duration_df = df[df["label"] == 1].copy()
else:
    duration_df = df.copy()

# Exclude extreme durations for visualization only
duration_limit = duration_df["dur"].quantile(0.99)
duration_df = duration_df[duration_df["dur"] <= duration_limit]

# Sample data to keep dashboard responsive
if len(duration_df) > 10000:
    duration_df = duration_df.sample(
        n=10000,
        random_state=42
    )

# Create interactive histogram
fig_duration = px.histogram(
    duration_df,
    x="dur",
    nbins=50,
    title=f"Connection Duration - {traffic_filter}",
    labels={"dur": "Connection Duration (seconds)"}
)

fig_duration.update_layout(
    yaxis_title="Number of Connections"
)

st.plotly_chart(fig_duration, use_container_width=True)

st.caption(
    "For visualization only: durations above the 99th percentile "
    "are excluded and up to 10,000 records are sampled."
)


# Packet comparison between normal and attack traffic
st.subheader("Packet Analysis")

# Calculate median packet counts
packet_stats = (
    df.groupby("label")[["spkts", "dpkts"]]
    .median()
    .reset_index()
)

packet_stats["Traffic Type"] = packet_stats["label"].map({
    0: "Normal",
    1: "Attack"
})

# Prepare data for visualization
packet_plot = packet_stats.melt(
    id_vars="Traffic Type",
    value_vars=["spkts", "dpkts"],
    var_name="Packet Type",
    value_name="Median Packets"
)

# Create interactive comparison chart
fig_packets = px.bar(
    packet_plot,
    x="Traffic Type",
    y="Median Packets",
    color="Packet Type",
    barmode="group",
    title="Median Packet Counts: Normal vs Attack",
    text="Median Packets"
)

st.plotly_chart(fig_packets, use_container_width=True)


# Data volume comparison
st.subheader("Data Volume Analysis")

# Calculate median bytes
bytes_stats = (
    df.groupby("label")[["sbytes", "dbytes"]]
    .median()
    .reset_index()
)

bytes_stats["Traffic Type"] = bytes_stats["label"].map({
    0: "Normal",
    1: "Attack"
})

# Prepare data for visualization
bytes_plot = bytes_stats.melt(
    id_vars="Traffic Type",
    value_vars=["sbytes", "dbytes"],
    var_name="Data Type",
    value_name="Median Bytes"
)

# Create interactive bar chart
fig_bytes = px.bar(
    bytes_plot,
    x="Traffic Type",
    y="Median Bytes",
    color="Data Type",
    barmode="group",
    title="Median Data Volume: Normal vs Attack",
    text="Median Bytes"
)

st.plotly_chart(fig_bytes, use_container_width=True)


# Machine Learning model comparison
st.subheader("Machine Learning Model Comparison")

st.write(
    "Comparison of classification models evaluated "
    "on the same 20% held-out test dataset."
)


# Load model results automatically from CSV
model_results_path = (
    Path(__file__).resolve().parent
    / "reports"
    / "model_results.csv"
)

model_results = pd.read_csv(model_results_path)


# Display interactive comparison chart
fig_models = px.bar(
    model_results,
    x="Model",
    y="Accuracy (%)",
    color="Model",
    text="Accuracy (%)",
    title="Classification Model Accuracy Comparison"
)

fig_models.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

fig_models.update_layout(
    yaxis_range=[0, 105],
    showlegend=False
)

st.plotly_chart(fig_models, use_container_width=True)


# Identify the best-performing model automatically
best_model = model_results.loc[
    model_results["Accuracy (%)"].idxmax()
]

st.success(
    f"Best Model: {best_model['Model']} "
    f"with {best_model['Accuracy (%)']:.2f}% test accuracy."
)


import plotly.graph_objects as go

# Random Forest confusion matrix results from the notebook
st.subheader("Random Forest Confusion Matrix")


# Load Confusion Matrix automatically from CSV
cm_path = (
    Path(__file__).resolve().parent
    / "reports"
    / "confusion_matrix.csv"
)

cm_df = pd.read_csv(cm_path, index_col=0)

# Convert the matrix to a list for Plotly
cm_values = cm_df.values.tolist()


fig_cm = go.Figure(
    data=go.Heatmap(
        z=cm_values,
        x=["Predicted Normal", "Predicted Attack"],
        y=["Actual Normal", "Actual Attack"],
        colorscale="Blues",
        showscale=True,
        hovertemplate="Count: %{z:,}<extra></extra>"
    )
)

# Display counts inside each cell
for row_index in range(2):
    for col_index in range(2):
        fig_cm.add_annotation(
            x=fig_cm.data[0].x[col_index],
            y=fig_cm.data[0].y[row_index],
            text=f"{cm_values[row_index][col_index]:,}",
            showarrow=False,
            font=dict(
                size=18,
                color="white" if cm_values[row_index][col_index] > 12000 else "black"
            )
        )

fig_cm.update_layout(
    title="Random Forest Classification Results",
    xaxis_title="Predicted Label",
    yaxis_title="Actual Label",
    height=450
)

fig_cm.update_yaxes(autorange="reversed")

st.plotly_chart(fig_cm, use_container_width=True)



# Random Forest Feature Importance
st.subheader("Random Forest Feature Importance")

# Load feature importance results from CSV
importance_path = (
    Path(__file__).resolve().parent
    / "reports"
    / "feature_importance.csv"
)

importance_df = pd.read_csv(importance_path)

# Sort features by importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=True
)

# Create interactive horizontal bar chart
fig_importance = px.bar(
    importance_df,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    color_continuous_scale="Blues",
    title="Random Forest - Feature Importance",
    text="Importance"
)

fig_importance.update_traces(
    texttemplate="%{text:.3f}",
    textposition="outside"
)

fig_importance.update_layout(
    xaxis_title="Importance Score",
    yaxis_title="Network Traffic Features",
    showlegend=False
)

st.plotly_chart(
    fig_importance,
    use_container_width=True
)

st.info(
    "Feature importance indicates the relative contribution "
    "of each feature to the Random Forest model. "
    "It does not establish causality."
)
