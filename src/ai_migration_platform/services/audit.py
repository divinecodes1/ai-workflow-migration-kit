from ai_migration_platform.schemas import PromptAuditResult, PromptIn


PLATFORM_SPECIFIC_TERMS = [
    "chatgpt",
    "gemini",
    "claude",
    "copilot",
    "custom gpt",
    "gem",
    "use canvas",
    "click regenerate",
    "browse button",
]

STRUCTURE_MARKERS = ["role:", "task:", "context:", "constraints:", "output:"]
LENGTH_TERMS = ["under", "maximum", "max", "words", "bullets", "concise", "short"]
OUTPUT_TERMS = ["json", "table", "bullet", "markdown", "format", "return", "output"]


def audit_prompt(prompt: PromptIn) -> PromptAuditResult:
    text = prompt.content.lower()
    recommendations: list[str] = []

    platform_agnostic = not any(term in text for term in PLATFORM_SPECIFIC_TERMS)
    if not platform_agnostic:
        recommendations.append("Remove platform-specific references such as Custom GPT, Gem, Canvas, or regenerate buttons.")

    clear_structure = sum(marker in text for marker in STRUCTURE_MARKERS) >= 3
    if not clear_structure:
        recommendations.append("Add clear sections such as Role, Context, Task, Constraints, and Output.")

    length_control_defined = any(term in text for term in LENGTH_TERMS)
    if not length_control_defined:
        recommendations.append("Define answer length, for example: under 120 words or exactly 3 bullets.")

    output_format_defined = any(term in text for term in OUTPUT_TERMS)
    if not output_format_defined:
        recommendations.append("Define expected output structure, for example Markdown table, JSON, or bullet list.")

    status = "PASS" if all([
        platform_agnostic,
        clear_structure,
        length_control_defined,
        output_format_defined,
    ]) else "REVIEW"

    return PromptAuditResult(
        id=prompt.id,
        title=prompt.title,
        platform_agnostic=platform_agnostic,
        clear_structure=clear_structure,
        length_control_defined=length_control_defined,
        output_format_defined=output_format_defined,
        status=status,
        recommendations=recommendations,
    )


def audit_prompt_batch(prompts: list[PromptIn]) -> list[PromptAuditResult]:
    return [audit_prompt(prompt) for prompt in prompts]
