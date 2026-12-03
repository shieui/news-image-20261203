"""Copy the pre-rendered news image to the output directory.

This program does no drawing and needs no network: it copies the
entry.png shipped beside it to <output>/entry.png, where <output> is
$MAKEFUN_OUTPUT_DIR when set and /output otherwise. The copy is
byte-for-byte, so repeated runs produce identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    # Guard against a truncated write: the copy must be whole.
    if os.path.getsize(target) != os.path.getsize(source):
        raise RuntimeError("entry.png copy is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
