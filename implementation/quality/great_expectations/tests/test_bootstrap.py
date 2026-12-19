import pytest


def test_prepare_connection_string_builds_readonly_url(
    bootstrap_module, monkeypatch, tmp_path
):
    env_file = tmp_path / ".env"
    env_file.write_text("# Test environment\n", encoding="utf-8")

    monkeypatch.setattr(bootstrap_module, "ENV_PATH", env_file)
    monkeypatch.setattr(
        bootstrap_module,
        "load_dotenv",
        lambda path, override: True,
    )

    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_NAME", "pharmacyos")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "test_password")
    monkeypatch.setenv("DB_PORT", "5544")

    connection_url = bootstrap_module.prepare_connection_string()

    assert connection_url.drivername == "postgresql+psycopg2"
    assert connection_url.host == "localhost"
    assert connection_url.database == "pharmacyos"
    assert connection_url.username == "test_user"
    assert connection_url.port == 5544
    assert connection_url.query["options"] == (
        "-c default_transaction_read_only=on"
    )

    expected_string = connection_url.render_as_string(
        hide_password=False
    )
    assert (
        bootstrap_module.os.environ[bootstrap_module.CONNECTION_ENV]
        == expected_string
    )


def test_prepare_connection_string_uses_default_port(
    bootstrap_module, monkeypatch, tmp_path
):
    env_file = tmp_path / ".env"
    env_file.write_text("# Test environment\n", encoding="utf-8")

    monkeypatch.setattr(bootstrap_module, "ENV_PATH", env_file)
    monkeypatch.setattr(
        bootstrap_module,
        "load_dotenv",
        lambda path, override: True,
    )

    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_NAME", "pharmacyos")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "test_password")
    monkeypatch.delenv("DB_PORT", raising=False)

    connection_url = bootstrap_module.prepare_connection_string()

    assert connection_url.port == 5432


def test_prepare_connection_string_rejects_missing_env_file(
    bootstrap_module, monkeypatch, tmp_path
):
    monkeypatch.setattr(
        bootstrap_module,
        "ENV_PATH",
        tmp_path / "missing.env",
    )

    with pytest.raises(FileNotFoundError):
        bootstrap_module.prepare_connection_string()


def test_prepare_connection_string_rejects_missing_variables(
    bootstrap_module, monkeypatch, tmp_path
):
    env_file = tmp_path / ".env"
    env_file.write_text("# Empty test environment\n", encoding="utf-8")

    monkeypatch.setattr(bootstrap_module, "ENV_PATH", env_file)
    monkeypatch.setattr(
        bootstrap_module,
        "load_dotenv",
        lambda path, override: True,
    )

    for name in ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD"):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(RuntimeError, match="Missing database environment"):
        bootstrap_module.prepare_connection_string()


class FakeResult:
    def __init__(self, value):
        self.value = value

    def scalar_one(self):
        return self.value


class FakeConnection:
    def __init__(self, database, transaction_mode, default_mode):
        self.values = {
            "database": database,
            "transaction": transaction_mode,
            "default": default_mode,
        }

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def execute(self, statement):
        query = str(statement).lower()

        if "current_database" in query:
            return FakeResult(self.values["database"])

        if "show default_transaction_read_only" in query:
            return FakeResult(self.values["default"])

        if "show transaction_read_only" in query:
            return FakeResult(self.values["transaction"])

        raise AssertionError(f"Unexpected SQL statement: {query}")


class FakeEngine:
    def __init__(self, connection):
        self.connection = connection
        self.disposed = False

    def connect(self):
        return self.connection

    def dispose(self):
        self.disposed = True


@pytest.mark.parametrize(
    "database,transaction_mode,default_mode,expected_error",
    [
        ("pharmacyos", "on", "on", None),
        ("another_database", "on", "on", "Unexpected database"),
        ("pharmacyos", "off", "on", "not read-only"),
        ("pharmacyos", "on", "off", "default database transaction"),
    ],
)
def test_verify_readonly_connection(
    bootstrap_module,
    monkeypatch,
    database,
    transaction_mode,
    default_mode,
    expected_error,
):
    connection_string = "postgresql://isolated-test-connection"
    monkeypatch.setenv(
        bootstrap_module.CONNECTION_ENV,
        connection_string,
    )

    connection = FakeConnection(
        database,
        transaction_mode,
        default_mode,
    )
    engine = FakeEngine(connection)
    factory_calls = []

    def fake_create_engine(url, **kwargs):
        factory_calls.append((url, kwargs))
        return engine

    monkeypatch.setattr(
        bootstrap_module,
        "create_engine",
        fake_create_engine,
    )

    if expected_error:
        with pytest.raises(RuntimeError, match=expected_error):
            bootstrap_module.verify_readonly_connection(
                "unused-function-argument"
            )
    else:
        result = bootstrap_module.verify_readonly_connection(
            "unused-function-argument"
        )
        assert result == {
            "database": "pharmacyos",
            "transaction_read_only": "on",
            "default_transaction_read_only": "on",
        }

    assert engine.disposed is True
    assert factory_calls[0][0] == connection_string
    assert factory_calls[0][1]["pool_pre_ping"] is True
    assert factory_calls[0][1]["connect_args"]["connect_timeout"] == 15
