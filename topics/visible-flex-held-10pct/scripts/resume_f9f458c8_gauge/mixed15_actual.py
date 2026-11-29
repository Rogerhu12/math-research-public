#!/usr/bin/env python3
"""Attach the full native tail and freeze the returned metric of the fixed mixed15 family."""
from pathlib import Path
import sys

from slow36_actual import main


if __name__=="__main__":
    entry=Path(__file__).resolve()
    sys.exit(main(entry.with_name("mixed15-profile.json"),entry,"fixed_mixed15_input"))
