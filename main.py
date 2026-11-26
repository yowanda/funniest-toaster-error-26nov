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
    # Runtime validation: the written entry must exist, be 1-120 UTF-8
    # characters, and match the expected message bytes exactly.
    if not os.path.isfile(path):
        raise SystemExit("entry.txt was not written")
    expected = MESSAGE.encode("utf-8")
    with open(path, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry.txt invalid length: {len(text)} characters")
    if data != expected:
        raise SystemExit("entry.txt bytes do not match expected message")


if __name__ == "__main__":
    main()
