#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Scatter Chart in Streamlit")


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


    #getting numeric columns

    numeric_columns = df.select_dtypes(

        include="number"

    ).columns


    #select x-axis

    x_column = st.selectbox(

        "Select X-axis",

        numeric_columns

    )


    #select y-axis

    y_column = st.selectbox(

        "Select Y-axis",

        numeric_columns

    )


    #display scatter chart

    st.subheader("Scatter Chart")

    st.scatter_chart(

        data=df,

        x=x_column,

        y=y_column

    )