"""Create feedback table."""
from alembic import op
import sqlalchemy as sa

revision = "0001_create_feedback"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "feedback",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("source", sa.String(length=40), nullable=False),
        sa.Column("rating", sa.Integer(), nullable=False),
        sa.Column("comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_feedback_id", "feedback", ["id"])
    op.create_index("ix_feedback_source", "feedback", ["source"])
    op.create_index("ix_feedback_created_at", "feedback", ["created_at"])

def downgrade():
    op.drop_index("ix_feedback_created_at", table_name="feedback")
    op.drop_index("ix_feedback_source", table_name="feedback")
    op.drop_index("ix_feedback_id", table_name="feedback")
    op.drop_table("feedback")
