#importing streamlit

import streamlit as st


#title

st.title("Learning st.columns()")


#creating two columns

col1, col2 = st.columns(2)


#first column

with col1:

    st.header("Column 1")

    st.write("This is the first column.")

    st.button("Button 1")


#second column

with col2:

    st.header("Column 2")

    st.write("This is the second column.")

    st.button("Button 2")