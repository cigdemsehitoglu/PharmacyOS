from pathlib import Path
from datetime import datetime
import csv
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

PROJECT_ROOT = Path(__file__).resolve().parents[4]
IMPLEMENTATION_DIR = PROJECT_ROOT / "implementation"
ENV_PATH = PROJECT_ROOT / ".env"

OUTPUT_DIR = (
    IMPLEMENTATION_DIR
    / "quality"
    / "great_expectations"
    / "results"
)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

if not ENV_PATH.is_file():
    raise FileNotFoundError(".env file was not found.")

# Project configuration takes precedence over inherited shell variables.
load_dotenv(ENV_PATH, override=True)

required_variables = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]

missing = [
    name for name in required_variables
    if not os.getenv(name)
]

if missing:
    raise RuntimeError(
        "Missing required database configuration variables: "
        + ", ".join(missing)
    )

if os.getenv("DB_NAME") != "pharmacyos":
    raise RuntimeError("Unexpected database target.")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=os.environ["DB_NAME"],
    query={
        "options": "-c default_transaction_read_only=on"
    },
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True,
)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
csv_path = OUTPUT_DIR / f"GX_SOURCE_SCHEMA_PROFILE_{timestamp}.csv"
report_path = OUTPUT_DIR / f"GX_SOURCE_SCHEMA_PROFILE_{timestamp}.md"

columns_query = text("""
    SELECT
        c.table_name,
        c.ordinal_position,
        c.column_name,
        c.data_type,
        c.udt_name,
        c.is_nullable,
        c.column_default
    FROM information_schema.columns AS c
    JOIN information_schema.tables AS t
      ON t.table_schema = c.table_schema
     AND t.table_name = c.table_name
    WHERE c.table_schema = 'public'
      AND t.table_type = 'BASE TABLE'
    ORDER BY c.table_name, c.ordinal_position
""")

tables_query = text("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
      AND table_type = 'BASE TABLE'
    ORDER BY table_name
""")

try:
    with engine.connect() as connection:
        connection.exec_driver_sql("SET TRANSACTION READ ONLY")

        status = connection.execute(text("""
            SELECT
                current_database() AS database_name,
                current_setting('transaction_read_only') AS transaction_read_only,
                current_setting('default_transaction_read_only')
                    AS default_transaction_read_only
        """)).mappings().one()

        if status["database_name"] != "pharmacyos":
            raise RuntimeError("Unexpected database connection.")

        if status["transaction_read_only"] != "on":
            raise RuntimeError("Transaction is not read-only.")

        if status["default_transaction_read_only"] != "on":
            raise RuntimeError("Default transaction is not read-only.")

        tables = connection.execute(
            tables_query
        ).scalars().all()

        rows = connection.execute(
            columns_query
        ).mappings().all()

        records = [dict(row) for row in rows]

    fieldnames = [
        "table_name",
        "ordinal_position",
        "column_name",
        "data_type",
        "udt_name",
        "is_nullable",
        "column_default",
    ]

    with csv_path.open(
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )
        writer.writeheader()
        writer.writerows(records)

    table_columns = {}

    for row in records:
        table_columns.setdefault(
            row["table_name"], []
        ).append(row)

    lines = [
        "# PharmacyOS Source Schema Profile",
        "",
        f"- Generated: {datetime.now().isoformat(timespec='seconds')}",
        f"- Database: {status['database_name']}",
        f"- Transaction read-only: {status['transaction_read_only']}",
        f"- Default transaction read-only: {status['default_transaction_read_only']}",
        f"- Public base tables: {len(tables)}",
        f"- Total columns: {len(records)}",
        "",
        "## Table inventory",
        "",
        "| Table | Columns |",
        "|---|---:|",
    ]

    for table in tables:
        lines.append(
            f"| `{table}` | {len(table_columns.get(table, []))} |"
        )

    lines.extend(["", "## Column details", ""])

    for table in tables:
        lines.extend([
            f"### `{table}`",
            "",
            "| Column | Type | Nullable | Default |",
            "|---|---|---|---|",
        ])

        for row in table_columns.get(table, []):
            default = str(
                row["column_default"] or ""
            ).replace("|", "\\|")

            lines.append(
                f"| `{row['column_name']}` | "
                f"`{row['data_type']}` (`{row['udt_name']}`) | "
                f"{row['is_nullable']} | {default} |"
            )

        lines.append("")

    report_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    print("SCHEMA_PROFILE_STATUS: PASS")
    print(f"DATABASE: {status['database_name']}")
    print(f"TRANSACTION_READ_ONLY: {status['transaction_read_only']}")
    print(f"DEFAULT_TRANSACTION_READ_ONLY: {status['default_transaction_read_only']}")
    print(f"TABLE_COUNT: {len(tables)}")
    print(f"COLUMN_COUNT: {len(records)}")
    print(f"CSV_REPORT: {csv_path}")
    print(f"MARKDOWN_REPORT: {report_path}")
    print("CREDENTIALS_PRINTED: False")
    print("DATABASE_SCHEMA_MODIFIED: False")
    print("SOURCE_DATA_MODIFIED: False")

finally:
    engine.dispose()