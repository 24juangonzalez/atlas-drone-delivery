# Architecture (PROPOSAL)

Candidate shape only; nothing beyond the economics calculator is built.

```mermaid
flowchart LR
  Order[Order intake] --> Plan[Route and feasibility planning]
  Plan --> Safety[Airspace, weather, geofence checks]
  Safety --> Dispatch[Fleet dispatch]
  Dispatch --> Track[Tracking and logging]
  Track --> Report[Reports and unit economics]
```

Principles: secure by default, lightweight, deterministic where safety-relevant, human approval for any flight authorization. Data sources to evaluate: NWS weather, airspace data, mapping. Add provider code only after an approved requirement defines its data contract and tests.
