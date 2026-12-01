#!/usr/bin/env python3
"""Entry point for the make.fun one-liner submissions.

Prints the one-liner submitted to each competition, keyed by slug.
Usage: python3 main.py [slug]
"""
import json
import sys

from oneliners import entries


def main():
    if len(sys.argv) > 1:
        slug = sys.argv[1]
        if slug not in entries:
            print(f"no entry for {slug}", file=sys.stderr)
            sys.exit(1)
        print(entries[slug])
        return
    print(json.dumps(entries, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
