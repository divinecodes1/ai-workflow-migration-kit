# AI Workflow Migration Report

## Executive Summary

This sample report demonstrates how the production-grade AI Workflow Migration Platform can document migration readiness.

## Summary Metrics

- Total prompts: 3
- Portable prompts: 2
- Prompts needing review: 1
- Total workflows: 3
- High-risk workflows: 1
- Medium-risk workflows: 1
- Low-risk workflows: 1

## Prompt Portability Audit

| Prompt ID | Title | Platform Agnostic | Structured | Status |
|---|---|---:|---:|---|
| prompt-001 | Customer Support Summary | True | True | PASS |
| prompt-002 | DevOps Incident Analysis | True | True | PASS |
| prompt-003 | Marketing Image Brief | False | False | REVIEW |

## Workflow Risk Assessment

| Workflow ID | Name | Risk |
|---|---|---|
| workflow-001 | customer-support-summary | LOW |
| workflow-002 | devops-incident-analysis | MEDIUM |
| workflow-003 | marketing-image-generation | HIGH |

## Recommended Migration Plan

1. Freeze canonical prompts before cutover.
2. Store all reusable prompts in a platform-independent Prompt Vault.
3. Assign owners for shared assets and API integrations.
4. Run both platforms in parallel for high-risk workflows.
5. Test the target platform with real workflows and representative inputs.
6. Document output differences and acceptance criteria.
7. Keep rollback plans for business-critical workflows.
8. Monitor quality and user feedback after cutover.
