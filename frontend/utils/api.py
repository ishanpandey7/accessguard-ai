import requests


BASE_URL = "http://accessguard_nginx/api"


def signup(email, password):

    return requests.post(
        f"{BASE_URL}/signup",
        params={
            "email": email,
            "password": password
        }
    )


def login(email, password):

    return requests.post(
        f"{BASE_URL}/login",
        data={
            "username": email,
            "password": password
        }
    )


def chat(token, prompt, conversation_id=None):

    params = {
        "prompt": prompt
    }

    if conversation_id:

        params["conversation_id"] = conversation_id

    return requests.post(
        f"{BASE_URL}/chat",
        params=params,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )


def get_conversations(token):

    return requests.get(
        f"{BASE_URL}/conversations",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )


def get_messages(token, conversation_id):

    return requests.get(
        f"{BASE_URL}/messages/{conversation_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
