from sqlmodel import create_engine, Session, SQLModel

from app.core.config import settings
from app import models

engine = create_engine(settings.SQLALCHEMY_DATABASE_URL)

SQLModel.metadata.create_all(engine)