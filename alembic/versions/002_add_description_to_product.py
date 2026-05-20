"""Add description field to products

Revision ID: 002
Revises: 001
Create Date: 2024-01-02 00:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add description column with default value."""
    # Add the column as nullable first
    op.add_column(
        'products',
        sa.Column('description', sa.Text(), nullable=True, server_default='')
    )
    
    # Update existing rows with default description
    op.execute("UPDATE products SET description = 'No description available' WHERE description IS NULL")
    
    # Make the column NOT NULL
    op.alter_column('products', 'description', nullable=False)


def downgrade() -> None:
    """Remove description column."""
    op.drop_column('products', 'description')