"""List original small contact and material-reference JSON objects shared by regular Git paths."""
from collections import defaultdict
import hashlib
import os
import re
import stat
import subprocess

CONTACT = re.compile(r"(?:source_step_[0-9]{3}|physical_[0-9]{3}|source_faces_[0-9]{3}_source_predecessor)\.json")
OBJECT = re.compile(r"path_objects/[0-9a-f]{64}\.json")
MATERIAL = {"explicit_native_coordinate_frame.json", "archived_frame_replay.json",
            "captured_native_replay.json", "canonical_natural_components.json",
            "retained_material_reference_replay.json", "natural_references.json"}


def reviewed_family(path):
    parts = path.split("/")
    if len(parts) < 6 or parts[:2] != ["results", "runs"] or not parts[2].isdigit() or parts[4] != "output":
        return False
    member = "/".join(parts[5:])
    if parts[3].startswith("extension-1-contact-"):
        return bool(CONTACT.fullmatch(member) or OBJECT.fullmatch(member))
    return parts[3].startswith("extension-1-") and member in MATERIAL


def audit(base):
    # Include all tracked links, even when their paths are outside the output families.
    raw = subprocess.check_output(["git", "ls-files", "-s", "-z", "--", "."], cwd=base)
    incoming, groups = set(), defaultdict(list)
    for record in raw.split(b"\0"):
        if not record:
            continue
        meta, name = record.split(b"\t", 1)
        mode, oid, stage = meta.decode("ascii").split()
        path = os.fsdecode(name)
        if stage != "0":
            continue
        absolute = base / path
        if mode == "120000":
            if absolute.is_symlink():
                incoming.add(os.path.normpath(os.path.join(os.path.dirname(path), os.readlink(absolute))))
            continue
        if mode != "100644" or not reviewed_family(path):
            continue
        state = absolute.lstat()
        if stat.S_ISREG(state.st_mode) and 2000 <= state.st_size < 100000:
            groups[(oid, state.st_size)].append(path)
    choices = []
    for (oid, size), paths in groups.items():
        if len(paths) < 2:
            continue
        ordered = sorted(paths, key=lambda n: (int(n.split("/")[2]), n))
        target = ordered[0]
        for source in ordered[1:]:
            if source not in incoming:
                choices.append((size, source, target, oid))
    choices.sort(key=lambda r: (-r[0], r[1]))
    selected, bodies = [], {}
    for size, source, target, oid in choices[:64]:
        if oid not in bodies:
            a = (base / target).read_bytes()
            if len(a) != size or hashlib.sha1(b"blob "+str(size).encode()+b"\0"+a).hexdigest() != oid:
                raise ValueError("Different target from the Git index: "+target)
            bodies[oid] = hashlib.sha256(a).hexdigest()
        a = (base / source).read_bytes()
        if len(a) != size or hashlib.sha256(a).hexdigest() != bodies[oid]:
            raise ValueError("Different source from the target: "+source)
        selected.append(dict(source=source, ordinary_target=target, bytes=size, git_blob=oid, sha256=bodies[oid]))
    return dict(schema="q151-tracked-contact-and-frame-exact-duplicate-candidates-v1",
                checkout=subprocess.check_output(["git","rev-parse","HEAD"],cwd=base,text=True).strip(),
                exact_ordinary_candidates=len(choices), selected=selected,
                selected_original_bytes=sum(row["bytes"] for row in selected),
                changed_repository_paths=0)
