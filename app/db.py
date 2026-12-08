import os
from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://accounts:accounts@localhost:5432/accounts"
)


@lru_cache
def get_engine() -> Engine:
    return create_engine(DATABASE_URL, pool_pre_ping=True)


def get_session() -> Iterator[Session]:
    with sessionmaker(get_engine())() as session:
        yield session
