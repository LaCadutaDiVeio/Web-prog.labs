
from collections.abc import Generator
from os import environ

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=environ["POSTGRES_USER"],
    password=environ["POSTGRES_PASSWORD"],
    host=environ.get("POSTGRES_HOST", "db"),
    port=int(environ.get("POSTGRES_PORT", "5432")),
    database=environ["POSTGRES_DB"],
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False)

# NOTE: какая-то хрень для sqlalchemy
class Base(DeclarativeBase):
    pass


def get_db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
