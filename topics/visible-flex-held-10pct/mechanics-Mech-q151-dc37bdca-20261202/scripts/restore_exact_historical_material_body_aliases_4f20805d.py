"""Restore only the exact historical material-body aliases registered by census596.

Canonical bodies remain ordinary complete files. No numerical JSON is parsed,
no scientific object is serialized, and no network or Git command is used.
"""
from hashlib import sha1, sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = "q151-exact-historical-material-alias-registry-v1"
POINTER = "q151-exact-historical-material-alias-v1"
REGISTRY = [
    "parameters/registered_exact_historical_material_body_aliases_4f20805d.json",
    42209,
    "1509befc9d94c8b535a634639a37d50527712edf5001b800a56a418098842c62",
    "99153a9d47b786dfcdd6c38fcdedc9a6310b0b79",
]
SOURCE = "3eb3eeaa65083b51e164a5c297f3da6588d32a3a"
PATTERN = re.compile(
    r"results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/"
    r"output/(?:middle_membrane_657/)?material_fields/"
    r"[0-9a-f]{64}_[0-9a-f]{64}/g[35]t[0-9]+_measured\.json")
CENSUS = dict(
    commit="62c99e3eb3b6c7144ab23b551437f19b65b6971e",
    path="results/runs/48443275186/extension-1-inspect-exact-historical-material-body-duplicates-for-capacity/output/exact_historical_material_body_duplicate_candidates.json",
    bytes=42826,
    sha256="c528dbbf6e646cf2cef5f8119b6812f181a084952ab10b815c3d3ed34081a2fb",
    git_blob="6f5b7c4ed7849230c54975add2e0b40b908b8ef4",
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode("ascii")


def signature(data):
    return (len(data), sha256(data).hexdigest(),
            sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest())


def checked_path(relative):
    require(isinstance(relative, str), "Nontext registered path")
    path = PurePosixPath(relative)
    require(not path.is_absolute() and path.as_posix() == relative and
            ".." not in path.parts and "\\" not in relative,
            "Invalid registered relative path")
    full = BASE
    for component in path.parts:
        full = full / component
        require(not full.is_symlink(), "Symlink in registered restoration path")
    require(full.resolve().is_relative_to(BASE), "Restoration path escaped the task")
    return full


def read_complete(relative, allow_missing=False):
    full = checked_path(relative)
    try:
        info = full.lstat()
    except FileNotFoundError:
        require(allow_missing, "Missing registered complete body " + relative)
        return None
    require(stat.S_ISREG(info.st_mode) and 0 < info.st_size < 100000,
            "Registered body is not a complete small ordinary file")
    data = full.read_bytes()
    require(len(data) == info.st_size, "Body changed while being read")
    return data


def coordinate(table, value):
    require(isinstance(value, list) and len(value) == 2 and
            all(type(v) is int for v in value), "Invalid alias coordinate")
    i, j = value
    prefixes, tails = table["directory_prefixes"], table["material_tails"]
    require(0 <= i < len(prefixes) and 0 <= j < len(tails), "Alias coordinate out of range")
    relative = prefixes[i] + "/" + tails[j]
    match = PATTERN.fullmatch(relative)
    parts = PurePosixPath(relative).parts
    require(match is not None and int(match.group(1)) <= 48319388235 and
            len(parts) in (8, 9) and
            (len(parts) != 9 or parts[5] == "middle_membrane_657"),
            "Different historical material path grammar")
    checked_path(relative)
    return relative


def pointer_bytes(group, alias):
    return encoded(dict(schema=POINTER, registry=[REGISTRY[0], REGISTRY[2]],
                        group=group, alias=alias))


def registration():
    data = read_complete(REGISTRY[0])
    require(signature(data) == tuple(REGISTRY[1:]), "Different complete alias registry")
    table = json.loads(data)
    require(table["schema"] == SCHEMA and table["pointer_schema"] == POINTER and
            table["source_commit"] == SOURCE and table["census"] == CENSUS and
            table["restorer"] == "scripts/" + HERE.name and
            table["repository"] == "Rogerhu12/math-research-public" and
            table["base_relative_to_repository"] ==
            "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202" and
            table["path_pattern"] == PATTERN.pattern and table["allowed_path_lengths"] == [8, 9] and
            table["maximum_run_id_inclusive"] == 48319388235 and
            table["minimum_body_bytes_exclusive"] == 1000 and
            table["maximum_body_bytes_exclusive"] == 100000 and
            table["canonical_bodies_retained"] is True and table["alias_chains_permitted"] is False and
            table["numerical_parsing"] is False and table["body_transformation"] is False,
            "Different exact restoration contract")
    for key in ("directory_prefixes", "material_tails"):
        values = table[key]
        require(isinstance(values, list) and all(isinstance(v, str) for v in values) and
                len(values) == len(set(values)), "Repeated or nontext coordinate dictionary")
    canonical, aliases, groups = set(), set(), []
    count = total = 0
    for index, row in enumerate(table["groups"]):
        require(set(row) == {"aliases", "bytes", "canonical", "git_blob", "sha256"} and
                type(row["bytes"]) is int and 1000 < row["bytes"] < 100000 and
                re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) is not None and
                re.fullmatch(r"[0-9a-f]{40}", row["git_blob"]) is not None and
                isinstance(row["aliases"], list) and row["aliases"],
                "Invalid exact original body identity")
        source = coordinate(table, row["canonical"])
        require(source not in canonical, "Repeated retained canonical")
        canonical.add(source)
        destinations = []
        for value in row["aliases"]:
            target = coordinate(table, value)
            require(target not in aliases, "Repeated alias target")
            aliases.add(target)
            destinations.append((target, pointer_bytes(index, value)))
            count += 1
            total += row["bytes"]
        groups.append((source, tuple(row[k] for k in ("bytes", "sha256", "git_blob")), destinations))
    require(len(groups) == table["group_count"] == 109 and
            count == table["alias_count"] == 131 and
            total == table["original_alias_body_bytes"] == 677038 and
            canonical.isdisjoint(aliases), "Alias chain or different complete scope")
    return groups


