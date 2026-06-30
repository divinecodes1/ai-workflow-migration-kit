# Migration Runbook

## Phase 1: Discovery

- Identify all AI workflows.
- Export prompts, conversations, generated assets, and integrations.
- Identify shared workflows and owners.
- Identify platform-specific features.

## Phase 2: Prompt Vault

- Move canonical prompts into Git.
- Add owners and use cases.
- Add expected output contracts.
- Add review status.

## Phase 3: Testing

- Run old and new platforms in parallel.
- Test real workflows.
- Compare output structure, correctness, tone, and length.
- Document differences.

## Phase 4: Risk Control

- Prioritize high-risk workflows.
- Prepare rollback plans.
- Confirm integrations.
- Train users.

## Phase 5: Cutover

- Freeze source prompts.
- Export final assets.
- Switch users in groups.
- Monitor quality and support tickets.

## Phase 6: Post-migration

- Remove deprecated prompts.
- Archive source platform exports.
- Update documentation.
- Run a lessons-learned review.
