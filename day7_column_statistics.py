#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Column Statistics Dashboard")


#upload csv file

uploaded_file = st.file_uploader(

    "Upload CSV File",

    type=["csv"]

)


#if file uploaded

if uploaded_file is not None:

    #reading csv file

    df = pd.read_csv(

        uploaded_file

    )


    #display dataframe

    st.subheader("Dataset")

    st.dataframe(df)


    #select column

    selected_column = st.selectbox(

        "Select a Column",

        df.columns

    )


    #display selected column

    st.subheader("Selected Column")

    st.write(

        df[selected_column]

    )


    #statistics

    st.subheader("Statistics")

    st.write(

        df[selected_column].describe()

    )