# Reusable visualization utilities.

from pathlib import Path
import matplotlib.pyplot as plt


def save_figure(fig, filename, output_dir=None):
    if output_dir is None:
        project_root = Path(__file__).resolve().parents[2]
        output_dir = project_root / "reports" / "eda" / "figures"

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    return output_path