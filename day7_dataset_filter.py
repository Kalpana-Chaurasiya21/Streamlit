#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Dataset Filter Dashboard")


#upload csv file

uploaded_file = st.file_uploader(

    "Upload CSV File",

    type=["csv"]

)


#if file uploaded

if uploaded_file is not None:

    #reading csv

    df = pd.read_csv(

        uploaded_file

    )


    #display dataframe

    st.subheader("Original Dataset")

    st.dataframe(df)


    #select column

    selected_column = st.selectbox(

        "Select a Column",

        df.columns

    )


    #select value

    selected_value = st.selectbox(

        "Select a Value",

        df[selected_column].unique()

    )


    #filter data

    filtered_data = df[

        df[selected_column] == selected_value

    ]


    #display filtered data

    st.subheader("Filtered Dataset")

    st.dataframe(

        filtered_data

    )