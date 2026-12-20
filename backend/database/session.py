from sqlalchemy.orm import Session

from backend.database.connection import engine


def get_db():
    with Session(engine) as session:
        yield session