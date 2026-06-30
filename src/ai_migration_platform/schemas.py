from pydantic import BaseModel, Field


class PromptIn(BaseModel):
    id: str = Field(..., examples=["prompt-001"])
    title: str
    owner: str
    use_case: str
    content: str
    expected_output: str
    tags: list[str] = []


class PromptAuditResult(BaseModel):
    id: str
    title: str
    platform_agnostic: bool
    clear_structure: bool
    length_control_defined: bool
    output_format_defined: bool
    status: str
    recommendations: list[str]


class WorkflowIn(BaseModel):
    id: str
    name: str
    owner: str
    business_criticality: str = Field(..., pattern="^(low|medium|high|LOW|MEDIUM|HIGH)$")
    prompts: list[str] = []
    shared_assets: list[str] = []
    integrations: list[str] = []
    has_parallel_run_plan: bool = False
    tested_with_real_workflow: bool = False


class WorkflowRiskResult(BaseModel):
    id: str
    name: str
    risk_level: str
    risk_score: int
    reasons: list[str]
    recommendations: list[str]


class IntegrationIn(BaseModel):
    id: str
    name: str
    source_platform: str
    target_platform: str
    authentication: str
    migration_status: str
    notes: str = ""


class EvaluationResult(BaseModel):
    prompt_id: str
    title: str
    old_platform_response: str
    new_platform_response: str
    similarity_score: int
    decision: str


class MigrationReportRequest(BaseModel):
    title: str = "AI Workflow Migration Report"
    prompts: list[PromptIn]
    workflows: list[WorkflowIn]
    integrations: list[IntegrationIn] = []


class MigrationReportResponse(BaseModel):
    title: str
    summary: dict
    markdown: str
