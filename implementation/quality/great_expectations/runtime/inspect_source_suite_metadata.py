
import os
import json

from pathlib import Path
from dotenv import dotenv_values
from sqlalchemy.engine import URL

import great_expectations as gx


ROOT = Path(
    r"E:\Projects\pharmacy-management-system"
)

values = dotenv_values(ROOT / ".env")

url = URL.create(
    drivername="postgresql+psycopg2",
    username=values["DB_USER"],
    password=values["DB_PASSWORD"],
    host=values["DB_HOST"],
    port=int(values["DB_PORT"]),
    database=values["DB_NAME"],
    query={
        "options": "-c default_transaction_read_only=on"
    },
)

os.environ[
    "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
] = url.render_as_string(
    hide_password=False
)

context = gx.get_context(
    context_root_dir=str(
        ROOT / "implementation" / "quality" / "gx"
    )
)

mapping = {
    "FDA": "pharmacyos_fda_source_result_v1_suite",
    "DAILYMED": "pharmacyos_dailymed_source_result_v1_suite",
    "NPPES": "pharmacyos_nppes_source_result_v1_suite",
    "RXCLASS": "pharmacyos_rxclass_source_result_v1_suite",
    "RXNORM": "pharmacyos_rxnorm_source_result_v1_suite",
}

result = {}

for source_name, suite_name in mapping.items():

    suite = context.suites.get(suite_name)

    expectations = []

    for expectation in suite.expectations:

        expectation_type = type(expectation).__name__

        column = getattr(
            expectation,
            "column",
            None,
        )

        value_set = getattr(
            expectation,
            "value_set",
            None,
        )

        expectations.append({
            "type": expectation_type,
            "column": column,
            "value_set": value_set,
        })

    result[source_name] = {
        "suite_name": suite_name,
        "expectation_count": len(expectations),
        "expectations": expectations,
        "source_identity_expectation": any(
            item["type"] == "ExpectColumnValuesToBeInSet"
            and item["column"] == "source"
            and source_name in (item["value_set"] or [])
            for item in expectations
        ),
    }

print(json.dumps(result, indent=2))
