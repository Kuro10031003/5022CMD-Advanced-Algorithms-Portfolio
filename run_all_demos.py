"""Run all three automatic demonstrations from the repository root."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
COMMANDS = [
    (ROOT / "Question1", [sys.executable, "pharmacy_inventory.py", "--demo"]),
    (ROOT / "Question2", [sys.executable, "transaction_system.py", "--demo"]),
    (ROOT / "Question3", [sys.executable, "factorial_concurrency.py"]),
]


def main() -> None:
    for folder, command in COMMANDS:
        print("\n" + "#" * 80)
        print(f"Running {folder.name}")
        print("#" * 80)
        completed = subprocess.run(command, cwd=folder, check=False)
        if completed.returncode != 0:
            raise SystemExit(
                f"{folder.name} ended with exit code {completed.returncode}."
            )


if __name__ == "__main__":
    main()
