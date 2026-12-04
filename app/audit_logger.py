import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_LOG_PATH = Path("logs/audit.log")

EVENT_USER_REQUEST_RECEIVED = "USER_REQUEST_RECEIVED"
EVENT_PII_MASKING_TRIGGERED = "PII_MASKING_TRIGGERED"
EVENT_HUMAN_REVIEW_REQUESTED = "HUMAN_REVIEW_REQUESTED"
EVENT_AI_RESPONSE_GENERATED = "AI_RESPONSE_GENERATED"
EVENT_GOVERNANCE_CONTROL_TRIGGERED = "GOVERNANCE_CONTROL_TRIGGERED"

FORBIDDEN_KEYS = {
    "password", "passwd", "secret", "api_key", "apikey",
    "token", "access_token", "authorization", "email", "phone", "raw_input",
}


def _sanitize_metadata(metadata: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    if not metadata:
        return {}
    return {k: v for k, v in metadata.items() if k.lower() not in FORBIDDEN_KEYS}


def log_audit_event(
    event_type: str,
    metadata: Optional[Dict[str, Any]] = None,
    log_file: Optional[os.PathLike | str] = None,
) -> Dict[str, Any]:
    target_path = Path(log_file) if log_file is not None else DEFAULT_LOG_PATH
    target_path.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "metadata": _sanitize_metadata(metadata),
    }

    with target_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record