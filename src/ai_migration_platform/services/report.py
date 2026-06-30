from ai_migration_platform.schemas import (
    EvaluationResult,
    IntegrationIn,
    MigrationReportResponse,
    PromptAuditResult,
    PromptIn,
    WorkflowIn,
    WorkflowRiskResult,
)
from ai_migration_platform.services.audit import audit_prompt_batch
from ai_migration_platform.services.evaluation import evaluate_prompt_batch
from ai_migration_platform.services.risk import assess_workflow_batch


def build_summary(
    audits: list[PromptAuditResult],
    risks: list[WorkflowRiskResult],
    evaluations: list[EvaluationResult],
) -> dict:
    return {
        "total_prompts": len(audits),
        "portable_prompts": sum(1 for item in audits if item.status == "PASS"),
        "prompts_needing_review": sum(1 for item in audits if item.status == "REVIEW"),
        "total_workflows": len(risks),
        "high_risk_workflows": sum(1 for item in risks if item.risk_level == "HIGH"),
        "medium_risk_workflows": sum(1 for item in risks if item.risk_level == "MEDIUM"),
        "low_risk_workflows": sum(1 for item in risks if item.risk_level == "LOW"),
        "evaluation_passed": sum(1 for item in evaluations if item.decision == "PASS"),
        "evaluation_needs_review": sum(1 for item in evaluations if item.decision == "REVIEW"),
    }


def generate_markdown_report(
    title: str,
    prompts: list[PromptIn],
    workflows: list[WorkflowIn],
    integrations: list[IntegrationIn],
) -> MigrationReportResponse:
    audits = audit_prompt_batch(prompts)
    risks = assess_workflow_batch(workflows)
    evaluations = evaluate_prompt_batch(prompts)
    summary = build_summary(audits, risks, evaluations)

    lines: list[str] = [
        f"# {title}",
        "",
        "## Executive Summary",
        "",
        "This report summarizes AI platform migration readiness across prompts, workflows, integrations, risk, and output evaluation.",
        "",
        "## Summary Metrics",
        "",
        f"- Total prompts: {summary['total_prompts']}",
        f"- Portable prompts: {summary['portable_prompts']}",
        f"- Prompts needing review: {summary['prompts_needing_review']}",
        f"- Total workflows: {summary['total_workflows']}",
        f"- High-risk workflows: {summary['high_risk_workflows']}",
        f"- Medium-risk workflows: {summary['medium_risk_workflows']}",
        f"- Low-risk workflows: {summary['low_risk_workflows']}",
        "",
        "## Prompt Portability Audit",
        "",
        "| Prompt ID | Title | Platform Agnostic | Structured | Length Control | Output Format | Status |",
        "|---|---|---:|---:|---:|---:|---|",
    ]

    for audit in audits:
        lines.append(
            f"| {audit.id} | {audit.title} | {audit.platform_agnostic} | "
            f"{audit.clear_structure} | {audit.length_control_defined} | "
            f"{audit.output_format_defined} | {audit.status} |"
        )

    lines.extend([
        "",
        "## Workflow Risk Assessment",
        "",
        "| Workflow ID | Name | Score | Risk | Main Reasons |",
        "|---|---|---:|---|---|",
    ])

    for risk in risks:
        reason_text = "; ".join(risk.reasons)
        lines.append(f"| {risk.id} | {risk.name} | {risk.risk_score} | {risk.risk_level} | {reason_text} |")

    lines.extend([
        "",
        "## Integration Inventory",
        "",
        "| Integration ID | Name | Source | Target | Auth | Status |",
        "|---|---|---|---|---|---|",
    ])

    for integration in integrations:
        lines.append(
            f"| {integration.id} | {integration.name} | {integration.source_platform} | "
            f"{integration.target_platform} | {integration.authentication} | {integration.migration_status} |"
        )

    lines.extend([
        "",
        "## Evaluation Results",
        "",
        "| Prompt ID | Title | Similarity Score | Decision |",
        "|---|---|---:|---|",
    ])

    for evaluation in evaluations:
        lines.append(
            f"| {evaluation.prompt_id} | {evaluation.title} | "
            f"{evaluation.similarity_score} | {evaluation.decision} |"
        )

    lines.extend([
        "",
        "## Recommended Migration Plan",
        "",
        "1. Freeze canonical prompts before cutover.",
        "2. Store all reusable prompts in a platform-independent Prompt Vault.",
        "3. Assign owners for shared assets and API integrations.",
        "4. Run both platforms in parallel for high-risk workflows.",
        "5. Test the target platform with real workflows and representative inputs.",
        "6. Document output differences and acceptance criteria.",
        "7. Keep rollback plans for business-critical workflows.",
        "8. Monitor quality and user feedback after cutover.",
        "",
    ])

    return MigrationReportResponse(title=title, summary=summary, markdown="\n".join(lines))
