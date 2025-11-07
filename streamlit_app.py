import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
import datetime as dt

# -----------------------------------------------
# Page Setup
# -----------------------------------------------
st.set_page_config(page_title="Advanced Interactive Data Dashboard", layout="wide")
st.title("📊 Advanced Interactive Data Dashboard")

st.markdown("""
This is the **Week 5 upgraded version** of the Interactive Data Dashboard.  
It includes **advanced charts, deeper insights, and improved interactivity** — ideal for final internship submission.
""")

# -----------------------------------------------
# Custom Styling
# -----------------------------------------------
st.markdown("""
<style>
    .main { background-color: #f8fafc; padding: 20px; border-radius: 12px; }
    .stDownloadButton > button {
        background-color: #4CAF50; color: white; border-radius: 8px;
        padding: 10px 20px; font-weight: bold;
    }
    .stDownloadButton > button:hover { background-color: #45a049; }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------
# Function to load CSV file
# -----------------------------------------------
def load_data(uploaded_file):
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("✅ File uploaded successfully!")
            return df
        except Exception as e:
            st.error(f"Error reading file: {e}")
            return None
    return None

# -----------------------------------------------
# Advanced Data Analysis Function
# -----------------------------------------------
def advanced_analysis(df):
    df = df.copy()
    st.subheader("📋 Data Overview")
    st.write(f"**Shape:** {df.shape[0]} rows × {df.shape[1]} columns")
    st.dataframe(df.head(10), use_container_width=True)

    # Missing value summary
    st.subheader("🧮 Missing Values Summary")
    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]
    missing["% Missing"] = (missing["Missing Values"] / len(df)) * 100
    st.dataframe(missing)

    # Data types
    st.subheader("🔠 Column Data Types")
    st.write(df.dtypes)

    # Numeric summary
    st.subheader("📊 Numeric Summary")
    num_cols = df.select_dtypes(include=["number"])
    if not num_cols.empty:
        st.dataframe(num_cols.describe().T)
    else:
        st.info("No numeric columns found.")

# -----------------------------------------------
# Visualization and Insights
# -----------------------------------------------
def visualize_data(df):
    st.sidebar.header("🎨 Visualization Controls")

    all_columns = df.columns.tolist()
    if len(all_columns) < 2:
        st.warning("Upload a dataset with at least two columns to generate charts.")
        return

    x_axis = st.sidebar.selectbox("X-axis:", all_columns)
    y_axis = st.sidebar.selectbox("Y-axis:", all_columns)
    chart_type = st.sidebar.selectbox(
        "Select Chart Type:",
        ["Bar Chart", "Line Chart", "Scatter Plot", "Box Plot", "Pie Chart", "Trend Over Time"]
    )

    # Multi-select filter
    st.sidebar.subheader("🔍 Filters")
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    if cat_cols:
        filter_col = st.sidebar.selectbox("Filter Column:", ["None"] + cat_cols)
        if filter_col != "None":
            unique_vals = df[filter_col].dropna().unique().tolist()
            selected_vals = st.sidebar.multiselect(f"Select values for {filter_col}:", unique_vals)
            if selected_vals:
                df = df[df[filter_col].isin(selected_vals)]

    # Date filter (if date column exists)
    date_cols = df.select_dtypes(include=["datetime64[ns]"]).columns.tolist()
    if date_cols:
        date_col = st.sidebar.selectbox("Select Date Column:", ["None"] + date_cols)
        if date_col != "None":
            min_date, max_date = df[date_col].min(), df[date_col].max()
            date_range = st.sidebar.date_input("Select Date Range:", [min_date, max_date])
            df = df[(df[date_col] >= pd.to_datetime(date_range[0])) & (df[date_col] <= pd.to_datetime(date_range[1]))]

    # Plot charts
    st.subheader(f"📈 {chart_type}")
    try:
        if chart_type == "Bar Chart":
            fig = px.bar(df, x=x_axis, y=y_axis, color=x_axis, title=f"{y_axis} by {x_axis}")
        elif chart_type == "Line Chart":
            fig = px.line(df, x=x_axis, y=y_axis, title=f"{y_axis} over {x_axis}")
        elif chart_type == "Scatter Plot":
            fig = px.scatter(df, x=x_axis, y=y_axis, color=x_axis, title=f"{y_axis} vs {x_axis}")
        elif chart_type == "Box Plot":
            fig = px.box(df, x=x_axis, y=y_axis, title=f"Boxplot of {y_axis} grouped by {x_axis}")
        elif chart_type == "Pie Chart":
            fig = px.pie(df, names=x_axis, values=y_axis, title=f"{y_axis} Distribution by {x_axis}")
        elif chart_type == "Trend Over Time":
            fig = px.area(df, x=x_axis, y=y_axis, title=f"Trend of {y_axis} over {x_axis}")
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Could not generate chart: {e}")

    # Correlation Heatmap
    st.subheader("📊 Correlation Heatmap")
    num_cols = df.select_dtypes(include=["number"])
    if not num_cols.empty:
        corr = num_cols.corr()
        fig_corr = ff.create_annotated_heatmap(
            z=corr.values,
            x=list(corr.columns),
            y=list(corr.columns),
            colorscale="Viridis"
        )
        st.plotly_chart(fig_corr, use_container_width=True)

# -----------------------------------------------
# Main App Flow
# -----------------------------------------------
st.sidebar.header("📁 Upload CSV File")
uploaded_file = st.sidebar.file_uploader("Upload your dataset (.csv)", type=["csv"])

data = load_data(uploaded_file)

if data is not None:
    with st.expander("🧠 Data Summary & Profiling", expanded=True):
        advanced_analysis(data)
    with st.expander("📈 Visualization & Insights", expanded=True):
        visualize_data(data)
else:
    st.info("👆 Upload a CSV file to start analyzing.")

# -----------------------------------------------
# Footer
# -----------------------------------------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:grey;'>Developed by <b>Your Name</b> | Internship Week 5 | Advanced Data Dashboard</p>",
    unsafe_allow_html=True,
)
