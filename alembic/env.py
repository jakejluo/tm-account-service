from alembic import context
from sqlalchemy import create_engine

from app.db import DATABASE_URL
from app.models import Base

target_metadata = Base.metadata

with create_engine(DATABASE_URL).connect() as connection:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()
