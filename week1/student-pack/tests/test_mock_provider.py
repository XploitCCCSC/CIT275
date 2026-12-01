from helpdesk_triage.core import Ticket
import pytest

from helpdesk_triage.providers import GeminiProvider, MockProvider


def test_mock_provider_classifies_network_ticket() -> None:
    result = MockProvider().triage(Ticket("T-100", "Campus WiFi outage; I cannot work"))
    assert result.category == "network"
    assert result.priority == "high"
    assert result.source == "mock"


def test_mock_provider_redacts_ticket_summary() -> None:
    result = MockProvider().triage(Ticket("T-101", "password=training-only"))
    assert "training-only" not in result.summary


def test_gemini_provider_requires_an_explicit_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        GeminiProvider()
