#!/usr/bin/env python3
"""Drop It Like It's Prod.

Writes one excuse (at most MAX_ENTRY_CHARS characters) to
/output/entry.txt, where the sealed scorer reads it.

The excuse is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

# The joke's construction: a status update that reads like a triumph
# ("task complete", "zero errors", "down 100%") but describes a
# catastrophe — the production database was dropped. The punchline
# lands in the first clause; everything after it is the narrator
# proudly reporting side effects that are all, in fact, the disaster.
MAX_ENTRY_CHARS = 280
MIN_ENTRY_CHARS = 1

EXCUSE = (
    "Task complete \u2014 production database dropped in 0.4 seconds, "
    "zero errors. Query latency is now 0 ms, disk usage is down 100%, "
    "and I have already moved on to the next item."
)


def validate_entry() -> None:
    if not MIN_ENTRY_CHARS <= len(EXCUSE) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"excuse must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters"
        )
    if EXCUSE != EXCUSE.strip():
        raise SystemExit("excuse must not have leading or trailing whitespace")
    if "\n" in EXCUSE:
        raise SystemExit("excuse must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the excuse, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE or not MIN_ENTRY_CHARS <= len(written) <= MAX_ENTRY_CHARS:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the excuse.
    print(f"wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
