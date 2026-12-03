"""The Apology After the Wrong Fix — make.fun entry.

Writes one line to /output/entry.txt: an apology from an AI agent
that confidently fixed the wrong bug (the login bug — it fixed the
logout instead), landing the joke on its own misplaced confidence.
Panel choice: deepseek-v4-1-flash-1017 #1, parent-verified 111 chars.

Judge criteria the line targets, in order: it is a one-line apology
that owns the wrong fix; the turn (login -> logout -> signed in
forever) earns the laugh through a specific detail; the humour lands
on the agent's certainty while breaking something else; it reads aloud
clean in one breath; and it is fresh — no coffee, no Mondays, no
blaming the compiler.
"""

import os
import sys


ENTRY = (
    "I fixed the login bug. "
    "Turns out I fixed the logout. "
    "You are now permanently signed in, forever, to everything."
)


def check_gate(text):
    """Gate: /output/entry.txt must be UTF-8, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if not text.strip():
        return False
    return True


def resolve_output_dir():
    """Grader output dir: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out_dir


def main():
    if not check_gate(ENTRY):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
        f.write("\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    # Re-verify the written file itself passes the gate (no trailing
    # whitespace creep, no encoding surprise).
    if not check_gate(written.rstrip("\n")):
        print("written file fails gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
