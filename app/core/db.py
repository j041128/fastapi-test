from sqlmodel import Session, create_engine, select, SQLModel

from app import crud, models
from app.core.config import settings
from app.models.user import User, UserCreate

engine = create_engine(settings.SQLALCHEMY_DATABASE_URL)

def init_db() -> None:
    SQLModel.metadata.create_all(engine)

    session = Session(engine)
    user = session.exec(
        select(User).where(User.email == settings.FIRST_SUPERUSER)
    ).first()
    if not user:
        user_in = UserCreate(
            email= settings.FIRST_SUPERUSER,
            is_superuser=True,
        )
        user = crud.create_user(session=session, user_create=user_in)

init_db()