#!/usr/bin/env python3
"""news-image-20261128 entry program.

Copies the bundled entry.png ("The Day in a Spiral") into the output
directory requested by MAKEFUN_OUTPUT_DIR (default /output) and checks
the copy byte-for-byte, so both grader runs write identical bytes.

Standard library only. No network, no subprocess, no dynamic imports,
no environment secrets are read -- only the output directory path.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"

def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)

    shutil.copyfile(source, target)

    expected = file_sha256(source)
    actual = file_sha256(target)
    if expected != actual:
        print("sha256 mismatch: %s != %s" % (actual, expected), file=sys.stderr)
        return 1
    if os.path.getsize(source) != os.path.getsize(target):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (target, os.path.getsize(target), actual))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
