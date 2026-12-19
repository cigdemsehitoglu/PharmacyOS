
import os
import re
from pathlib import Path

import great_expectations as gx
from dotenv import load_dotenv, dotenv_values

ROOT = Path(__file__).resolve().parents[4]

ENV_FILE = ROOT / ".env"
CONTEXT_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "gx"
)

CONFIG_VARIABLES_FILE = (
    CONTEXT_DIR
    / "uncommitted"
    / "config_variables.yml"
)

print("GX_VERSION:", gx.__version__)
print("ENV_FILE_EXISTS:", ENV_FILE.exists())
print("GX_CONTEXT_EXISTS:", CONTEXT_DIR.exists())
print(
    "CONFIG_VARIABLES_FILE_EXISTS:",
    CONFIG_VARIABLES_FILE.exists(),
)

dotenv_data = (
    dotenv_values(ENV_FILE)
    if ENV_FILE.exists()
    else {}
)

dotenv_keys = {
    key for key, value in dotenv_data.items()
    if key
}

load_dotenv(
    ENV_FILE,
    override=False,
)

process_keys = set(os.environ)

print("\nENVIRONMENT KEY AUDIT")
print("DOTENV_KEY_COUNT:", len(dotenv_keys))
print("PROCESS_ENV_KEY_COUNT:", len(process_keys))

try:
    import yaml

    if CONFIG_VARIABLES_FILE.exists():
        config_data = yaml.safe_load(
            CONFIG_VARIABLES_FILE.read_text(
                encoding="utf-8"
            )
        ) or {}

        if isinstance(config_data, dict):
            config_keys = set(config_data.keys())
        else:
            config_keys = set()

        print(
            "GX_CONFIG_VARIABLE_KEYS:",
            sorted(config_keys),
        )
    else:
        config_keys = set()
        print("GX_CONFIG_VARIABLE_KEYS: FILE_NOT_FOUND")

except Exception as exc:
    config_keys = set()
    print(
        "GX_CONFIG_VARIABLE_FILE_AUDIT_ERROR:",
        type(exc).__name__,
    )

context = gx.get_context(
    context_root_dir=str(CONTEXT_DIR)
)

datasource = context.data_sources.get(
    "pharmacyos_postgres"
)

print("\nDATASOURCE AUDIT")
print("DATASOURCE_NAME:", datasource.name)
print(
    "DATASOURCE_TYPE:",
    type(datasource).__name__,
)

placeholder_pattern = re.compile(
    r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}"
)

found_variables = set()
visited = set()

def inspect_value(value, depth=0):
    if depth > 12:
        return

    object_id = id(value)

    if object_id in visited:
        return

    visited.add(object_id)

    if isinstance(value, str):
        found_variables.update(
            placeholder_pattern.findall(value)
        )
        return

    if isinstance(value, dict):
        for key, item in value.items():
            inspect_value(key, depth + 1)
            inspect_value(item, depth + 1)
        return

    if isinstance(value, (list, tuple, set)):
        for item in value:
            inspect_value(item, depth + 1)
        return

    if hasattr(value, "get_secret_value"):
        try:
            inspect_value(
                value.get_secret_value(),
                depth + 1,
            )
        except Exception:
            pass
        return

    if hasattr(value, "__dict__"):
        try:
            inspect_value(
                vars(value),
                depth + 1,
            )
        except Exception:
            pass


inspect_value(vars(datasource))

print("\nCONFIG SUBSTITUTION AUDIT")

if not found_variables:
    print("PLACEHOLDERS_FOUND: NONE")
else:
    for variable in sorted(found_variables):
        in_process = variable in process_keys
        in_dotenv = variable in dotenv_keys
        in_gx_config = variable in config_keys

        if in_process:
            status = "AVAILABLE_IN_PROCESS_ENV"
        elif in_gx_config:
            status = "AVAILABLE_IN_GX_CONFIG_FILE"
        elif in_dotenv:
            status = "IN_DOTENV_BUT_NOT_PROCESS_ENV"
        else:
            status = "MISSING"

        print(
            "VARIABLE:",
            variable,
            "| PROCESS_ENV:",
            in_process,
            "| DOTENV:",
            in_dotenv,
            "| GX_CONFIG:",
            in_gx_config,
            "| STATUS:",
            status,
        )

print("\nCONFIG_VARIABLE_AUDIT_COMPLETE")
