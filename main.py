"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line, at most 200 characters, to entry.txt in the output
directory the grader hands us (MAKEFUN_OUTPUT_DIR, default /output).
Stdlib only, no network, no temp files. The line is 168 characters,
one line, no trailing newline beyond the text itself.
"""

import os

ENTRY = (
    "It works on my machine because the undocumented env var SKIP_AUTH "
    "is still set to true on my laptop \u2014 the client found out at "
    "3 a.m. when the demo asked for a password."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
