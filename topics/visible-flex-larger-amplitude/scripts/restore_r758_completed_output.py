#!/usr/bin/env python3
"""Restore one complete historical R758 output; no scientific execution."""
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

MANIFEST_SHA256 = "56cd849c333f553418804e01a68e0931ad2f594b8d8dd0a21f5662dc026be04c"
SCHEMA = "completed-r758-reproducible-scientific-output-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/r758-curved-crown-46156613563-1-"


def main():
    return _routine_formulas_v4.restore_run135_completed_output_main(MANIFEST_SHA256, PREFIX, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
