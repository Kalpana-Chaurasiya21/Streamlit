#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Data Analysis Dashboard")


#upload csv file

uploaded_file = st.file_uploader(

    "Upload CSV File",

    type=["csv"]

)


#if file uploaded

if uploaded_file is not None:

    #read csv file

    df = pd.read_csv(

        uploaded_file

    )


    #display dataset

    st.subheader("Dataset")

    st.dataframe(df)


    #dataset information

    st.subheader("Dataset Information")

    st.write("Rows :", df.shape[0])

    st.write("Columns :", df.shape[1])

    st.write("Column Names :", list(df.columns))


    #select column

    selected_column = st.selectbox(

        "Select Column",

        df.columns

    )


    #display statistics

    st.subheader("Statistics")

    st.write(

        df[selected_column].describe()

    )


    #missing values

    st.subheader("Missing Values")

    st.write(

        df.isnull().sum()

    )


    #preview

    st.subheader("First Five Rows")

    st.dataframe(

        df.head()

    )