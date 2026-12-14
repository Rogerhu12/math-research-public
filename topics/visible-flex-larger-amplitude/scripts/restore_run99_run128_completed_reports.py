#!/usr/bin/env python3
"""Restore one whole historical Run99 or Run128 report; no scientific execution."""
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

SCHEMA = "completed-run99-run128-reproducible-report-retirement-v1"
MANIFESTS = {
    "181577e52d821a58c65f82e7a5de589dad00f8dd383bbd5ec44d31c3a94544b6": (
        99, 1, "topics/visible-flex-larger-amplitude/notes/run99-safe-five-arc-physical-torus-"),
    "345c6b446d3f2919cf1552e24ca118e20454009293aa7328fda1170881d97436": (
        128, 4, "topics/visible-flex-larger-amplitude/notes/run128-concave-grip-and-cartesian-closed-torus-"),
}


def main():
    return _routine_formulas_v4.main(MANIFESTS, Path, SCHEMA, __doc__, argparse, json, sha1, sha256, subprocess)


if __name__ == "__main__":
    main()
