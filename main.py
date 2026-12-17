#!/usr/bin/env python3
"""Write a three-word production outage alert to entry.txt."""

import os
from pathlib import Path


ALERT = "Load balancer ghosted (all traffic chose the one dying pod)"


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ALERT + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
