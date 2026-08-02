#importing libraries

import streamlit as st

import pandas as pd

import time



#title

st.title("Day 3 - Display Elements")



#creating dataframe

students = pd.DataFrame({

    "Name":[

        "Rahul",

        "Priya",

        "Aman",

        "Neha"

    ],

    "Marks":[

        85,

        92,

        78,

        95

    ],

    "City":[

        "Delhi",

        "Lucknow",

        "Mumbai",

        "Noida"

    ]

})



#display dataframe

st.subheader("Student DataFrame")

st.dataframe(

    students

)



#display table

st.subheader("Student Table")

st.table(

    students

)



#metric

st.subheader("Metric Example")

st.metric(

    label="Total Students",

    value=4,

    delta=1

)



#progress bar

st.subheader("Progress Bar")

progress = st.progress(0)



for i in range(101):

    time.sleep(0.02)

    progress.progress(i)



#spinner

st.subheader("Loading Example")

with st.spinner(

    "Loading Data..."

):

    time.sleep(3)



st.success(

    "Data Loaded Successfully!"

)