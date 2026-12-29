import streamlit as st

from utils.api import login

st.title("Login")

email = st.text_input(
    "Email"
)

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    response = login(
        email,
        password
    )

    data = response.json()

    if response.status_code == 200:

        st.session_state["token"] = data["access_token"]

        st.success("Login successful")

    else:

        st.error(data["detail"])
