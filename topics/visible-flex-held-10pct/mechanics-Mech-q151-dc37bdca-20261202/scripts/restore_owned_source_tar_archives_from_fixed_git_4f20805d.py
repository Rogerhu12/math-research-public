"""Open four unchanged source archives from their original bytes in fixed Git.

The numerical restorer still uses its original CSV member inventory and checks.
No compressed archive is restored into the tracked engineering directory.
"""
from contextlib import contextmanager
import hashlib
from io import BytesIO
import os
from pathlib import Path
import stat
import subprocess
import tarfile

from archive_restore_diagnostics_4f20805d import git_transfer

SOURCE = "374ddd80a26f61421ad63a7e42d328396628dc4e"
BASE_RELATIVE = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
DIRECTORY = "results/source_receipts"
FETCHED_SOURCES = set()
ARCHIVES = {
    "original_free_native_path_records_4f20805d":
        (1205891, "4bad15bba65748debe71f9585ca3e11c8526c68b"),
    "contact_first_level_original_cycles_4f20805d":
        (680264, "03818dc5dacc0a117c3a5a4d000772fe93f09e18"),
    "completed_intermediate_solver_records_4f20805d":
        (576847, "88c41e433adf97e782cad2b5659cb03d7ed113b9"),
    "completed_original_optimizer_diagnostics_4f20805d":
        (435786, "e88d5ece7e446dfb9baceb39e368278ad4149aef"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verified_bytes(raw, specification):
    size, expected_blob = specification
    actual_blob = hashlib.sha1(
        b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    ).hexdigest()
    require(len(raw) == size and actual_blob == expected_blob,
            "Different registered source archive bytes")
    return raw


def captured_git(root, *arguments):
    try:
        result = subprocess.run(
            ["git", *arguments], cwd=root, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, timeout=180, check=False,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError("Timed out reading a fixed source archive") from None
    if result.returncode:
        # Do not include command output, credentials or transport details.
        raise RuntimeError("Fixed source archive Git read failed (status "
                           + str(result.returncode) + ")")
    return result.stdout


def fixed_archive_bytes(base, prefix):
    specification = ARCHIVES[prefix]
    root = Path(captured_git(base, "rev-parse", "--show-toplevel")
                .decode("utf-8").strip()).resolve()
    require(base.relative_to(root).as_posix() == BASE_RELATIVE,
            "Different source archive checkout location")
    key = (root.as_posix(), SOURCE)
    if key not in FETCHED_SOURCES:
        # Fetch first: a pre-fetch cat-file probe can trigger an unbounded
        # implicit transfer in a partial clone. Cache only verified success.
        git_transfer(root, "fetch", "--depth=1", "--filter=blob:none",
                     "--no-tags", "origin", SOURCE)
        require(captured_git(root, "cat-file", "-t", SOURCE).strip() == b"commit",
                "Different fixed source archive revision")
        FETCHED_SOURCES.add(key)
    require(captured_git(root, "cat-file", "-t", SOURCE).strip() == b"commit",
            "Different fixed source archive revision")
    relative = BASE_RELATIVE + "/" + DIRECTORY + "/" + prefix + ".tar.gz"
    tree = captured_git(root, "ls-tree", "-z", "--full-tree", SOURCE, "--", relative)
    records = [row for row in tree.split(b"\0") if row]
    require(len(records) == 1, "Different fixed source archive tree")
    header, path = records[0].split(b"\t", 1)
    require(header.decode("ascii").split() == ["100644", "blob", specification[1]]
            and path.decode("utf-8") == relative,
            "Different fixed source archive path or identity")
    size = captured_git(root, "cat-file", "-s", specification[1]).strip()
    require(size == str(specification[0]).encode("ascii"),
            "Different fixed source archive object size")
    raw = captured_git(root, "cat-file", "blob", specification[1])
    return verified_bytes(raw, specification)


@contextmanager
def open_archive(base, prefix):
    """Supply original tar bytes; all original member verification remains downstream."""
    base = Path(base).resolve()
    path = base / DIRECTORY / (prefix + ".tar.gz")
    specification = ARCHIVES.get(prefix)
    if specification is None:
        # Preserve the previous behavior for every unregistered caller/prefix.
        with tarfile.open(path, "r:gz") as archive:
            yield archive
        return
    if os.path.lexists(path):
        info = path.lstat()
        require(stat.S_ISREG(info.st_mode) and not (stat.S_IMODE(info.st_mode) & 0o111),
                "Different local source archive file type")
        raw = verified_bytes(path.read_bytes(), specification)
    else:
        raw = fixed_archive_bytes(base, prefix)
    with BytesIO(raw) as stream:
        with tarfile.open(fileobj=stream, mode="r:gz") as archive:
            yield archive
