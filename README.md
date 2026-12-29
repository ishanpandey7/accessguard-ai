# AccessGuard AI

An assistant that answers questions about access control hardware from its own documentation. It uses retrieval-augmented generation (RAG), and the language model runs locally through Ollama, so questions and documents are not sent to an outside AI service.

## How it works

```mermaid
flowchart LR
  U[Browser] --> N[Nginx]
  N --> F[Streamlit frontend]
  N --> B[FastAPI backend]
  F --> N
  B --> P[(PostgreSQL)]
  B --> V[(Chroma)]
  B --> O[Ollama]
  D[PDF manuals] --> I[Ingest script] --> V
```

1. The ingest script splits PDF manuals into 500-character chunks and stores their embeddings in Chroma.
2. For each question, the backend finds the 3 closest chunks.
3. The question, those chunks and the earlier messages go to the model.
4. The answer is saved, so conversations can be reopened later.

## Stack

| Part | Technology |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy |
| Frontend | Streamlit |
| Retrieval | LangChain, Chroma, all-MiniLM-L6-v2 embeddings |
| Model | Ollama, `phi3:mini` by default |
| Accounts | JWT sign-in, bcrypt password hashing |
| Database | PostgreSQL |
| Deployment | Docker Compose, Nginx |

## Run it

You need Docker and [Ollama](https://ollama.com).

1. Download the model: `ollama pull phi3:mini`
2. Copy `.env.example` to `.env` and fill in the two secrets.
3. Add your PDF manuals to `backend/documents/`.
4. Start everything: `docker compose up --build -d`
5. Index the manuals: `docker compose exec backend python -m app.rag_ingest`
6. Restart the backend so it loads the index: `docker compose restart backend`
7. Open http://localhost, create an account on the signup page, and log in.

To use another model, set `OLLAMA_MODEL` in `.env`.

## Known limits

- It is set up for local use and has no HTTPS.
- Sign-up sends the password in the URL query, so it should move to the request body before any real deployment.
- There are no automated tests yet.

Manuals are not included because they belong to their manufacturers.
