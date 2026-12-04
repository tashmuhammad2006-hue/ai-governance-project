# AI Governance Project

Laboratory Work 7 project demonstrating basic AI Governance controls, governance documentation, unit testing with `pytest`, and automated verification via GitHub Actions.

## Repository Structure

- `.github/workflows/governance-checks.yml` — CI/CD workflow that verifies governance artifacts and runs test suites on `push` and `pull_request`
- `app/` — core application and governance control modules:
  - `privacy.py` — masks email addresses (`[EMAIL]`) and phone numbers (`[PHONE]`)
  - `human_review.py` — routes sensitive requests to `PENDING REVIEW` for human oversight
  - `audit_logger.py` — writes structured audit events while filtering sensitive keys and raw PII
  - `assistant.py` — request orchestration module
- `governance/` — AI governance artifacts:
  - `risk-register.csv` — AI risk register (`RSK-001`–`RSK-005`) with likelihood, impact, risk level, mitigations, and owners
  - `ai-governance-policy.md` — AI governance policy covering scope, data protection, human oversight, transparency, audit logging, and incident reporting
- `tests/` — unit tests for privacy, human oversight, and audit logging controls

## Running Tests Locally

Activate the virtual environment and run `pytest`:

```bash
pytest -v