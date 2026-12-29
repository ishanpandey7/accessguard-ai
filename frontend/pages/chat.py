import streamlit as st
import time

from utils.api import chat
from utils.api import get_conversations
from utils.api import get_messages


st.set_page_config(
    page_title="AccessGuard AI",
    layout="wide"
)

st.title("AccessGuard AI")


# =========================
# AUTH CHECK
# =========================

if "token" not in st.session_state:

    st.warning("Please login first")

    st.stop()


token = st.session_state["token"]


# =========================
# SESSION STATE
# =========================

if "selected_conversation" not in st.session_state:

    st.session_state["selected_conversation"] = None


# =========================
# SIDEBAR
# =========================

st.sidebar.title("Conversations")

conversation_response = get_conversations(token)

if conversation_response.status_code == 200:

    conversations = conversation_response.json()

    for conversation in conversations:

        if st.sidebar.button(
            conversation["title"],
            key=conversation["id"]
        ):

            st.session_state["selected_conversation"] = conversation["id"]


# =========================
# LOAD CHAT HISTORY
# =========================

if st.session_state["selected_conversation"]:

    messages_response = get_messages(
        token,
        st.session_state["selected_conversation"]
    )

    if messages_response.status_code == 200:

        messages = messages_response.json()

        for message in messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])


# =========================
# USER INPUT
# =========================

prompt = st.chat_input("Ask something")


# =========================
# SEND MESSAGE
# =========================

if prompt:

    # SHOW USER MESSAGE
    with st.chat_message("user"):

        st.markdown(prompt)

    # ASSISTANT MESSAGE PLACEHOLDER
    with st.chat_message("assistant"):

        placeholder = st.empty()

        response = chat(
            token,
            prompt,
            st.session_state["selected_conversation"]
        )

        if response.status_code == 200:

            data = response.json()

            answer = data["response"]

            st.session_state["selected_conversation"] = data["conversation_id"]

            # STREAMING EFFECT
            streamed_text = ""

            for char in answer:

                streamed_text += char

                placeholder.markdown(streamed_text)

                time.sleep(0.005)

        else:

            st.error("Chat failed")
