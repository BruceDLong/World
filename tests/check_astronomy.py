#!/usr/bin/env python3
"""Compatibility entry point for the replacement World history checks.

The obsolete two-orientation Earth shape checks have been retired. Arguments,
including --proteus, --root and --normalize, are forwarded to check_history.
Parsing and runtime evaluation now both run by default; use --parse-only to
request parser checks alone.
"""

from check_history import main


if __name__ == '__main__':
    raise SystemExit(main())
