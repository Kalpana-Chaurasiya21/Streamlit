#importing streamlit

import streamlit as st


#title

st.title("Learning st.metric()")


#displaying metrics

st.metric(

    label="Total Sales",

    value="₹5,20,000"

)


st.metric(

    label="Total Customers",

    value="250"

)


st.metric(

    label="Profit",

    value="₹1,25,000"

)