from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
content = path.read_text(encoding="utf-8")

pattern = re.compile(
    r'    config_files = list\(\s*'
    r'GX_DIR\.rglob\("great_expectations\.yml"\)\s*'
    r'\)\s*'
    r'if not config_files:\s*'
    r'raise RuntimeError\(\s*'
    r'"File Data Context configuration file was not found\."\s*'
    r'\)\s*'
    r'config_path = config_files\[0\]\s*',
    re.MULTILINE
)

replacement = (
    '    config_path = QUALITY_DIR / "gx" / "great_expectations.yml"\n'
    '    if not config_path.is_file():\n'
    '        raise RuntimeError(\n'
    '            f"File Data Context configuration file was not found: {config_path}"\n'
    '        )\n'
)

updated, count = pattern.subn(replacement, content, count=1)

if count != 1:
    raise RuntimeError(
        f"Expected one final-path block; found {count}. Bootstrap was not changed."
    )

compile(updated, str(path), "exec")

path.write_text(updated, encoding="utf-8")

print("BOOTSTRAP_CONFIG_PATH_PATCH: PASS")
print("EXPECTED_CONTEXT_PATH: quality/gx/great_expectations.yml")
print("PYTHON_SYNTAX: PASS")