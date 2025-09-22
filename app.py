import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------ App Config ------------------
st.set_page_config(page_title="My Dataset Charts", layout="wide")
st.title("📊 Dataset Visualization Dashboard")

# ------------------ Load Dataset ------------------
# Replace this with your dataset file path
df = pd.read_csv("data.csv")

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.subheader("📊 Dataset Summary")
st.write(df.describe())

# ------------------ Chart Options ------------------
st.sidebar.header("Chart Options")
chart_type = st.sidebar.selectbox("Choose a chart type", ["Line", "Bar", "Area", "Pie"])

# Pick column for X-axis
x_axis = st.sidebar.selectbox("Select X-axis column", df.columns)

# Pick column(s) for Y-axis
y_axis = st.sidebar.multiselect("Select Y-axis column(s)", df.columns)

# ------------------ Generate Charts ------------------
if chart_type in ["Line", "Bar", "Area"] and y_axis:
    st.subheader(f"📈 {chart_type} Chart")

    if chart_type == "Line":
        st.line_chart(df.set_index(x_axis)[y_axis])
    elif chart_type == "Bar":
        st.bar_chart(df.set_index(x_axis)[y_axis])
    elif chart_type == "Area":
        st.area_chart(df.set_index(x_axis)[y_axis])

elif chart_type == "Pie":
    st.subheader("🥧 Pie Chart")

    pie_col = st.sidebar.selectbox("Select column for Pie Chart", df.columns)
    pie_data = df[pie_col].value_counts()

    fig, ax = plt.subplots()
    ax.pie(pie_data.values, labels=pie_data.index, autopct="%1.1f%%", startangle=90)
    ax.axis("equal")
    st.pyplot(fig)