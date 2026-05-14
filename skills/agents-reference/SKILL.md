---
name: agents-reference
description: Compact role catalog for OMC-style delegation in Cursor (Task types and prompt patterns). Load when choosing who should do what.
disable-model-invocation: true
---

# Agents reference (Cursor mapping)

Use this skill as a **lookup table**. In Cursor there are no `oh-my-claudecode:*` subagents; use **Task** with the types below and spell out the role in the prompt.

## Lanes and roles

| Role | Typical Task type | Prompt should say |
|------|-------------------|-------------------|
| explore | `explore` | Map codebase, find symbols, list relevant files, return paths |
| analyst | `generalPurpose` | Requirements, risks, hidden constraints, acceptance criteria |
| planner | `generalPurpose` | Sequenced plan, milestones, dependencies |
| architect | `generalPurpose` | Boundaries, interfaces, tradeoffs, ADR-style summary |
| debugger | `generalPurpose` or `shell` | Reproduce, bisect, explain root cause; use `shell` if log-heavy |
| executor | `generalPurpose` | Implement, refactor, tests; list files touched |
| verifier | `generalPurpose` | Check completion vs criteria, test adequacy, gaps |
| tracer | `generalPurpose` | Evidence-backed causal trace, hypotheses |
| security-reviewer | `generalPurpose` | Threat model, authz/authn, trust boundaries |
| code-reviewer | `generalPurpose` | Logic, maintainability, API safety, performance |
| test-engineer | `generalPurpose` | Test plan, coverage gaps, flaky hardening |
| designer | `generalPurpose` | UX flows, UI structure, accessibility |
| writer | `generalPurpose` | Docs, migration notes, concise user-facing text |
| qa-tester | `generalPurpose` or `shell` | Runtime validation steps, CLI checks |
| scientist | `generalPurpose` | Data/analysis methodology (when applicable) |
| git-master | `generalPurpose` or `shell` | Branch/commit strategy, history cleanup commands |
| document-specialist | `generalPurpose` | Official docs / SDK facts with citations |
| code-simplifier | `generalPurpose` | Simplify without behavior change |
| critic | `generalPurpose` | Challenge plan/design; list gaps and tests |

## When to delegate

Delegate (Task) for: multi-file work, refactors, non-trivial debugging, reviews, planning, research, verification.

Work inline for: trivial lookups, one-liner answers, single obvious commands.

## Verification sizing

- Small change: quick checks + spot review.
- Standard: tests + lint/typecheck as available.
- Large or security-sensitive: stronger model + separate review pass.
