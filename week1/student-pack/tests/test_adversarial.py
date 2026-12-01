import csv
import json
from pathlib import Path
import pytest
from helpdesk_triage.core import load_ticket, validate_model_payload, redact_secrets
from helpdesk_triage.providers import MockProvider
from helpdesk_triage.core import Ticket
from lab_support.runner import run_week, local_request, fit_token_model, predict_token_model, TRAINING_TICKETS

@pytest.mark.parametrize('raw', ['[]', 'null', '1', '{"ticket_id":null,"text":"x"}', '{"ticket_id":"a","text":{}}'])
def test_ticket_rejects_non_string_fields(raw):
    with pytest.raises(ValueError): load_ticket(raw)

@pytest.mark.parametrize('payload', [[],None,{}, {'category':'account','priority':'high','summary':None,'recommended_action':'x'}])
def test_model_rejects_missing_or_null_fields(payload):
    with pytest.raises(ValueError): validate_model_payload(payload,'T1')

def test_local_endpoint_really_rejects_bad_input():
    assert local_request({})[0] == 400
    assert local_request({'text':None})[0] == 400
    assert local_request({'text':'wifi is down'}) == (200,'network')

def test_learned_model_uses_training_not_expected_labels():
    model=fit_token_model(TRAINING_TICKETS)
    assert predict_token_model('VPN disconnects',model)=='network'
    assert predict_token_model('unrelated gibberish',model)=='other'

def test_secret_redaction_has_explicit_limits():
    assert 'not-a-real-secret' not in redact_secrets('password=not-a-real-secret')
    # This is a shape-based teaching example, not a full personal-data filter.
    assert 'demo@example.invalid' in redact_secrets('demo@example.invalid')

def test_mock_does_not_claim_to_be_cloud():
    assert MockProvider().triage(Ticket('T1','wifi down')).source=='mock'

def test_rag_does_not_grade_itself_from_expected_answers(tmp_path: Path):
    run_week(12,tmp_path)
    with (tmp_path/'week12/week12_results.csv').open(encoding='utf-8') as handle:
        rows=list(csv.DictReader(handle))
    assert len(rows)==12
    assert all(row['answer_status']!='answer' for row in rows)
    assert all(row['citation_status']!='pass' for row in rows)
    assert any('[' in row['answer'] for row in rows)

def test_capstone_helper_does_not_fake_a_test_pass(tmp_path: Path):
    result=run_week(16,tmp_path)
    check=json.loads((tmp_path/'week16/week16_capstone_check.json').read_text(encoding='utf-8'))
    assert result['status']=='template_only'
    assert check['clean_folder_test_result'] is None

def test_measurements_are_real_local_not_saas(tmp_path: Path):
    result=run_week(15,tmp_path)
    assert result['cloud_cost_measured'] is False
    with (tmp_path/'week15/week15_results.csv').open(encoding='utf-8') as handle:
        rows=list(csv.DictReader(handle))
    assert {r['configuration'] for r in rows}=={'original-keyword','learned-token'}
    assert all(float(r['latency_ms'])>=0 for r in rows)
