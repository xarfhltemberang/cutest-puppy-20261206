"""Copy the bundled cutest-puppy image to the make.fun output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    """Write entry.png into $MAKEFUN_OUTPUT_DIR (default /output)."""
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
