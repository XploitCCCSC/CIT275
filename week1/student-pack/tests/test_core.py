import json

import pytest

from helpdesk_triage.core import load_ticket, redact_secrets, validate_model_payload


def test_load_ticket_requires_id_and_text() -> None:
    with pytest.raises(ValueError):
        load_ticket('{"ticket_id": "", "text": "hello"}')


def test_redact_secrets_removes_training_values() -> None:
    redacted = redact_secrets("password=hunter2 api_key=abc AKIAABCDEFGHIJKLMNOP")
    assert "hunter2" not in redacted
    assert "abc" not in redacted
    assert "AKIAABCDEFGHIJKLMNOP" not in redacted
    assert redacted.count("REDACTED") == 3


def test_redact_secrets_redacts_tokens() -> None:
    redacted = redact_secrets("token=tok_dummy_88412aa99")
    assert "tok_dummy_88412aa99" not in redacted
    assert "[REDACTED]" in redacted


def test_validate_model_payload_rejects_unknown_priority() -> None:
    with pytest.raises(ValueError):
        validate_model_payload(
            {"category": "network", "priority": "urgent", "summary": "x", "recommended_action": "y"},
            "T-1",
        )


def test_validate_model_payload_accepts_expected_shape() -> None:
    result = validate_model_payload(
        {"category": "network", "priority": "high", "summary": "Outage", "recommended_action": "Escalate"},
        "T-1",
    )
    assert json.loads(result.to_json())["source"] == "gemini"
