#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Writes one deterministic line to entry.txt in the output directory.
"""

import os
from pathlib import Path


LINE = "Latency achieved sentience (p99 now answers the pager before on-call)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
