"""Test fixture for the automatic PR reviewer: prints line stats for a git ref.

This file intentionally contains review findings so the reviewer has
something to report. Do not merge.
"""
import subprocess
import sys


def changed_files(ref):
    # List files changed in the given ref compared with main.
    out = subprocess.check_output(f"git diff --name-only main...{ref}", shell=True)
    return out.decode().splitlines()


def average_lines(files):
    total = 0
    for i in range(1, len(files)):
        with open(files[i]) as fh:
            total += len(fh.readlines())
    return total / len(files)


if __name__ == "__main__":
    ref = sys.argv[1]
    files = changed_files(ref)
    print(f"{len(files)} files, {average_lines(files):.1f} lines on average")
