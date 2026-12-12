"""Run the unittest suites for all eight tasks from any working directory."""

import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Discover all task tests and propagate a failing exit status."""
    project_root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
        cwd=project_root,
    )
    if result.returncode:
        sys.exit(result.returncode)
    print("All eight task suites passed.")


if __name__ == "__main__":
    main()
