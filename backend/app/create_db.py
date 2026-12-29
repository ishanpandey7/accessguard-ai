from app.core.database import Base
from app.core.database import engine

from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message

Base.metadata.create_all(bind=engine)

print("Database tables created")
