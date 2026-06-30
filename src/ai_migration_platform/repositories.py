from sqlalchemy.ext.asyncio import AsyncSession

from ai_migration_platform.db.models import MigrationReport
from ai_migration_platform.schemas import MigrationReportResponse


async def save_report(session: AsyncSession, report: MigrationReportResponse) -> MigrationReport:
    entity = MigrationReport(
        title=report.title,
        summary=report.summary,
        markdown=report.markdown,
    )
    session.add(entity)
    await session.commit()
    await session.refresh(entity)
    return entity
