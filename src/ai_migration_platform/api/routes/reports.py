from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ai_migration_platform.db.session import get_db_session
from ai_migration_platform.repositories import save_report
from ai_migration_platform.schemas import MigrationReportRequest, MigrationReportResponse
from ai_migration_platform.services.report import generate_markdown_report

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/migration", response_model=MigrationReportResponse)
async def create_migration_report(payload: MigrationReportRequest):
    return generate_markdown_report(
        title=payload.title,
        prompts=payload.prompts,
        workflows=payload.workflows,
        integrations=payload.integrations,
    )


@router.post("/migration/save")
async def create_and_save_migration_report(
    payload: MigrationReportRequest,
    session: AsyncSession = Depends(get_db_session),
):
    report = generate_markdown_report(
        title=payload.title,
        prompts=payload.prompts,
        workflows=payload.workflows,
        integrations=payload.integrations,
    )
    entity = await save_report(session, report)
    return {"id": entity.id, "title": entity.title, "summary": entity.summary}
