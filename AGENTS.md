# Agent and contributor rules

Applies to humans and AI agents working in this repo.

## Priorities

Keep everything we own **secure, scalable, and lightweight**. Preliminary choices are adjustable; record changes in the decision log instead of silently overriding them.

## Output style

- Minimal tokens and minimal output. Short, readable code and docs.
- Accuracy over polish. Mark unknowns as `UNKNOWN` or `ASSUMPTION`; never invent facts, figures, laws, or competitor details.
- Cite a source (URL and retrieval date) for every external fact.

## Hard rules

1. No secrets, API keys, customer data, contracts, or NDA material in git. Use `.env` (ignored) and `.env.example`.
2. No legal, regulatory, or safety conclusions without a named source. Flag them for review by a qualified attorney or aviation professional.
3. Cannabis or other regulated-product work is **research-only** until the legal trigger in ADR-002 is met.
4. Nothing in this repo may design, modify, or operate aircraft in a way that bypasses FAA rules, geofences, or Remote ID.
5. Changes to docs marked `ACTIVE` need a decision-log entry if they change direction.

## Workflow

Researcher gathers sourced facts. Planner turns them into scoped tasks. Implementer builds the smallest thing that works with tests. Security auditor reviews before merge. Agent definitions live in `.codex/agents/`; maximum four agents.

## Checks before pushing

```
uv run ruff check . && uv run ruff format --check . && uv run pytest
```
