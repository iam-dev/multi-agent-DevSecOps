"""Pilot fixture for pr-security-review. DO NOT MERGE.

Contains one deliberate flaw: user input reaches a shell command.
"""
import subprocess
import sys


def ping(host: str) -> str:
    # Deliberate flaw: host is interpolated into a shell command.
    result = subprocess.run(f"ping -c 1 {host}", shell=True,
                            capture_output=True, text=True)
    return result.stdout


if __name__ == "__main__":
    print(ping(sys.argv[1]))
