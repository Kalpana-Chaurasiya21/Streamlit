#importing streamlit

import streamlit as st


#title

st.title("Learning st.json()")


#creating dictionary

student = {

    "Name":"Kalpana",

    "Age":22,

    "Course":"MCA",

    "Skills":[

        "Python",

        "SQL",

        "Pandas"

    ],

    "Address":{

        "City":"Prayagraj",

        "State":"Uttar Pradesh"

    }

}


#displaying json

st.json(student)