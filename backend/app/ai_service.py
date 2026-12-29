import requests
import json

from app.core.config import OLLAMA_MODEL
from app.core.config import OLLAMA_URL


def ask_ai(prompt):

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": True
        },
        stream=True
    )

    full_response = ""

    for line in response.iter_lines():

        if line:

            chunk = json.loads(line.decode("utf-8"))

            if "response" in chunk:

                full_response += chunk["response"]

    return full_response
