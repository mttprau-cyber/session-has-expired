"""Entry program: writes the one-line expired-session notice.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: same bytes on every run.
Standard library only, no network, reads nothing outside the repo.
"""

import os

LINE = "Your session has expired. Please log in again \u2014 everything you wrote in the last hour was still warm when we threw it away."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
