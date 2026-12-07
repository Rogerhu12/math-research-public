"""Inspect registered operating receipts once the requested scientific documents are saved."""
from pathlib import Path

from inspect_registered_location_files_and_current_relative_references_4f20805d import audit as inspect


REGISTRATIONS = (
    ("inspect_completed_runtime_location_files_set_a_4f20805d",
     "07eda00c133d4942e9d9158432d0c8f2b1a01e023f6aa0870b8d402a811732b7"),
    ("inspect_completed_runtime_location_files_set_b_4f20805d",
     "0298898bd91dee396e73801244dd4d44035ed99f239577b392b0f718c192643b"),
    ("inspect_completed_runtime_location_files_set_c_4f20805d",
     "8043ef9bf530dfcf21c4d8a3e417363f27688227ad3f2b23dce6da5e4c670660"),
    ("inspect_completed_runtime_location_files_set_d_4f20805d",
     "2d29ee7f011c2c20ac910c9a487ae5d08cd95a0aec68d723909364f20dad36a8"),
    ("inspect_completed_runtime_location_files_set_e_4f20805d",
     "d95223e967efbc4127f363776eaf4769df630767f6ff8e3af6bee6865c4de0b5"),
)


def audit(out):
    """Keep each reference check independent of the measured controls."""
    for stem, digest in REGISTRATIONS:
        key = stem.split("_set_")[1].split("_")[0]
        inspect(Path(out) / "operating_location_references" / key, stem, digest)
