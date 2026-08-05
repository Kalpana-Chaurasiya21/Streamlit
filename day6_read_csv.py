#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Read CSV File")


#file uploader

uploaded_file = st.file_uploader(

    "Upload CSV File",

    type=["csv"]

)


#if file uploaded

if uploaded_file is not None:

    #reading csv file

    dataframe = pd.read_csv(

        uploaded_file

    )


    #display success message

    st.success(

        "CSV File Uploaded Successfully!"

    )


    #display dataframe

    st.dataframe(

        dataframe

    )