from fastapi import APIRouter

from ai_migration_platform.schemas import WorkflowIn, WorkflowRiskResult
from ai_migration_platform.services.risk import assess_workflow_risk, assess_workflow_batch

router = APIRouter(prefix="/workflows", tags=["workflows"])


@router.post("/risk", response_model=WorkflowRiskResult)
async def workflow_risk(workflow: WorkflowIn):
    return assess_workflow_risk(workflow)


@router.post("/risk/batch", response_model=list[WorkflowRiskResult])
async def workflow_risk_batch(workflows: list[WorkflowIn]):
    return assess_workflow_batch(workflows)
