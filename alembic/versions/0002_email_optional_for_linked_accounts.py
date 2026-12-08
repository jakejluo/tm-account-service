"""email optional for partner-linked accounts

Partner SSO accounts (e.g. Live Nation linked logins) may not share an email.
account.updated moves to schema_version 2: `email` is now nullable.

Revision ID: 0002
"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.alter_column("accounts", "email", existing_type=sa.String(254), nullable=True)


def downgrade() -> None:
    op.alter_column("accounts", "email", existing_type=sa.String(254), nullable=False)
