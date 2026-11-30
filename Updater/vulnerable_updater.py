import argparse
import urllib.request

def main():
    parser = argparse.ArgumentParser(
        description="Demonstrate accepting a release without verifying its signature."
    )
    parser.add_argument("release", help="URL of the demo update")
    args = parser.parse_args()

    try:
        with urllib.request.urlopen(args.release) as response:
            contents = response.read().decode("utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Could not download the update: {error}\n")

    print("ACCEPTED (signature verification skipped)")

    if contents.strip() in (
        'print("Malicious Update Executed")',
        'print("Legitimate Update Executed")'
    ):
        exec(contents.strip())
    else:
        parser.exit(1, "Unsupported demo script.\n")


if __name__ == "__main__":
    main()