def replace_original(relative, expected_previous, body, expected_signature):
    target = checked_path(relative)
    require(read_complete(relative, allow_missing=True) == expected_previous,
            "Alias changed after complete preflight")
    target.parent.mkdir(parents=True, exist_ok=True)
    target = checked_path(relative)
    fd, name = tempfile.mkstemp(prefix=target.name + ".restore-", suffix=".tmp", dir=target.parent)
    temporary = Path(name)
    try:
        with os.fdopen(fd, "wb") as output:
            output.write(body)
            output.flush()
            os.fsync(output.fileno())
        os.chmod(temporary, 0o644)
        require(signature(temporary.read_bytes()) == expected_signature,
                "Different complete temporary original")
        require(read_complete(relative, allow_missing=True) == expected_previous,
                "Alias changed before atomic replacement")
        os.replace(temporary, target)
        require(signature(read_complete(relative)) == expected_signature,
                "Different restored original body")
    finally:
        if temporary.exists():
            temporary.unlink()


def restore():
    groups = registration()
    verified = []
    canonical_bytes = 0
    for source, expected, destinations in groups:
        body = read_complete(source)
        require(signature(body) == expected, "Changed retained canonical " + source)
        verified.append((body, expected, destinations))
        canonical_bytes += len(body)
    pending = []
    already_original = 0
    for body, expected, destinations in verified:
        for target, pointer in destinations:
            previous = read_complete(target, allow_missing=True)
            if previous == body:
                require(signature(previous) == expected, "Different original alias identity")
                already_original += 1
            else:
                require(previous is None or previous == pointer,
                        "Target is neither the exact pointer nor original body: " + target)
                pending.append((target, previous, body, expected))
    for target, previous, body, expected in pending:
        replace_original(target, previous, body, expected)
    return dict(schema=SCHEMA + "/restored", registry=REGISTRY,
                canonical_bodies_verified=len(verified), canonical_bytes_verified=canonical_bytes,
                canonical_bodies_written=0, registered_aliases=131,
                aliases_restored=len(pending), aliases_already_original=already_original,
                original_bytes_written=sum(len(row[2]) for row in pending),
                numerical_bodies_parsed=0, numerical_bodies_reserialized=0,
                network_requests=0, git_commands=0)


if __name__ == "__main__":
    print(json.dumps(restore(), sort_keys=True, separators=(",", ":")))
