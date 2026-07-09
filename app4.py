import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="BigMart Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 BigMart Sales Dashboard")
st.write("Data Visualization Dashboard using Matplotlib & Seaborn")

st.divider()

# ----------------------------
# Upload Dataset
# ----------------------------

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("Dataset Loaded Successfully")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.divider()

    # ----------------------------
    # KPI Section
    # ----------------------------

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Products", len(df))
    col2.metric("Item Types", df["Item_Type"].nunique())
    col3.metric("Outlet Types", df["Outlet_Type"].nunique())
    col4.metric("Average MRP", f"₹ {df['Item_MRP'].mean():.2f}")
    col5.metric("Average Visibility", round(df["Item_Visibility"].mean(), 3))

    st.divider()

    # ----------------------------
    # Dataset Information
    # ----------------------------

    st.subheader("Dataset Information")

    info1, info2 = st.columns(2)

    with info1:

        st.write("Rows :", df.shape[0])
        st.write("Columns :", df.shape[1])
        st.write("Missing Values :", df.isnull().sum().sum())

    with info2:

        st.write(df.dtypes)

    st.divider()

# ----------------------------------------
# VISUALIZATION SECTION
# ----------------------------------------

st.header("📈 Data Visualization")

# Row 1
col1, col2 = st.columns(2)

# ----------------------------
# Chart 1 - Histogram
# ----------------------------

with col1:

    st.subheader("Distribution of Item MRP")

    fig, ax = plt.subplots(figsize=(6,4))

    ax.hist(
        df["Item_MRP"],
        bins=25,
        color="skyblue",
        edgecolor="black"
    )

    ax.set_xlabel("MRP")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)


# ----------------------------
# Chart 2 - Bar Chart
# ----------------------------

with col2:

    st.subheader("Average MRP by Item Type")

    avg_mrp = (
        df.groupby("Item_Type")["Item_MRP"]
        .mean()
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(8,5))

    avg_mrp.plot(
        kind="barh",
        color="orange",
        ax=ax
    )

    ax.set_xlabel("Average MRP")

    st.pyplot(fig)


st.divider()

# ==========================================
# Row 2
# ==========================================

col3, col4 = st.columns(2)

# ----------------------------
# Chart 3 - Pie Chart
# ----------------------------

with col3:

    st.subheader("Fat Content Distribution")

    fat = df["Item_Fat_Content"].value_counts()

    fig, ax = plt.subplots(figsize=(5,5))

    ax.pie(
        fat,
        labels=fat.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.axis("equal")

    st.pyplot(fig)

# ----------------------------
# Chart 4 - Count Plot
# ----------------------------

with col4:

    st.subheader("Outlet Type Count")

    fig, ax = plt.subplots(figsize=(7,5))

    sns.countplot(
        data=df,
        y="Outlet_Type",
        palette="viridis",
        ax=ax
    )

    st.pyplot(fig)