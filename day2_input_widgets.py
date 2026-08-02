#importing streamlit library

import streamlit as st



#title

st.title("Streamlit Input Widgets")



#button

if st.button("Click Me"):

    st.success("Button Clicked!")



#checkbox

if st.checkbox("Show Message"):

    st.write("Checkbox is Selected")



#radio button

gender = st.radio(

    "Select Gender",

    ["Male","Female","Other"]

)

st.write("Selected:", gender)



#selectbox

city = st.selectbox(

    "Select City",

    [

        "Delhi",

        "Mumbai",

        "Lucknow",

        "Bangalore"

    ]

)

st.write("City:", city)



#multiselect

skills = st.multiselect(

    "Select Skills",

    [

        "Python",

        "SQL",

        "Excel",

        "Power BI",

        "Pandas"

    ]

)

st.write("Skills:", skills)