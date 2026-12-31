#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the final run-by-nobody text to /output/entry.txt.

The entry text lives in entry.txt beside this file, copied word for
word from the mechanism's final day-3 return. It is validated as
UTF-8, 1 to 1000 characters, and not only whitespace before writing.
OUTPUT_DIR redirects the output folder for local testing; in the
make.fun sandbox it is unset, so the output is /output/entry.txt.
"""
import os

MAX_CHARS = 1000


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp, "wb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
