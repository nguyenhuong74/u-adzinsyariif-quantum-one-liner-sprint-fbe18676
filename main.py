"""Quantum One-Liner Sprint — one funny line, written to /output/entry.txt.

Python 3, standard library only. Deterministic: no randomness, no
network, no clock. Every run writes identical bytes.
"""

# The entry: one line spoken by a quantum computer, defending itself.
LINE = (
    "I'm not indecisive — I'm in a superposition of yes and no, "
    "and your deadline is the measurement that ruins everything."
)

OUTPUT_PATH = "/output/entry.txt"


def assemble_line():
    """Return the entry line exactly as it must be written."""
    return LINE


def validate_line(line):
    """Enforce the gate: one line, 1-280 chars, not only whitespace."""
    if not isinstance(line, str):
        raise TypeError("line must be a str")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) > 280:
        raise ValueError("line is %d chars, over the 280 limit" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = validate_line(assemble_line())
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
