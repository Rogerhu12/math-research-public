#!/usr/bin/env python3
"""Recover the original S4 proof and connector producers without executing them."""
import hashlib
import json
from pathlib import Path
import sys

PACKAGES = [
    ("../r1524/root-and-marks-original.json", "3cfc8486532e14e269a2ab4260d34d2a52c8ef6a", 9551),
    ("../r1534/radial-completion-original.json", "2f5a872c79a954910140f8e2569702f8cdb1cdab", 9990),
    ("../r1537/three-sixteenths-axis-original.json", "af3f326d6befd4ebd37d76f18aa1e0cb93a16992", 2191),
    ("rotation-area-original.json", "287324cc929234a363009778c3234efeb856d5c6", 8147),
    ("world-source.json", "76baf0fe637e44aead53d5129f3b3be7725a1ebf", 7922),
    ("oblique-world-source.json", "2a57c6c369844303e4523aca43a27f111c8ce769", 16818),
    ("rolling-hull-source.json", "b89547e846ffdc2d9bc25e35f75f23a3df6a3b17", 8499),
    ("harmonic-disk-source.json", "bf5a2fd2241e9897c7763ecb5a8418145b04acaa", 14956),
    ("material-membrane-source.json", "65d66878703a8a6455fb3a5d6fff4f9e7999a2d3", 7286),
    ("joint-material-source.json", "8abc252efbac0f2fb62be23b3acd38f05c3af463", 8522),
    ("signed-pocket-source.json", "eb79cd1d6bf59b51e8c8ca791a2bf6fc532557f7", 7395),
    ("continuous-connector-source.json", "1dc1086abccef3f3e77be844bb8667eec76a3648", 9056),
    ("initial-rolling-slab-source.json", "2c842a911f5ead700550bec1d80b5b7e97f68050", 7519),
    ("axial-rotation-all-time-source.json", "fe21606cb30835fb8adbda2e84bb5a070112cd88", 6805),
    ("short-endpoint-source.json", "faacb0f1c66770518a2123ceeb3084cb6dfa1759", 1376),
]

def restore(destination):
    root = Path(__file__).resolve().parent
    files = {}
    for name, sha, length in PACKAGES:
        data = (root / name).read_bytes()
        git_header = b"blob " + str(len(data)).encode() + bytes([0])
        if len(data) != length or hashlib.sha1(git_header + data).hexdigest() != sha:
            raise ValueError(f"Input identity changed: {name}")
        for path, body in json.loads(data)["files"].items():
            if Path(path).name != path or path in {".", ".."}:
                raise ValueError(f"Invalid original filename: {path}")
            if path in files and files[path] != body:
                raise ValueError(f"Conflicting original module: {path}")
            files[path] = body
    destination.mkdir(exist_ok=True, parents=True)
    for path, content in files.items():
        output = destination / path
        body = content.encode()
        if output.exists() and output.read_bytes() != body:
            raise ValueError(f"Existing file differs: {output}")
    for path, content in files.items():
        body = content.encode()
        (destination / path).write_bytes(body)
        print(path, len(body), hashlib.sha256(body).hexdigest())

if __name__ == "__main__":
    restore(Path(sys.argv[1]).resolve())
