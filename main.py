from io import BytesIO

import pandas as pd
import plotly.express as px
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


def count_issues(df, text_columns, number_columns):
    missing_text = 0
    untidy_text = 0
    bad_numbers = 0

    for column in text_columns:
        text = df[column].astype("string")
        tidy = text.str.strip().str.title()
        missing_text += text.isnull().sum()
        untidy_text += (text != tidy).sum()

    for column in number_columns:
        numbers = pd.to_numeric(df[column], errors="coerce")
        bad_numbers += numbers.isnull().sum()

    return {
        "Untidy text": int(untidy_text),
        "Missing text": int(missing_text),
        "Duplicate rows": int(df.duplicated().sum()),
        "Numbers to check": int(bad_numbers)
    }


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

before = count_issues(df, text_columns, number_columns)
after = count_issues(clean, text_columns, number_columns)
# Some duplicates only appear once the text is tidy
before["Duplicate rows"] = len(df) - len(clean)

before_card, after_card, check_card = st.columns(3)
before_card.metric("Rows before", len(df))
after_card.metric("Rows after", len(clean))
check_card.metric("Numbers to check", after["Numbers to check"])

st.subheader("Data quality")
quality = pd.DataFrame({
    "issue": list(before),
    "Before": list(before.values()),
    "After": list(after.values())
})
quality_chart = px.bar(
    quality, x="issue", y=["Before", "After"],
    barmode="group", text_auto=True,
    color_discrete_map={"Before": "#eb6834", "After": "#2a78d6"},
    labels={"issue": "", "value": "Problems", "variable": ""})
st.plotly_chart(quality_chart)

st.subheader("Clean table")
st.dataframe(clean, hide_index=True)

st.download_button("Download clean Excel", to_excel_file(clean),
                   "clean_file.xlsx")