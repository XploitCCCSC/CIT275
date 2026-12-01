from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass


ALLOWED_CATEGORIES = {"account", "hardware", "network", "software", "other"}
ALLOWED_PRIORITIES = {"low", "medium", "high"}


@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    text: str


@dataclass(frozen=True)
class TriageResult:
    ticket_id: str
    category: str
    priority: str
    summary: str
    recommended_action: str
    source: str

    def to_json(self) -> str:
        return json.dumps(asdict(self), sort_keys=True)


def load_ticket(line: str) -> Ticket:
    record = json.loads(line)
    if not isinstance(record, dict) or not all(isinstance(record.get(k), str) for k in ("ticket_id", "text")):
        raise ValueError("Each ticket needs string ticket_id and text fields in a JSON object")
    ticket_id = record["ticket_id"].strip()
    text = record["text"].strip()
    if not ticket_id or not text:
        raise ValueError("Each ticket needs non-empty ticket_id and text fields")
    return Ticket(ticket_id=ticket_id, text=text)


def redact_secrets(text: str) -> str:
    """Redact common training-only secret shapes before any cloud request."""
    patterns = [
        (r"(?i)(password\s*[:=]\s*)\S+", r"\1[REDACTED]"),
        (r"(?i)(api[_ -]?key\s*[:=]\s*)\S+", r"\1[REDACTED]"),
        (r"(?i)(token\s*[:=]\s*)\S+", r"\1[REDACTED]"),
        (r"AKIA[0-9A-Z]{16}", "[REDACTED_AWS_KEY]"),
    ]
    result = text
    for pattern, replacement in patterns:
        result = re.sub(pattern, replacement, result)
    return result


def validate_model_payload(payload: dict[str, object], ticket_id: str) -> TriageResult:
    keys = ("category", "priority", "summary", "recommended_action")
    if not isinstance(payload, dict) or not all(isinstance(payload.get(k), str) for k in keys):
        raise ValueError("Model output needs category, priority, summary, and recommended_action as strings")
    category = payload["category"].strip().lower()
    priority = payload["priority"].strip().lower()
    summary = payload["summary"].strip()
    recommended_action = payload["recommended_action"].strip()
    if category not in ALLOWED_CATEGORIES:
        raise ValueError(f"Unsupported category: {category}")
    if priority not in ALLOWED_PRIORITIES:
        raise ValueError(f"Unsupported priority: {priority}")
    if not summary or not recommended_action:
        raise ValueError("Model output omitted summary or recommended_action")
    return TriageResult(
        ticket_id=ticket_id,
        category=category,
        priority=priority,
        summary=summary,
        recommended_action=recommended_action,
        source="gemini",
    )
