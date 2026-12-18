"""Day Three Status: write the agent's one-line status update to entry.txt.

The entry is a single deadpan sentence from an AI agent whose five-minute
task has reached day three. The program is deterministic and stdlib-only:
it validates the line against the competition gate (UTF-8, 1-160
characters, one line), writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset), then reads the file back
and checks the bytes round-trip exactly.
"""

import os

# The setup confesses the agent's own scheduling defect; the punchline is
# the "minutes" pun (a five-minute duration re-read as meeting notes),
# kept last with no coda after it.
SETUP = "Status, day three: I filed your five-minute task as a recurring meeting"
PUNCHLINE = "and now send myself the minutes."

LINE = f"{SETUP} {PUNCHLINE}"

MIN_CHARS = 1
MAX_CHARS = 160


def checked_line() -> str:
    """Return the final line after validating it against the gate."""
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line out of gate: {len(LINE)} chars")
    if not LINE.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must stay a single line")
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise ValueError("entry line must be a single sentence")
    LINE.encode("utf-8")  # raises if the line is not encodable
    return LINE


def output_path() -> str:
    """Resolve where entry.txt goes, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    line = checked_line()
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    with open(path, "r", encoding="utf-8", newline="") as fh:
        readback = fh.read()
    if readback != line:
        raise ValueError("readback does not match the entry line")


if __name__ == "__main__":
    main()
