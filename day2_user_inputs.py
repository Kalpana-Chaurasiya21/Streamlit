#importing streamlit library

import streamlit as st


#title

st.title("Day 2 - User Input Widgets")


#text input

name = st.text_input("Enter Your Name")

st.write("Name:", name)


#number input

age = st.number_input(

    "Enter Your Age",

    min_value=1,

    max_value=100,

    value=18

)

st.write("Age:", age)


#text area

about = st.text_area("Tell us about yourself")

st.write("About You:")

st.write(about)


#date input

dob = st.date_input("Select Your Date of Birth")

st.write("Date of Birth:", dob)


#time input

meeting_time = st.time_input("Select Meeting Time")

st.write("Meeting Time:", meeting_time)


#slider

rating = st.slider(

    "Rate Streamlit",

    min_value=1,

    max_value=10,

    value=5

)

st.write("Rating:", rating)