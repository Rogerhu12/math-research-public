#!/usr/bin/env python3
"""Restore one complete historical Run105 report; no scientific execution."""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_scripts_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess

MANIFEST_SHA256 = "5cd721a2c06db5a4faa43728d2b9363171240d5623dff8d62954c0bdefbc9103"
SCHEMA = "completed-run105-reproducible-report-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/run105-finite-polynomial-core-torus-"


def main():
    return _routine_formulas_v4.restore_run116_repaired_completed_report_main(MANIFEST_SHA256, PREFIX, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
