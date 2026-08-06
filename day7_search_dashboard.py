#importing libraries

import streamlit as st

import pandas as pd


#title

st.title("Search Dashboard")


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


    #select column

    selected_column = st.selectbox(

        "Select Column",

        df.columns

    )


    #search box

    search_value = st.text_input(

        "Enter Value to Search"

    )


    #search data

    if search_value:

        filtered_data = df[

            df[selected_column]

            .astype(str)

            .str.contains(

                search_value,

                case=False

            )

        ]


        st.subheader("Search Result")

        st.dataframe(

            filtered_data

        )