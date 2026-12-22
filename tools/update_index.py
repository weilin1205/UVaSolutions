"""Regenerate the problem index in README.md.

Scans volume*/uva<number>_<title>.cpp and UVaTestData/vol<NNN>/<number>.in, then rewrites the
table between the index markers in README.md. Run it from anywhere after adding a solution:

    python tools/update_index.py
"""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- index:start -->"
END = "<!-- index:end -->"

# Problems with their own write-up on Weilin's Blog (in Traditional Chinese).
BLOG = "https://weilin1205.github.io"
WRITE_UPS = {
    100: "/posts/uva100/",
    369: "/posts/uva369/",
    488: "/posts/uva488/",
    10035: "/posts/uva10035/",
    10041: "/posts/uva10041/",
    10050: "/posts/UVa10050/",
    10055: "/posts/uva10055/",
    10107: "/posts/uva10107/",
    10198: "/posts/uva10198/",
    10409: "/posts/uva10409/",
    11321: "/posts/uva11321/",
    11349: "/posts/uva11349/",
    11369: "/posts/uva11369/",
    11934: "/posts/uva11934/",
}

# Titles for files whose name has the wrong one; renaming them would break links from the blog.
TITLES = {
    10056: "What is the Probability?",
}

FILE_RE = re.compile(r"^uva0*(\d+)_(.+?)(?:_v(\d+))?\.cpp$")


def link(path: Path) -> str:
    """Relative Markdown link target; spaces and other specials are percent-encoded."""
    rel = path.relative_to(ROOT).as_posix()
    return re.sub(r"[^A-Za-z0-9_./-]", lambda m: "".join(f"%{b:02X}" for b in m.group().encode()), rel)


def build_table() -> str:
    solutions: dict[int, list[tuple[int, Path]]] = defaultdict(list)
    titles: dict[int, str] = {}
    for path in sorted(ROOT.glob("volume*/uva*.cpp")):
        m = FILE_RE.match(path.name)
        if not m:
            continue
        number = int(m.group(1))
        solutions[number].append((int(m.group(3) or 1), path))
        titles.setdefault(number, TITLES.get(number) or m.group(2).replace("_", " "))

    rows = [
        "| Problem | Title | Solution | Test data | Write-up |",
        "| ---: | --- | --- | :---: | --- |",
    ]
    for number in sorted(solutions):
        files = [p for _, p in sorted(solutions[number])]
        code = " · ".join(f"[{'C++' if i == 0 else f'v{i + 1}'}]({link(p)})" for i, p in enumerate(files))
        data_dir = ROOT / "UVaTestData" / f"vol{number // 100:03d}"
        test = "✓" if (data_dir / f"{number:05d}.in").exists() else ""
        blog = f"[blog]({BLOG}{WRITE_UPS[number]})" if number in WRITE_UPS else ""
        rows.append(f"| {number} | {titles[number]} | {code} | {test} | {blog} |")

    total = len(solutions)
    return f"{total} problems solved.\n\n" + "\n".join(rows)


def main() -> None:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"README.md needs {START} and {END} markers")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{build_table()}\n{END}{tail}", encoding="utf-8", newline="\n")
    print("README.md index updated")


if __name__ == "__main__":
    main()
