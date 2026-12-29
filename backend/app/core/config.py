import os

# Required: no default, so the app never starts with a guessable key
SECRET_KEY = os.environ["SECRET_KEY"]

DATABASE_URL = os.environ["DATABASE_URL"]

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://host.docker.internal:11434"
)

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3:mini")
