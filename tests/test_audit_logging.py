import json

from app.audit_logger import (
    EVENT_AI_RESPONSE_GENERATED,
    EVENT_GOVERNANCE_CONTROL_TRIGGERED,
    EVENT_HUMAN_REVIEW_REQUESTED,
    EVENT_PII_MASKING_TRIGGERED,
    EVENT_USER_REQUEST_RECEIVED,
    log_audit_event,
)


def test_audit_events_logged_without_secrets_or_pii(tmp_path):
    log_path = tmp_path / "audit.log"
    expected_events = [
        EVENT_USER_REQUEST_RECEIVED,
        EVENT_PII_MASKING_TRIGGERED,
        EVENT_HUMAN_REVIEW_REQUESTED,
        EVENT_AI_RESPONSE_GENERATED,
        EVENT_GOVERNANCE_CONTROL_TRIGGERED,
    ]

    for event in expected_events:
        log_audit_event(
            event,
            metadata={"api_key": "secret-123", "email": "user@example.com", "ok": True},
            log_file=log_path,
        )

    lines = log_path.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 5

    records = [json.loads(line) for line in lines]
    assert [r["event_type"] for r in records] == expected_events

    for r in records:
        assert "timestamp" in r and r["timestamp"]
        assert "api_key" not in r["metadata"]
        assert "email" not in r["metadata"]