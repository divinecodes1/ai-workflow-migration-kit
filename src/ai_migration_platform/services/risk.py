from ai_migration_platform.schemas import WorkflowIn, WorkflowRiskResult


def assess_workflow_risk(workflow: WorkflowIn) -> WorkflowRiskResult:
    score = 0
    reasons: list[str] = []
    recommendations: list[str] = []

    criticality = workflow.business_criticality.lower()
    if criticality == "high":
        score += 3
        reasons.append("High business criticality.")
        recommendations.append("Run old and new platforms in parallel before cutover.")
    elif criticality == "medium":
        score += 2
        reasons.append("Medium business criticality.")
    else:
        score += 1
        reasons.append("Low business criticality.")

    if workflow.shared_assets:
        score += 1
        reasons.append("Workflow depends on shared assets.")
        recommendations.append("Assign an owner for each shared asset and confirm it is exported.")

    if workflow.integrations:
        score += 2
        reasons.append("Workflow depends on API or system integrations.")
        recommendations.append("Test integration authentication and data contracts on the target platform.")

    if not workflow.has_parallel_run_plan:
        score += 2
        reasons.append("No parallel run plan exists.")
        recommendations.append("Create a parallel run plan with acceptance criteria.")

    if not workflow.tested_with_real_workflow:
        score += 2
        reasons.append("Workflow has not been tested using real production-like inputs.")
        recommendations.append("Test with real workflow examples before migration cutover.")

    if score >= 8:
        risk = "HIGH"
    elif score >= 5:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return WorkflowRiskResult(
        id=workflow.id,
        name=workflow.name,
        risk_level=risk,
        risk_score=score,
        reasons=reasons,
        recommendations=recommendations,
    )


def assess_workflow_batch(workflows: list[WorkflowIn]) -> list[WorkflowRiskResult]:
    return [assess_workflow_risk(workflow) for workflow in workflows]
