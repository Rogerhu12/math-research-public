#!/usr/bin/env python3
"""Restore one complete historical Run135 output; no scientific execution."""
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

MANIFEST_SHA256 = "adfc60a6639fb5262c01861235027c08626d322a249311a82eff6c2e54b704c5"
SCHEMA = "completed-run135-reproducible-scientific-output-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/run135-concave-grip-and-cartesian-closed-torus-"


def main():
    return _routine_formulas_v4.restore_run135_completed_output_main(MANIFEST_SHA256, PREFIX, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
