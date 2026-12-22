#!/usr/bin/env python3
"""strangest-gift-tag-01: write the one entry line to entry.txt.

Deterministic, stdlib-only, no network, no input read. Gate:
entry.txt UTF-8, 1 to 120 characters, one line.
"""

import os

ENTRY = 'To: Me. From: March Me, who still believed in you. December-you needed proof taste existed once.'
LIMIT = 120


def main() -> None:
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over {LIMIT}"
    assert ENTRY.isascii()
    assert "http" not in ENTRY and "#" not in ENTRY  # plain text only
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").rstrip("/") or "/"
    # Create missing parents one by one, chmodding each created folder
    # 0755 immediately (grader reads /output as another user). The
    # grader-owned /output root itself is never chmodded.
    parts = out_dir.split("/")
    cur = "/" if out_dir.startswith("/") else ""
    for part in parts:
        if part in ("", "."):
            continue
        cur = cur + part if cur in ("", "/") else cur + "/" + part
        if not os.path.isdir(cur):
            os.mkdir(cur)
            if cur != "/output":
                os.chmod(cur, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
