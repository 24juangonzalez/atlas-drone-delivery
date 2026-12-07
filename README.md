# Atlas (working name)

**Atlas** is the working name of an AI-driven drone delivery startup concept. The company name is undecided.

- **Founders:** Juan Gonzalez (engineering/data) and Shawn Sebastian Punch (mechanical engineering, business review).
- **First market:** food and grocery delivery in Kyle, Buda and San Marcos, TX.
- **Future vertical (gated):** regulated products such as cannabis, only if and when Texas law allows it. See [ADR-002](docs/governance/DECISIONS.md).

This repository is **private** and holds planning documents, research, and a small Python prototype. Nothing here is legal, regulatory, or financial advice, and no figure is validated unless a document says so.

## Status

Pre-validation. No customers, partners, aircraft, funding, or regulatory approvals exist. Every number in the repo is an assumption until it cites evidence.

## Start here

1. [Documentation map](docs/README.md): which docs are active vs. proposals.
2. [Decision log](docs/governance/DECISIONS.md): what we decided and why.
3. [Operating principles](docs/company/PRINCIPLES.md).
4. [Research plan](docs/research/README.md): the questions that decide go/no-go.

## Prototype

```
uv sync
uv run pytest
uv run ruff check .
```

The only code today is a unit-economics calculator (`src/atlas_delivery/economics.py`) so we can test whether per-delivery cost can work before building anything else. It uses assumptions only; no real data.

## Repository structure

```
docs/
  company/      vision, principles, business plan skeleton
  governance/   decision log (ADRs)
  research/     competitors, regulatory, market, validation plan
  technical/    architecture, security and safety
src/atlas_delivery/   prototype code
tests/                known-answer tests
.codex/agents/        researcher, planner, implementer, security auditor
```

## Rules

Read [AGENTS.md](AGENTS.md) and [SECURITY_AND_SAFETY](docs/technical/SECURITY_AND_SAFETY.md) before contributing. Never commit credentials, customer data, contracts, private interview notes, or anything from a partner under NDA.
