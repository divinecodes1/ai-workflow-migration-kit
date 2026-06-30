from ai_migration_platform.schemas import WorkflowIn
from ai_migration_platform.services.risk import assess_workflow_risk


def test_high_risk_workflow():
    workflow = WorkflowIn(
        id="w1",
        name="critical",
        owner="Platform",
        business_criticality="high",
        prompts=["p1"],
        shared_assets=["template"],
        integrations=["api"],
        has_parallel_run_plan=False,
        tested_with_real_workflow=False,
    )

    result = assess_workflow_risk(workflow)

    assert result.risk_level == "HIGH"
    assert result.risk_score >= 8
