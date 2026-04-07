import streamlit as st
import pandas as pd

db = pd.read_csv("netflix_users.csv")

st.title("Regional Viewer Insights & Streaming Analytics Dashboard")

st.sidebar.header("Filters")

countries = ["All Countries"] + list(db["Country"].unique())
selected_countries = st.sidebar.multiselect("Select Country(s)", countries, default=["All Countries"])

if "All Countries" in selected_countries:
    filtered_db = db
else:
    filtered_db = db[db["Country"].isin(selected_countries)]

query = st.sidebar.selectbox(
    "Choose what to display",
    [
        "Head",
        "Tail",
        "Shape",
        "Columns",
        "Dtypes",
        "Describe",
        "Row by iloc",
        "Age filter",
        "Subscription counts",
        "Genre counts",
        "Duplicate check",
        "Rename Columns"
    ]
)

if query == "Head":
    n = st.sidebar.number_input("Number of rows (head)", min_value=1, max_value=50, value=5)
    st.write(filtered_db.head(n))

elif query == "Tail":
    n = st.sidebar.number_input("Number of rows (tail)", min_value=1, max_value=50, value=5)
    st.write(filtered_db.tail(n))

elif query == "Shape":
    st.write(filtered_db.shape)

elif query == "Columns":
    st.write(filtered_db.columns)

elif query == "Dtypes":
    st.write(filtered_db.dtypes)

elif query == "Describe":
    st.write(filtered_db.describe())

elif query == "Row by iloc":
    row = st.sidebar.number_input("Row index", min_value=0, max_value=len(filtered_db)-1, value=0)
    st.write(filtered_db.iloc[row])

elif query == "Age filter":
    age = st.sidebar.number_input("Minimum Age", min_value=int(db["Age"].min()), max_value=int(db["Age"].max()), value=30)
    st.write(filtered_db[filtered_db["Age"] >= age])

elif query == "Subscription counts":
    st.write(filtered_db["Subscription_Type"].value_counts())

elif query == "Genre counts":
    st.write(filtered_db["Favorite_Genre"].value_counts())

elif query == "Duplicate check":
    col = st.sidebar.selectbox("Select column to check duplicates", filtered_db.columns)
    duplicates = filtered_db[filtered_db.duplicated(subset=col, keep=False)].sort_values(by=col)
    if not duplicates.empty:
        st.write(f"Duplicate values in column '{col}':")
        st.dataframe(duplicates)
        st.write("Counts of duplicate values:")
        st.write(duplicates[col].value_counts())
    else:
        st.success(f"No duplicates found in column '{col}'.")

elif query == "Rename Columns":
    old_col = st.sidebar.selectbox("Select column to rename", filtered_db.columns)
    new_col = st.sidebar.text_input("Enter new column name")
    if new_col:
        renamed = filtered_db.rename(columns={old_col: new_col})
        st.write("Renamed columns:", list(renamed.columns))
        st.dataframe(renamed.head())
