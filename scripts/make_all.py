"""Rebuild every extract in story/data/, in dependency order (field before cascade, cascade before money and test).

    ..\\ep-geoscience-analytics\\.venv\\Scripts\\python.exe -I scripts\\make_all.py [--ep PATH] [--volve PATH] [--surfaces PATH]

Run it with the engine's interpreter: each step runs in that interpreter, in isolated mode, as the steps expect. Paths default to the
sibling checkouts and the local Volve archive. A Python script rather than a PowerShell one, so that it also runs where script files
are blocked (kit-overlook-operations-center docs/MANAGED_COMPUTER.md).
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def steps(volve: str, surfaces: str) -> list[tuple[str, list[str]]]:
    return [
        ("make_wells.py", []),
        ("make_core.py", []),
        ("make_log.py", ["--volve", volve]),
        ("make_seismic.py", ["--volve", volve]),
        ("make_field.py", ["--volve", volve, "--surfaces", surfaces]),
        ("make_cascade.py", []),
        ("make_money.py", []),
        ("make_test.py", []),
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ep", default=r"..\ep-geoscience-analytics")
    ap.add_argument("--volve", default=r"C:\appl\Volve")
    ap.add_argument("--surfaces", default=r"..\kit-surfaces")
    a = ap.parse_args(argv)
    for script, extra in steps(a.volve, a.surfaces):
        print(f"== {script}", flush=True)
        r = subprocess.run([sys.executable, "-I", str(HERE / script), "--ep", a.ep, *extra], stdout=subprocess.DEVNULL)
        if r.returncode:
            print(f"{script} failed (exit code {r.returncode})", file=sys.stderr)
            return r.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
