#!/usr/bin/env python3
"""Restore one complete historical Run157 A1 audit report; no scientific execution."""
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

MANIFEST_SHA256 = "586f5f1d2a1253f6a6c1f8ace911d57b24fb0678dfa99f06159f2be273140bce"
SCHEMA = "completed-run157-a1-reproducible-scientific-output-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/run157-original-reports-46591744290/scientific/audit/F"


def main():
    return _routine_formulas_v4.restore_run157_completed_a1_reports_main(MANIFEST_SHA256, PREFIX, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
