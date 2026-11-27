"""Write the sick-day excuse entry to the harness output directory.

Reads the entry text from the entry.txt file next to this script and
copies it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then verifies the written file byte-for-byte.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "I woke up with a voice that sounds exactly like my boss, so I'm staying home before I accidentally promote myself and fire the whole team."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} chars, gate is 1-200", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    written = target.read_bytes()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {target} ({len(written)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
