#importing streamlit

import streamlit as st


#title

st.title("Learning st.sidebar()")


#sidebar title

st.sidebar.title("User Information")


#text input

name = st.sidebar.text_input(

    "Enter Your Name"

)


#number input

age = st.sidebar.number_input(

    "Enter Your Age",

    min_value=1,

    max_value=100,

    value=18

)


#selectbox

course = st.sidebar.selectbox(

    "Select Course",

    [

        "BCA",

        "B.Tech",

        "MCA",

        "MBA"

    ]

)


#button

submit = st.sidebar.button(

    "Submit"

)


#if button clicked

if submit:

    st.write("Name :", name)

    st.write("Age :", age)

    st.write("Course :", course)