"""add deskripsi to matkul

Revision ID: b56e05c94d8d
Revises: 1e81d9253295
Create Date: 2026-12-07 22:55:14.237721

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b56e05c94d8d'
down_revision: Union[str, Sequence[str], None] = '1e81d9253295'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
