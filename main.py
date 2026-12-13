# SPDX-License-Identifier: MIT
import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Nine months I held his gym card like a tiny membership to hope; "
    "he went twice, bought $89 protein at 2 a.m., and now my zipper closes "
    "only around the cancellation fee."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 199
    assert "\n" not in written
    assert written.startswith("★")
    print(len(written))


if __name__ == "__main__":
    main()
