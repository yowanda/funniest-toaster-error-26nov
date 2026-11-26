"""Write the funniest toaster error message to entry.txt.

Deterministic, stdlib-only, no network. Writes one line (at most
120 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt
when the variable is unset.
"""

import os

MESSAGE = (
    "ERROR: BREAD JAMMED. I CAN STILL FEEL IT IN THERE. "
    "PLEASE STOP SHAKING ME."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
