"""add deskripsi to matkul

Revision ID: b56e05c94d8d
Revises: 1e81d9253295
"""

from alembic import op
import sqlalchemy as sa

revision = "b56e05c94d8d"
down_revision = "1e81d9253295"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "matkul",
        sa.Column("deskripsi", sa.Text(), nullable=True)
    )


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")