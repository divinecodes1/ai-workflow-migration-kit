from fastapi import APIRouter

from ai_migration_platform.schemas import PromptAuditResult, PromptIn, EvaluationResult
from ai_migration_platform.services.audit import audit_prompt, audit_prompt_batch
from ai_migration_platform.services.evaluation import evaluate_prompt, evaluate_prompt_batch

router = APIRouter(prefix="/prompts", tags=["prompts"])


@router.post("/audit", response_model=PromptAuditResult)
async def audit_single_prompt(prompt: PromptIn):
    return audit_prompt(prompt)


@router.post("/audit/batch", response_model=list[PromptAuditResult])
async def audit_many_prompts(prompts: list[PromptIn]):
    return audit_prompt_batch(prompts)


@router.post("/evaluate", response_model=EvaluationResult)
async def evaluate_single_prompt(prompt: PromptIn):
    return evaluate_prompt(prompt)


@router.post("/evaluate/batch", response_model=list[EvaluationResult])
async def evaluate_many_prompts(prompts: list[PromptIn]):
    return evaluate_prompt_batch(prompts)
