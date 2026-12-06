"""The 2027 Chaos Forecast Open entry for make.fun.

Writes one original single-line forecast to /output/entry.txt and prints it.
One scene (an ATM handing out a capped withdrawal), one number ($40), one
quoted line ("come back Tuesday") and one deadline clash (Tuesday vs rent
due Monday): a bank liquidity crunch shown, not described. The line is 105
characters, inside the gate of 1 to 140. Deterministic:
no randomness, no time, no environment input -- every run writes
byte-identical output.
"""

import os

ENTRY = (
    "March 2027: the ATM gives you $40 and a receipt that reads "
    "'come back Tuesday' \u2014 your rent is due Monday."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry is one non-empty line of 1 to 140 characters."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line, got a newline")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    return text


def write_entry(path, text):
    """Validate the entry, then write it verbatim and make it readable."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as a different user: leave the file
    # world-readable (a default umask alone does not guarantee that).
    os.chmod(path, 0o644)


def main():
    write_entry(OUTPUT_PATH, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
