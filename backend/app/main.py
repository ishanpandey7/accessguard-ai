from fastapi import FastAPI

from app.api.routes.auth import router as auth_router

from app.api.routes.chat import router as chat_router

from app.core.database import Base
from app.core.database import engine
from app.api.routes.conversations import router as conversation_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(conversation_router)


@app.get("/")
def home():
    return {
        "message": "AccessGuard AI Backend Running"
    }
