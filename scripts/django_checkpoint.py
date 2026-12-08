"""Write one standalone teaching checkpoint into a new or empty directory."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from learning.content.django.downloads import checkpoint_files


def write_checkpoint(number, destination):
    destination = Path(destination)
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        raise ValueError("Choose a new or empty directory. Existing work is preserved.")
    files = checkpoint_files(number)
    for name, code in files.items():
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(code, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", type=int, choices=range(1, 48), metavar="LESSON")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        write_checkpoint(args.lesson, args.destination)
    except ValueError as error:
        parser.error(str(error))
    print(args.destination.resolve())
