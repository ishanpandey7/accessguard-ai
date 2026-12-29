import streamlit as st

from utils.api import signup

st.title("Signup")

email = st.text_input(
    "Email"
)

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Create Account"):

    response = signup(
        email,
        password
    )

    st.write(response.json())
