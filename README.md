# File Hasher (Week 1)

Calculates the SHA-256 hash of every file in `test_folder`, the foundation of file integrity checking.

## Legal and ethical note
Scanning or attacking systems you do not own or have written permission to test is illegal.
This tool only monitors its own test folder. Only monitor files you own or have written permission to use.

## Run (Python 3.8+, no extra packages)
    python hash_files.py
    python hash_files.py --algorithm sha1
    python hash_files.py --file missing.txt    # shows error handling

## Try the change detection
1. Run the script and note the hash of `file1.txt`.
2. Change one character in `file1.txt` and save.
3. Run again: that hash is completely different, the others are unchanged.

## How it works
A cryptographic hash is a fixed-length fingerprint of data. The same bytes always give the same hash,
and any change gives a very different one. Files are opened in binary mode and read in 4096-byte chunks,
so large files do not fill memory.

## Why SHA-256 over SHA-1
SHA-1 is broken for collision resistance: researchers have produced two different files with the same
SHA-1 hash (the SHAttered attack, 2017). SHA-256 has no known practical collisions.
SHA-1 is included only for comparison.

## Verify the output
- Windows: `certutil -hashfile test_folder\file1.txt SHA256`
- Linux: `sha256sum test_folder/file1.txt`
