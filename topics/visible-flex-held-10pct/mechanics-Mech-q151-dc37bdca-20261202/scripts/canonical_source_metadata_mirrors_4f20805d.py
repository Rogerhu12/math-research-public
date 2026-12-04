"""Mirror the two byte-identical metadata records inherited from the first canonical F5 run."""

from hashlib import sha256
import json
import os
from pathlib import Path


ORIGINAL_RUN = "47256585748"
ORIGINAL_CASE = "H060-explicit-native-canonical-F5-natural-and-first5"
ORIGINAL_REVISION = "ca222279b815f65abe86d23bbe06302b993d87ba"
ORIGINAL_MANIFEST_SHA256 = "ed47a3755654d13392e31d6fa2e416609564aa86e31851e82eff1f14a6d99d26"

# Each destination member has one permanent original, with its original physical contract.
RECORDS = {
    "initial/source.json": (
        "source.json", 30278,
        "7b936c0b65d25a55616eb492a2a68172467bd901678d0bdf1208279db8e3443f",
        "8f0f2ed026e3db122b9710dbcacb47ff6a10541881ae98712af2320ea4ab1772",
    ),
    "canonical_natural_components.json": (
        "canonical_natural_components.json", 46658,
        "f0088c2bd3d527c9920bd5cf5089c08f2f2746177b6360deb108eca030871ae1",
        "30a3055b3936457b472e3a71c9d27358b933073dc1b4df7df808810dd322b593",
    ),
}


def link_original_metadata(source, target, rel, record, runs, archive_id, source_status):
    registered = RECORDS.get(rel.as_posix())
    if registered is None or not archive_id.isdigit() or int(archive_id) <= 0 or source_status != "success":
        return False
    original_name, size, digest, contract = registered
    if record != {"bytes": size, "sha256": digest}:
        return False
    try:
        runs = runs.resolve(strict=True)
        destination = target.parent.resolve(strict=True) / target.name
        parts = destination.relative_to(runs).parts
        if (len(parts) != 3 + len(rel.parts) or not parts[0].isdigit() or parts[0] == ORIGINAL_RUN
                or not parts[1].startswith("extension-") or parts[2] != "output" or parts[3:] != rel.parts
                or os.path.lexists(target)):
            return False
        original_run = runs / ORIGINAL_RUN / ("extension-1-" + ORIGINAL_CASE)
        manifest_path = original_run / "run.json"
        original = original_run / "output" / original_name
        if (manifest_path.resolve(strict=True) != manifest_path or original.resolve(strict=True) != original
                or not manifest_path.is_file() or not original.is_file()):
            return False
        manifest = manifest_path.read_bytes()
        if sha256(manifest).hexdigest() != ORIGINAL_MANIFEST_SHA256:
            return False
        producer = json.loads(manifest)
        if (producer["run_id"], producer["attempt"], producer["case"], producer["source_sha"]) != (
                ORIGINAL_RUN, "1", ORIGINAL_CASE, ORIGINAL_REVISION):
            return False
        if producer["outputs"][original_name] != record or original.stat().st_size != size:
            return False
        data = original.read_bytes()
        if sha256(data).hexdigest() != digest or source.read_bytes() != data or json.loads(data)["contract"] != contract:
            return False
        target.symlink_to(os.path.relpath(original, destination.parent))
        return True
    except (KeyError, ValueError, RuntimeError, OSError, TypeError):
        return False
