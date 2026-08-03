#importing streamlit

import streamlit as st


#title

st.title("Learning st.code()")


#python code

st.code(

    '''

name = "Kalpana"

print(name)

    ''',

    language="python"

)


#sql code

st.code(

    '''

SELECT *

FROM students;

    ''',

    language="sql"

)