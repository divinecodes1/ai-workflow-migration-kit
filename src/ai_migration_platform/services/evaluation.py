from ai_migration_platform.schemas import EvaluationResult, PromptIn


def mock_old_platform_response(prompt: PromptIn) -> str:
    return (
        f"Previous-platform response for {prompt.use_case}: "
        "detailed explanation with multiple contextual notes."
    )


def mock_new_platform_response(prompt: PromptIn) -> str:
    if "bullet" in prompt.expected_output.lower() or "bullet" in prompt.content.lower():
        return (
            f"- Migrated response for {prompt.use_case}\n"
            "- Key point preserved\n"
            "- Output structure validated"
        )
    return f"Migrated response for {prompt.use_case}: concise, structured, and migration-ready."


def response_similarity_score(old_response: str, new_response: str) -> int:
    old_words = set(old_response.lower().split())
    new_words = set(new_response.lower().split())
    if not old_words:
        return 0
    return round((len(old_words & new_words) / len(old_words)) * 100)


def evaluate_prompt(prompt: PromptIn) -> EvaluationResult:
    old_response = mock_old_platform_response(prompt)
    new_response = mock_new_platform_response(prompt)
    score = response_similarity_score(old_response, new_response)

    return EvaluationResult(
        prompt_id=prompt.id,
        title=prompt.title,
        old_platform_response=old_response,
        new_platform_response=new_response,
        similarity_score=score,
        decision="PASS" if score >= 25 else "REVIEW",
    )


def evaluate_prompt_batch(prompts: list[PromptIn]) -> list[EvaluationResult]:
    return [evaluate_prompt(prompt) for prompt in prompts]
