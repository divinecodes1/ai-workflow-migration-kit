from datetime import datetime
from sqlalchemy import Boolean, DateTime, Integer, String, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column

from ai_migration_platform.db.base import Base


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class PromptTemplate(Base, TimestampMixin):
    __tablename__ = "prompt_templates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    external_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    owner: Mapped[str] = mapped_column(String(255))
    use_case: Mapped[str] = mapped_column(String(500))
    content: Mapped[str] = mapped_column(Text)
    expected_output: Mapped[str] = mapped_column(Text)
    tags: Mapped[list[str]] = mapped_column(JSON, default=list)


class WorkflowInventory(Base, TimestampMixin):
    __tablename__ = "workflow_inventory"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    external_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    owner: Mapped[str] = mapped_column(String(255))
    business_criticality: Mapped[str] = mapped_column(String(50))
    prompts: Mapped[list[str]] = mapped_column(JSON, default=list)
    shared_assets: Mapped[list[str]] = mapped_column(JSON, default=list)
    integrations: Mapped[list[str]] = mapped_column(JSON, default=list)
    has_parallel_run_plan: Mapped[bool] = mapped_column(Boolean, default=False)
    tested_with_real_workflow: Mapped[bool] = mapped_column(Boolean, default=False)


class IntegrationInventory(Base, TimestampMixin):
    __tablename__ = "integration_inventory"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    external_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    source_platform: Mapped[str] = mapped_column(String(255))
    target_platform: Mapped[str] = mapped_column(String(255))
    authentication: Mapped[str] = mapped_column(String(255))
    migration_status: Mapped[str] = mapped_column(String(100))
    notes: Mapped[str] = mapped_column(Text, default="")


class MigrationReport(Base, TimestampMixin):
    __tablename__ = "migration_reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255))
    summary: Mapped[dict] = mapped_column(JSON, default=dict)
    markdown: Mapped[str] = mapped_column(Text)
