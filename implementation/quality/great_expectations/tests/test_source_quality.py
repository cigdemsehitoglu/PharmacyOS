import csv
import json
import pytest


class FakeResult:
    def __init__(self, value):
        self.value = value

    def scalar_one(self):
        return self.value


class FakeMappings:
    def __init__(self, rows):
        self.rows = rows

    def all(self):
        return self.rows


class FakeQueryResult:
    def __init__(self, rows):
        self.rows = rows

    def mappings(self):
        return FakeMappings(self.rows)


class FakeConnection:
    def __init__(self, readonly, rows):
        self.readonly = readonly
        self.rows = rows

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def execute(self, statement):
        query = str(statement).lower()

        if "show transaction_read_only" in query:
            return FakeResult(self.readonly)

        return FakeQueryResult(self.rows)


class FakeEngine:
    def __init__(self, connection):
        self.connection = connection
        self.disposed = False

    def connect(self):
        return self.connection

    def dispose(self):
        self.disposed = True


def sample_rows():
    return [
        {
            "check_name": "PRODUCT_ID_NULL",
            "failure_status": "FAIL",
            "observed_value": 0,
            "check_status": "PASS",
        },
        {
            "check_name": "DAILYMED_MISSING_TITLES",
            "failure_status": "REVIEW",
            "observed_value": 19,
            "check_status": "REVIEW",
        },
        {
            "check_name": "SAMPLE_FAILURE",
            "failure_status": "FAIL",
            "observed_value": 2,
            "check_status": "FAIL",
        },
    ]


def configure_engine(monkeypatch, module, readonly, rows):
    engine = FakeEngine(FakeConnection(readonly, rows))
    received_urls = []

    def fake_create_engine(connection_url):
        received_urls.append(connection_url)
        return engine

    monkeypatch.setattr(module, "create_engine", fake_create_engine)

    return engine, received_urls


def test_source_quality_reports_are_written(
    source_quality_module, monkeypatch, tmp_path
):
    rows = sample_rows()
    monkeypatch.setattr(source_quality_module, "RESULTS_DIR", tmp_path)

    engine, received_urls = configure_engine(
        monkeypatch,
        source_quality_module,
        "on",
        rows,
    )

    result = source_quality_module.collect_and_write_source_quality_reports(
        "postgresql://isolated-test-connection",
        "20261217_160000",
    )

    assert engine.disposed is True
    assert received_urls == ["postgresql://isolated-test-connection"]

    assert result["count"] == 3
    assert result["status_counts"] == {
        "PASS": 1,
        "REVIEW": 1,
        "FAIL": 1,
    }

    csv_path = result["csv_path"]
    json_path = result["json_path"]
    markdown_path = result["markdown_path"]

    assert csv_path.is_file()
    assert json_path.is_file()
    assert markdown_path.is_file()

    with csv_path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        csv_rows = list(csv.DictReader(file))

    assert len(csv_rows) == 3
    assert csv_rows[0]["check_name"] == "PRODUCT_ID_NULL"

    json_content = json.loads(json_path.read_text(encoding="utf-8"))
    assert json_content["check_count"] == 3
    assert json_content["status_counts"]["PASS"] == 1
    assert len(json_content["checks"]) == 3

    markdown_content = markdown_path.read_text(encoding="utf-8")
    assert "# PharmacyOS Source Quality Check Report" in markdown_content
    assert "- PASS: 1" in markdown_content
    assert "- REVIEW: 1" in markdown_content
    assert "- FAIL: 1" in markdown_content


def test_source_quality_rejects_non_readonly_connection(
    source_quality_module, monkeypatch, tmp_path
):
    monkeypatch.setattr(source_quality_module, "RESULTS_DIR", tmp_path)

    engine, _ = configure_engine(
        monkeypatch,
        source_quality_module,
        "off",
        sample_rows(),
    )

    with pytest.raises(RuntimeError, match="read-only"):
        source_quality_module.collect_and_write_source_quality_reports(
            "postgresql://isolated-test-connection",
            "20261217_160001",
        )

    assert engine.disposed is True
    assert list(tmp_path.iterdir()) == []


def test_source_quality_rejects_empty_results(
    source_quality_module, monkeypatch, tmp_path
):
    monkeypatch.setattr(source_quality_module, "RESULTS_DIR", tmp_path)

    engine, _ = configure_engine(
        monkeypatch,
        source_quality_module,
        "on",
        [],
    )

    with pytest.raises(RuntimeError, match="returned no checks"):
        source_quality_module.collect_and_write_source_quality_reports(
            "postgresql://isolated-test-connection",
            "20261217_160002",
        )

    assert engine.disposed is True
    assert list(tmp_path.iterdir()) == []


def test_source_quality_rejects_unexpected_columns(
    source_quality_module, monkeypatch, tmp_path
):
    monkeypatch.setattr(source_quality_module, "RESULTS_DIR", tmp_path)

    engine, _ = configure_engine(
        monkeypatch,
        source_quality_module,
        "on",
        [{"check_name": "INCOMPLETE_RESULT"}],
    )

    with pytest.raises(RuntimeError, match="unexpected schema"):
        source_quality_module.collect_and_write_source_quality_reports(
            "postgresql://isolated-test-connection",
            "20261217_160003",
        )

    assert engine.disposed is True
    assert list(tmp_path.iterdir()) == []
