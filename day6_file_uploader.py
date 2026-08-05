#importing streamlit

import streamlit as st


#title

st.title("Learning st.file_uploader()")


#file uploader

uploaded_file = st.file_uploader(

    "Choose a File"

)


#if file uploaded

if uploaded_file is not None:

    st.success("File Uploaded Successfully!")

    st.write("File Name :", uploaded_file.name)

    st.write("File Type :", uploaded_file.type)

    st.write("File Size :", uploaded_file.size, "bytes")