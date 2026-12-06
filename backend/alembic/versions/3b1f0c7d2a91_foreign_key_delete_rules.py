"""foreign key delete rules

Revision ID: 3b1f0c7d2a91
Revises: 9746f42787f8
Create Date: 2026-12-05 12:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "3b1f0c7d2a91"
down_revision: str | Sequence[str] | None = "9746f42787f8"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# (table, column, referenced table, ON DELETE rule). Credential and proxy
# references keep the default RESTRICT, so the API answers 409 instead.
RULES = [
    ("deploy_history", "device_id", "devices", "SET NULL"),
    ("deploy_history", "user_id", "users", "SET NULL"),
    ("deploy_history", "template_id", "templates", "SET NULL"),
    ("deploy_history", "project_id", "projects", "SET NULL"),
    ("devices", "project_id", "projects", "SET NULL"),
    ("templates", "project_id", "projects", "SET NULL"),
    ("templates", "created_by", "users", "SET NULL"),
    ("projects", "created_by", "users", "SET NULL"),
]


def _replace(with_rules: bool) -> None:
    inspector = sa.inspect(op.get_bind())
    for table, column, referred, rule in RULES:
        # The earlier migrations let MariaDB name these constraints, so look them up.
        for fk in inspector.get_foreign_keys(table):
            if fk["constrained_columns"] == [column]:
                op.drop_constraint(fk["name"], table, type_="foreignkey")
        op.create_foreign_key(
            f"fk_{table}_{column}",
            table,
            referred,
            [column],
            ["id"],
            ondelete=rule if with_rules else None,
        )


def upgrade() -> None:
    _replace(True)


def downgrade() -> None:
    _replace(False)
