from alembic import op
import sqlalchemy as sa

revision = 'head'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'migrations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=255), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )

    op.create_index(op.f('ix_migrations_name'), 'migrations', ['name'], unique=True)

def downgrade():
    op.drop_index(op.f('ix_migrations_name'), table_name='migrations')
    op.drop_table('migrations')
