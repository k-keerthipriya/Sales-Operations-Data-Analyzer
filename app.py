import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Operations Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Operations & Data Validation Dashboard")
st.write(
    "Upload sales data to analyze orders, identify data issues, "
    "and generate business reports."
)

uploaded_file = st.file_uploader(
    "Upload your sales CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file:
    try:
        # 1. Read Dataset
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("File uploaded successfully!")

        # 2. Data Preview
        st.subheader("📋 Dataset Preview")
        
        # Calculate sales if required columns exist
        if "Quantity" in df.columns and "Unit_Price" in df.columns:
            df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

        st.dataframe(df.head(10), use_container_width=True)

        # 3. Data Quality Report
        st.subheader("🔍 Data Quality Report")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Records", len(df))

        with col2:
            st.metric("Total Columns", len(df.columns))

        with col3:
            st.metric("Missing Values", int(df.isnull().sum().sum()))

        with col4:
            st.metric("Duplicate Rows", int(df.duplicated().sum()))

        # 4. Sales Analytics
        if "Total_Sales" in df.columns:
            st.subheader("💰 Sales Analytics")

            valid_sales = df["Total_Sales"].dropna()

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Total Sales",
                    f"₹{valid_sales.sum():,.2f}"
                )

            with col2:
                st.metric(
                    "Average Order Value",
                    f"₹{valid_sales.mean():,.2f}"
                    if not valid_sales.empty else "₹0.00"
                )

            # Product-wise Sales
            if "Product" in df.columns:
                product_sales = (
                    df.groupby("Product")["Total_Sales"]
                    .sum()
                    .reset_index()
                )

                fig_product = px.bar(
                    product_sales,
                    x="Product",
                    y="Total_Sales",
                    title="Sales by Product",
                    text_auto=True
                )

                st.plotly_chart(
                    fig_product,
                    use_container_width=True
                )

            # Region-wise Sales
            if "Region" in df.columns:
                region_sales = (
                    df.groupby("Region")["Total_Sales"]
                    .sum()
                    .reset_index()
                )

                fig_region = px.pie(
                    region_sales,
                    names="Region",
                    values="Total_Sales",
                    title="Sales Distribution by Region",
                    hole=0.4
                )

                st.plotly_chart(
                    fig_region,
                    use_container_width=True
                )

        # 5. Missing Values Analysis
        st.subheader("⚠️ Missing Values by Column")

        missing = df.isnull().sum()
        missing = missing[missing > 0]

        if not missing.empty:
            st.bar_chart(missing)
        else:
            st.success("No missing values found!")

        # 6. Duplicate Records
        st.subheader("🔁 Duplicate Records")

        duplicates = df[df.duplicated()]

        if not duplicates.empty:
            st.dataframe(
                duplicates,
                use_container_width=True
            )
        else:
            st.success("No duplicate records found!")

        # 7. Column Summary
        st.subheader("📈 Column Summary")

        st.dataframe(
            df.describe(include="all").fillna(""),
            use_container_width=True
        )

        # 8. Clean Dataset
        st.subheader("🧹 Download Cleaned Dataset")

        cleaned_df = df.drop_duplicates().dropna()

        st.write(
            f"Records before cleaning: {len(df)} | "
            f"Records after cleaning: {len(cleaned_df)}"
        )

        csv_data = cleaned_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Cleaned CSV",
            data=csv_data,
            file_name="cleaned_sales_data.csv",
            mime="text/csv"
        )

        st.success("Analysis completed successfully!")

    except Exception as e:
        st.error(f"Error processing file: {e}")

else:
    st.info("Please upload a CSV or Excel file to begin.")
