"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the expired-session login notice, rewritten as funny and as painful
as possible.
"""

import os

LINE = (
    "Your session has expired, please log in again — "
    "the essay you rewrote twice just moved on, found someone new, "
    "and is doing just fine without you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
