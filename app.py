import streamlit as st
import pandas as pd

st.title("Cloud Data Quality Monitor")

st.write("Upload a CSV file to analyze and validate your data.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

    except pd.errors.EmptyDataError:
        st.error("The uploaded file is empty.")
        st.stop()

    except pd.errors.ParserError:
        st.error("The CSV file is incorrectly formatted.")
        st.stop()

    except UnicodeDecodeError:
        st.error("Please upload a UTF-8 encoded CSV file.")
        st.stop()

    if df.empty:
        st.warning("The file contains no data records.")
        st.stop()

    st.success("File uploaded successfully!")

    col1, col2, col3, col4 = st.columns(4)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    col1.metric("Total Records", df.shape[0])
    col2.metric("Total Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())
    col4.metric("Duplicate Records", df.duplicated().sum())