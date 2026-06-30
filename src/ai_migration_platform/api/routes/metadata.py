from fastapi import APIRouter

from ai_migration_platform.core.config import get_settings

router = APIRouter(prefix="/metadata", tags=["metadata"])


@router.get("")
async def metadata():
    settings = get_settings()
    return {
        "name": settings.name,
        "environment": settings.env,
        "version": "1.0.0",
        "capabilities": [
            "prompt-portability-audit",
            "workflow-risk-scoring",
            "mock-output-evaluation",
            "migration-report-generation",
        ],
    }
