import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def run_game_with_inputs(*inputs):
    result = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "src" / "index.py")],
        cwd=PROJECT_ROOT,
        input="\n".join(inputs) + "\n",
        capture_output=True,
        text=True,
        timeout=5,
    )

    if result.returncode != 0:
        raise AssertionError(
            f"Game exited with status {result.returncode}.\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )

    return result.stdout
