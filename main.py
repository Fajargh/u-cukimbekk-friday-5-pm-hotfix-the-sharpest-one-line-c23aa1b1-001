#!/usr/bin/env python3
"""Write one git commit message for a Friday 5 PM production hotfix.

The line is a single commit subject, 1-100 Unicode code points, written
as UTF-8 to /output/entry.txt. It runs offline in the make.fun sandbox.

The message names what broke (checkout is down) and that it is fixed
(bring it back), in the fewest hard words, with the wit drawn from the
hour itself: Friday, 5 PM, clocking out. No ticket noise, no explaining,
no exclamation mark — it could sit in a real repository's log.
"""

import os

COMMIT = "fix: bring checkout back before Friday clocks out"


def main() -> None:
    # The gate counts Unicode code points: 1-100, one line, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(COMMIT) <= 100:
        raise ValueError(f"commit line is {len(COMMIT)} code points, must be 1-100")
    if "\n" in COMMIT or not COMMIT.strip():
        raise ValueError("commit line must be a single non-blank line")
    if "!" in COMMIT:
        raise ValueError("commit line must not lean on an exclamation mark")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(COMMIT)


if __name__ == "__main__":
    main()
