"""initial tables

Revision ID: 0001_initial
Revises:
Create Date: 2026-06-30
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "0001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "prompt_templates",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("external_id", sa.String(length=128), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("owner", sa.String(length=255), nullable=False),
        sa.Column("use_case", sa.String(length=500), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("expected_output", sa.Text(), nullable=False),
        sa.Column("tags", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_prompt_templates_external_id", "prompt_templates", ["external_id"], unique=True)

    op.create_table(
        "workflow_inventory",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("external_id", sa.String(length=128), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("owner", sa.String(length=255), nullable=False),
        sa.Column("business_criticality", sa.String(length=50), nullable=False),
        sa.Column("prompts", sa.JSON(), nullable=False),
        sa.Column("shared_assets", sa.JSON(), nullable=False),
        sa.Column("integrations", sa.JSON(), nullable=False),
        sa.Column("has_parallel_run_plan", sa.Boolean(), nullable=False),
        sa.Column("tested_with_real_workflow", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_workflow_inventory_external_id", "workflow_inventory", ["external_id"], unique=True)

    op.create_table(
        "integration_inventory",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("external_id", sa.String(length=128), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("source_platform", sa.String(length=255), nullable=False),
        sa.Column("target_platform", sa.String(length=255), nullable=False),
        sa.Column("authentication", sa.String(length=255), nullable=False),
        sa.Column("migration_status", sa.String(length=100), nullable=False),
        sa.Column("notes", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_integration_inventory_external_id", "integration_inventory", ["external_id"], unique=True)

    op.create_table(
        "migration_reports",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("summary", sa.JSON(), nullable=False),
        sa.Column("markdown", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("migration_reports")
    op.drop_index("ix_integration_inventory_external_id", table_name="integration_inventory")
    op.drop_table("integration_inventory")
    op.drop_index("ix_workflow_inventory_external_id", table_name="workflow_inventory")
    op.drop_table("workflow_inventory")
    op.drop_index("ix_prompt_templates_external_id", table_name="prompt_templates")
    op.drop_table("prompt_templates")
