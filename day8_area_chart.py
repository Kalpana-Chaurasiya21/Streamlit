#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Area Chart in Streamlit")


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


    #display dataset

    st.subheader("Dataset")

    st.dataframe(

        df

    )


    #select numeric column

    numeric_column = st.selectbox(

        "Select Numeric Column",

        df.select_dtypes(

            include="number"

        ).columns

    )


    #display area chart

    st.subheader("Area Chart")

    st.area_chart(

        df[numeric_column]

    )