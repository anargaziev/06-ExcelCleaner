from io import BytesIO

import pandas as pd
import streamlit as st


def clean_table(df, text_columns, number_columns):
    clean = df.copy()

    for column in text_columns:
        text = clean[column].astype("string")
        clean[column] = text.str.strip().str.title()

    for column in number_columns:
        clean[column] = pd.to_numeric(clean[column], errors="coerce")

    clean = clean.drop_duplicates()

    for column in text_columns:
        clean[column] = clean[column].fillna("Unknown")

    return clean


def to_excel_file(df):
    file = BytesIO()
    df.to_excel(file, index=False)
    return file.getvalue()


st.title("Excel Cleaner")
st.write("Upload a messy Excel file and download a clean version.")

uploaded = st.file_uploader("Excel file", type="xlsx")
if uploaded is None:
    st.stop()

df = pd.read_excel(uploaded)

st.subheader("Original table")
st.dataframe(df, hide_index=True)

text_columns = st.multiselect("Text columns to tidy", list(df.columns))
other_columns = [c for c in df.columns if c not in text_columns]
number_columns = st.multiselect("Number columns", other_columns)

clean = clean_table(df, text_columns, number_columns)
to_check = clean[number_columns].isnull().sum().sum()

before_card, after_card, check_card = st.columns(3)
before_card.metric("Rows before", len(df))
after_card.metric("Rows after", len(clean))
check_card.metric("Numbers to check", int(to_check))

st.subheader("Clean table")
st.dataframe(clean, hide_index=True)

st.download_button("Download clean Excel", to_excel_file(clean),
                   "clean_file.xlsx")