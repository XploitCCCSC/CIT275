from pathlib import Path

from lab_support.runner import HARBORVIEW_DOCS, exact_match_accuracy, lexical_retrieve, run_week


def test_exact_match_accuracy() -> None:
    rows = [
        {"expected": "network", "prediction": "network"},
        {"expected": "account", "prediction": "other"},
    ]
    assert exact_match_accuracy(rows) == 0.5


def test_lexical_retrieve_finds_data_policy() -> None:
    results = lexical_retrieve("How long is a redacted error code retained?", HARBORVIEW_DOCS)
    assert "data-policy" in results


def test_week13_blocks_bad_update_and_restores(tmp_path: Path) -> None:
    result = run_week(13, tmp_path)
    assert result["verified"] is True
    assert result["bad_update_blocked"] is True
    assert result["restored"] is True


def test_all_offline_runners_create_summaries(tmp_path: Path) -> None:
    for week in range(3, 17):
        result = run_week(week, tmp_path)
        assert result["status"] in {"local_experiment", "template_only"}
        assert result["canvas_lab_complete"] is False
        assert (tmp_path / f"week{week:02d}" / "run-summary.json").exists()

