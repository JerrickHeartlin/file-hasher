"""Print the SHA-256 (or SHA-1) hash of every file in ./test_folder."""
import argparse
import hashlib
import sys
from pathlib import Path

CHUNK_SIZE = 4096
TEST_FOLDER = Path(__file__).resolve().parent / "test_folder"


def hash_file(path, algorithm="sha256"):
    """Read the file in chunks and return its hex hash, or None if unreadable."""
    hasher = hashlib.new(algorithm)
    try:
        with open(path, "rb") as f:  # binary mode works for any file type
            while chunk := f.read(CHUNK_SIZE):
                hasher.update(chunk)
    except OSError as error:
        print(f"[!] Could not read {path.name}: {error.strerror}", file=sys.stderr)
        return None
    return hasher.hexdigest()


def main():
    parser = argparse.ArgumentParser(description="Hash the files in test_folder.")
    parser.add_argument("--algorithm", choices=["sha256", "sha1"], default="sha256")
    parser.add_argument("--file", help="hash only this file from test_folder")
    args = parser.parse_args()

    if not TEST_FOLDER.is_dir():
        sys.exit(f"[!] Folder not found: {TEST_FOLDER}")

    if args.file:
        paths = [TEST_FOLDER / Path(args.file).name]  # stay inside test_folder
    else:
        paths = sorted(p for p in TEST_FOLDER.iterdir() if p.is_file())

    print(f"{args.algorithm.upper()} hashes:")
    for path in paths:
        digest = hash_file(path, args.algorithm)
        if digest:
            print(f"{digest}  {path.name}")


if __name__ == "__main__":
    main()
