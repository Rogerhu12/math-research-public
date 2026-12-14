#!/usr/bin/env python3
"""Restore one whole historical Run84, Run94 or Run142 report; no scientific execution."""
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

SCHEMA = "completed-run84-run94-run142-reproducible-report-retirement-v1"
MANIFESTS = {
    "e18d7fe1cc589aca4565444e425bae1766b97ea729cdb2179b05e6d1c67723c2": (
        84, 1, "topics/visible-flex-larger-amplitude/notes/run84-wide-periodic-lip-reach-"),
    "aef14fd7e57d90cb6d0b2675d393168e5c4a60d165596e39c42d536d332c4008": (
        94, 1, "topics/visible-flex-larger-amplitude/notes/run94-central-cylinder-free-disks-and-shoulders-"),
    "49dc9ff13c16547f25180d505caf243cbd6cd51356e2af43ad90e246e9c44831": (
        142, 3, "topics/visible-flex-larger-amplitude/notes/run142-thick-dwell-spatial-spheres-"),
}


def main():
    return _routine_formulas_v4.main(MANIFESTS, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
