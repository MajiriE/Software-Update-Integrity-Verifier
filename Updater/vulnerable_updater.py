import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Demonstrate accepting a release without verifying its signature."
    )
    parser.add_argument("release", type=Path, help="Path to a local demo text file")
    args = parser.parse_args()

    try:
        contents = args.release.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Could not read the demo file: {error}\n")

    print("ACCEPTED (signature verification skipped)")
    print(f"File contents: {contents.strip()}")


if __name__ == "__main__":
    main()