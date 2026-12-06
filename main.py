# rice-cooker-speaks: give the rice cooker's line to the scorer.
#
# The line waits in entry.txt next to this file. The script's whole job
# is to lift that line, exactly as it stands, into /output/entry.txt,
# the path the sealed scorer reads. It adds nothing, it trims nothing,
# and it never rewords the complaint: the judge must hear the rice
# cooker in its own words. The line only reaches the judge when it is
# 1 to 140 characters, so the script counts the line first and says so
# on stderr when the count falls outside the gate.

import sys
from pathlib import Path


STORED = "entry.txt"
TARGET = Path("/output/entry.txt")
LOW = 1
HIGH = 140


def fetch_rice_line() -> str:
    """Take the rice cooker's line from the file beside this script."""
    base = Path(__file__).resolve().parent
    return (base / STORED).read_text(encoding="utf-8")


def serve_rice_line(line: str) -> int:
    """Set the line down at the scorer's path and count its characters."""
    if line.strip() == "":
        print("stored line is blank, nothing to serve", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    print(f"line served: {len(line)} characters at {TARGET}")
    if not LOW <= len(line) <= HIGH:
        print(
            f"line is {len(line)} characters, outside "
            f"the {LOW}-{HIGH} gate",
            file=sys.stderr,
        )
    return 0


def run() -> int:
    """Fetch the rice cooker's line and serve it to the scorer."""
    return serve_rice_line(fetch_rice_line())


if __name__ == "__main__":
    sys.exit(run())
