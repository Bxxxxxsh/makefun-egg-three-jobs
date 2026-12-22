"""One egg, promoted well past its pay grade.

The trick is not buying more ingredients. It is giving the egg
three jobs at once: crisp edges from the pan, a yolk that turns
into sauce, and enough chilli heat that plain rice stops tasting
like a compromise.
"""

from pathlib import Path

# The upgrade, in the order it actually happens in the pan.
METHOD = "Cook it low in foaming butter until the edges lace"
HEAT = "shower it with chilli crisp and spring onion"
LANDING = "serve it on hot rice so the yolk becomes the sauce"
VERDICT = "one egg doing three jobs"

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 180


def build_line() -> str:
    """Join the method into a single breakfast-sized sentence."""
    first = METHOD + ", " + HEAT + ","
    second = LANDING + " — " + VERDICT + "."
    return first + " " + second


def verify_line(line: str) -> str:
    """Refuse anything the bounty would refuse first."""
    assert len(line) < CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert "http" not in line and "#" not in line
    assert "yolk becomes the sauce" in line
    return line


def main() -> None:
    """Write the checked line to /output/entry.txt, no newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = verify_line(build_line()).encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)


if __name__ == "__main__":
    main()
