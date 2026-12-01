"""Sample the three ee6d physical images and verify integer mesh embedding."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import argparse
import json
import subprocess

IDS = (
    "d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2",
    "9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e",
    "f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1",
    "6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1",
    "ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61",
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fields", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    identity = subprocess.check_output(
        ["node", "-e", "console.log(JSON.stringify(require(process.argv[1]).input(process.argv[2]).tags))",
         str(here / "3f95_short_waist_d2_canonical_meridian_gram.cjs"), str(args.fields.resolve())],
        text=True)
    if tuple(json.loads(identity)) != IDS:
        raise ValueError("Incorrect physical or material identity")
    spec = spec_from_file_location("waist_mesh", here / "3f95_short_waist_d2_marked_meridian_meshes.py")
    mesh = module_from_spec(spec)
    spec.loader.exec_module(mesh)
    mesh.emit(args.fields, args.output, IDS, "canonical-rim",
              ("new-chart", "new-physical", "new-full-gram-fine"), "ee6d")

if __name__ == "__main__":
    main()
