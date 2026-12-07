# Security and safety (ACTIVE, mandatory)

## Security
- No secrets, customer data, contracts, or NDA material in git. Use `.env`.
- Minimal dependencies; pin via `uv.lock`; review before adding.
- Least-privilege tokens for any integration; rotate on exposure.
- Security auditor reviews changes before merge.

## Aviation and public safety
- No software or hardware work that bypasses FAA rules, geofencing, or Remote ID.
- Physical tests only where legal and with qualified supervision; start with simulation and ground tests.
- Keep payload within aircraft ratings; log every flight when operations begin.
- Safety conclusions require a cited source and a qualified reviewer.

## Regulated products
- Research only until the ADR-002 trigger is met.
