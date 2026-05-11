import os

from sqlmodel import SQLModel, create_engine, Session

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./crypto_market.db"
)

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    } if "sqlite" in DATABASE_URL else {},
    echo=False
)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_db():
    """Dependency for database session"""

    with Session(engine) as session:
        yield session