"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt: a rule that
closes the verification loop every coding agent is tempted to skip.
"""

import os

# The entry: one system-prompt line, under 200 characters, targeting the
# failure mode where an agent reports a task done without ever proving it.
LINE = (
    "Before declaring any task done, run the project's own tests against "
    "your change and quote the failing output you could not clear "
    "\u2014 never claim success from code you only read."
)


def main(argv=None):
    """Write the entry line. An optional argv[1] overrides the output
    path (handy for local testing); the grader run uses /output/entry.txt."""
    import sys

    out_path = (argv or sys.argv)[1] if len(argv or sys.argv) > 1 else "/output/entry.txt"
    line = LINE.strip()
    if not (1 <= len(line) <= 200):
        raise SystemExit(f"line must be 1-200 characters, got {len(line)}")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
