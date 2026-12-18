"""Write the make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "The jasmine absolute costs more than the alcohol. 1g coffee absolute, 2g vanillin, .5g jasmine absolute, .5g orange blossom absolute, 1g pear accord, .5g pink pepper, 1.5g patchouli, 1g cedarwood, 32g perfumer's alcohol. Four weeks dark, one week cold, patch test 24h."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
