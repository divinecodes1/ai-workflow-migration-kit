from ai_migration_platform.schemas import PromptIn
from ai_migration_platform.services.audit import audit_prompt


def test_portable_prompt_passes_audit():
    prompt = PromptIn(
        id="p1",
        title="Portable",
        owner="Ops",
        use_case="summary",
        expected_output="3 bullets",
        tags=[],
        content=(
            "Role: You are an assistant. "
            "Context: The user provides incident notes. "
            "Task: Summarize the notes. "
            "Constraints: Keep under 100 words. "
            "Output: Return 3 bullet points."
        ),
    )

    result = audit_prompt(prompt)

    assert result.status == "PASS"
    assert result.platform_agnostic is True


def test_platform_specific_prompt_needs_review():
    prompt = PromptIn(
        id="p2",
        title="Specific",
        owner="Ops",
        use_case="image",
        expected_output="image",
        tags=[],
        content="Use custom GPT image mode and click regenerate.",
    )

    result = audit_prompt(prompt)

    assert result.status == "REVIEW"
    assert result.platform_agnostic is False
