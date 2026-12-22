"""Compile the solutions and check them against the test data.

    python tools/run_tests.py              # every solution
    python tools/run_tests.py 100 10041    # only these problems
    python tools/run_tests.py --strict     # also trap out-of-range indexes and signed overflow

Needs g++ (set CXX to use another compiler). Exits with 1 if any solution fails.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE_RE = re.compile(r"^uva0*(\d+)_.+\.cpp$")
TIME_LIMIT = 10  # seconds per solution

STRICT_FLAGS = [
    "-O1",
    "-D_GLIBCXX_DEBUG",
    "-fsanitize=bounds,signed-integer-overflow,shift,integer-divide-by-zero",
    "-fsanitize-undefined-trap-on-error",
]


def lines(data: bytes) -> list[bytes]:
    """Output as lines, ignoring CRLF/LF differences and a missing newline at the end."""
    return data.replace(b"\r\n", b"\n").rstrip(b"\n").split(b"\n")


def check(src: Path, number: int, build: Path, strict: bool) -> tuple[str, str]:
    data = ROOT / "UVaTestData" / f"vol{number // 100:03d}" / f"{number:05d}.in"
    if not data.exists():
        return "NO DATA", ""

    exe = build / f"{re.sub(r'[^A-Za-z0-9_]', '_', src.stem)}.exe"
    command = [os.environ.get("CXX", "g++"), "-std=c++17", *(STRICT_FLAGS if strict else ["-O2"])]
    if os.name == "nt":
        # Otherwise another libstdc++-6.dll on PATH (Git for Windows ships one) can be loaded,
        # which uses a different C runtime and breaks programs mixing cin/cout with scanf/printf.
        command.append("-static")
    compiled = subprocess.run([*command, str(src), "-o", str(exe)], capture_output=True)
    if compiled.returncode:
        return "COMPILE ERROR", compiled.stderr.decode(errors="replace").strip()

    try:
        run = subprocess.run(
            [str(exe)],
            input=data.read_bytes().replace(b"\r\n", b"\n"),
            capture_output=True,
            timeout=TIME_LIMIT,
        )
    except subprocess.TimeoutExpired:
        return "TIME LIMIT", f"over {TIME_LIMIT} s"
    if run.returncode:
        return "RUNTIME ERROR", f"exit code {run.returncode}"

    got, want = lines(run.stdout), lines(data.with_suffix(".out").read_bytes())
    if got == want:
        return "OK", ""
    for i, (g, w) in enumerate(zip(got, want), 1):
        if g != w:
            return "WRONG ANSWER", f"line {i}: got {g[:60]!r}, expected {w[:60]!r}"
    return "WRONG ANSWER", f"got {len(got)} lines, expected {len(want)}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the solutions against the test data.")
    parser.add_argument("problems", nargs="*", type=int, help="problem numbers (default: all)")
    parser.add_argument("-j", "--jobs", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--strict", action="store_true", help="trap out-of-range indexes and overflow")
    args = parser.parse_args()

    solutions = []
    for path in sorted(ROOT.glob("volume*/uva*.cpp")):
        m = FILE_RE.match(path.name)
        if m and (not args.problems or int(m.group(1)) in args.problems):
            solutions.append((path, int(m.group(1))))
    if not solutions:
        print("No matching solutions")
        return 1

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        with ThreadPoolExecutor(args.jobs) as pool:
            results = list(pool.map(lambda s: check(s[0], s[1], Path(tmp), args.strict), solutions))

    for (path, _), (status, detail) in zip(solutions, results):
        if status != "OK" or args.problems:
            print(f"{status:14}{path.name}" + (f"\n    {detail}" if detail else ""))
    counts = Counter(status for status, _ in results)
    print(", ".join(f"{n} {status}" for status, n in counts.most_common()))
    return 1 if set(counts) - {"OK", "NO DATA"} else 0


if __name__ == "__main__":
    sys.exit(main())
