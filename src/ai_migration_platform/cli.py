from pathlib import Path
import yaml
import typer
from rich.console import Console
from rich.table import Table

from ai_migration_platform.schemas import IntegrationIn, PromptIn, WorkflowIn
from ai_migration_platform.services.audit import audit_prompt_batch
from ai_migration_platform.services.evaluation import evaluate_prompt_batch
from ai_migration_platform.services.report import generate_markdown_report
from ai_migration_platform.services.risk import assess_workflow_batch

app = typer.Typer(help="AI Workflow Migration Platform CLI")
console = Console()


def load_yaml(path: Path) -> dict:
    if not path.exists():
        raise typer.BadParameter(f"File not found: {path}")
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def load_prompts(path: Path) -> list[PromptIn]:
    data = load_yaml(path)
    return [PromptIn(**item) for item in data.get("prompts", [])]


def load_workflows(path: Path) -> list[WorkflowIn]:
    data = load_yaml(path)
    return [WorkflowIn(**item) for item in data.get("workflows", [])]


def load_integrations(path: Path) -> list[IntegrationIn]:
    data = load_yaml(path)
    return [IntegrationIn(**item) for item in data.get("integrations", [])]


@app.command()
def audit(vault: Path = typer.Option(..., help="Path to prompt vault YAML")):
    prompts = load_prompts(vault)
    results = audit_prompt_batch(prompts)

    table = Table(title="Prompt Portability Audit")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Platform Agnostic")
    table.add_column("Structured")
    table.add_column("Status")

    for result in results:
        table.add_row(
            result.id,
            result.title,
            str(result.platform_agnostic),
            str(result.clear_structure),
            result.status,
        )

    console.print(table)


@app.command()
def risk(workflows: Path = typer.Option(..., help="Path to workflows YAML")):
    workflow_items = load_workflows(workflows)
    results = assess_workflow_batch(workflow_items)

    table = Table(title="Workflow Risk Assessment")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Score")
    table.add_column("Risk")

    for result in results:
        table.add_row(result.id, result.name, str(result.risk_score), result.risk_level)

    console.print(table)


@app.command()
def evaluate(vault: Path = typer.Option(..., help="Path to prompt vault YAML")):
    prompts = load_prompts(vault)
    results = evaluate_prompt_batch(prompts)

    table = Table(title="Mock Migration Evaluation")
    table.add_column("Prompt ID")
    table.add_column("Title")
    table.add_column("Similarity")
    table.add_column("Decision")

    for result in results:
        table.add_row(result.prompt_id, result.title, str(result.similarity_score), result.decision)

    console.print(table)


@app.command()
def report(
    vault: Path = typer.Option(..., help="Path to prompt vault YAML"),
    workflows: Path = typer.Option(..., help="Path to workflows YAML"),
    integrations: Path = typer.Option(..., help="Path to integrations YAML"),
    output: Path = typer.Option(Path("migration_report.md"), help="Output Markdown file"),
):
    prompts = load_prompts(vault)
    workflow_items = load_workflows(workflows)
    integration_items = load_integrations(integrations)

    result = generate_markdown_report(
        title="AI Workflow Migration Report",
        prompts=prompts,
        workflows=workflow_items,
        integrations=integration_items,
    )

    output.write_text(result.markdown, encoding="utf-8")
    console.print(f"[green]Report generated:[/green] {output}")


if __name__ == "__main__":
    app()
