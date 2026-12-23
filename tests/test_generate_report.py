
import csv
import json

from app.jobs import generate_report as report


class FakeResult:
    def __init__(self, one_result=None, all_results=None):
        self.one_result = one_result
        self.all_results = all_results or []

    def one(self):
        return self.one_result

    def all(self):
        return self.all_results


class FakeSession:
    def __init__(self, results):
        self.results = iter(results)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def execute(self, query):
        return next(self.results)


def test_generate_report_creates_json_and_csv(monkeypatch, tmp_path):
    output_dir = tmp_path / "outputs"

    fake_session = FakeSession([
        FakeResult(
            one_result=(3, 4.6666666667)
        ),
        FakeResult(
            all_results=[
                ("web", 2, 5.0),
                ("mobile", 1, 4.0),
            ]
        ),
    ])

    monkeypatch.setattr(report, "SessionLocal", lambda: fake_session)
    monkeypatch.setattr(report, "OUTPUT_DIR", output_dir)

    result = report.generate_report()

    assert result["total_feedback"] == 3
    assert result["overall_average_rating"] == 4.67
    assert len(result["by_source"]) == 2

    json_path = output_dir / "feedback_summary.json"
    csv_path = output_dir / "feedback_by_source.csv"

    assert json_path.exists()
    assert csv_path.exists()

    saved_json = json.loads(json_path.read_text(encoding="utf-8"))
    assert saved_json == result

    with csv_path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2

    rows_by_source = {row["source"]: row for row in rows}
    
    assert rows_by_source["mobile"]["count"] == "1"
    float(rows_by_source["mobile"]["average_rating"]) == "4.0"

    assert rows_by_source["web"]["count"] == "2"
    float(rows_by_source["web"]["average_rating"]) == "5.0"

def test_generate_report_with_no_feedback(monkeypatch, tmp_path):
    output_dir = tmp_path / "empty_outputs"

    fake_session = FakeSession([
        FakeResult(one_result=(0, None)),
        FakeResult(all_results=[]),
    ])

    monkeypatch.setattr(report, "SessionLocal", lambda: fake_session)
    monkeypatch.setattr(report, "OUTPUT_DIR", output_dir)

    result = report.generate_report()

    assert result == {
        "total_feedback": 0,
        "overall_average_rating": None,
        "by_source": [],
    }

    assert (output_dir / "feedback_summary.json").exists()
    assert (output_dir / "feedback_by_source.csv").exists()
