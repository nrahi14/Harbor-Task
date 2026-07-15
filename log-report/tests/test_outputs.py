
import json
from pathlib import Path

OUTPUT = Path("/app/out.json")


def load_report():
    assert OUTPUT.exists(), "out.json was not created"
    return json.loads(OUTPUT.read_text())


def test_valid_json():
    """Success criterion 1: The output must be valid JSON."""
    report = load_report()
    assert isinstance(report, dict)


def test_required_fields():
    """Success criterion 2: The report contains total_requests, unique_ips, and top_path."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_integer_fields():
    """Success criterion 3: total_requests and unique_ips are integers."""
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)


def test_top_path_type():
    """Success criterion 4: top_path is a string."""
    report = load_report()

    assert isinstance(report["top_path"], str)


def test_expected_summary():
    """Success criterion 5: The report accurately summarizes access.log."""
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"