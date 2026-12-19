import importlib.util
import sys
from pathlib import Path

import pytest


GX_COMPONENT_DIR = Path(__file__).resolve().parents[1]
RUNTIME_DIR = GX_COMPONENT_DIR / "runtime"


if str(RUNTIME_DIR) not in sys.path:
    sys.path.insert(0, str(RUNTIME_DIR))


def load_runtime_module(module_name, filename):
    module_path = RUNTIME_DIR / filename

    if not module_path.is_file():
        raise FileNotFoundError(module_path)

    spec = importlib.util.spec_from_file_location(
        module_name,
        module_path,
    )

    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module: {module_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)

    return module


@pytest.fixture(scope="session")
def bootstrap_module():
    return load_runtime_module(
        "bootstrap",
        "bootstrap.py",
    )


@pytest.fixture(scope="session")
def source_quality_module(bootstrap_module):
    return load_runtime_module(
        "pharmacyos_gx_source_quality_test",
        "run_source_quality.py",
    )
