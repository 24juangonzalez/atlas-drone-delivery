# Decision log

Format: ID, date, status, decision, reason, revisit trigger. Everything is adjustable.

## ADR-001: Food and grocery delivery first
- **Date:** 2026-12-07 | **Status:** accepted (founder-adjustable)
- **Decision:** Start with food and grocery delivery for Kyle, Buda and San Marcos, TX.
- **Reason:** Legal market exists today, so real data can be collected now. Shares the hard core (aviation rules, routing, fleet ops, unit economics) with any later vertical.
- **Revisit:** if research shows no viable regulatory path or unit economics.

## ADR-002: Regulated products (cannabis) are a gated future vertical
- **Date:** 2026-12-07 | **Status:** accepted (founder-adjustable)
- **Decision:** Document the idea, but do research only. No operational design, merchants, or customers until all trigger items in `research/REGULATORY.md` are met.
- **Trigger (all required):** Texas law permits the product category for retail sale and delivery; licensing path is identified by counsel; federal aviation and any federal restrictions on carrying the product by air are reviewed by counsel; banking and insurance options are confirmed.
- **Reason:** Legal and federal uncertainty is the dominant risk and should not shape the first build.

## ADR-003: Private repo, no sensitive records
- **Date:** 2026-12-07 | **Status:** accepted
- **Decision:** Repo stays private; no credentials, customer data, contracts, or NDA material.

## ADR-004: Build vs. buy aircraft undecided
- **Date:** 2026-12-07 | **Status:** open
- **Context:** Leaning toward an own fleet while open to others' aircraft or partner/reseller models. Decide after the regulatory and economics research.
