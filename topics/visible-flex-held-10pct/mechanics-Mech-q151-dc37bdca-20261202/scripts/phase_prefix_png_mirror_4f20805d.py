"""Mirror three phase-history plots, reusing an identical permanent predecessor image."""

import hashlib
import json
import os
import re
import shutil
import stat
from pathlib import Path


FIGURES = "phase_history_figures"
FIGURE_INDEX = FIGURES + "/figures.json"
PLOTS = frozenset(FIGURES + "/" + name + "_vs_orientation.png"
                  for name in ("amplitude", "energies", "torque_and_strains"))
PRODUCER_FIELDS = {"source_commit", "run_id", "attempt", "case"}
RESUME = re.compile(r"([0-9]+)/([0-9]+)/([A-Za-z0-9][A-Za-z0-9_-]{0,79})/[0-9]+/[0-9a-f]{64}")


def file_identity(path, *, require_png=False):
    with path.open("rb") as stream:
        if require_png:
            if stream.read(8) != b"\x89PNG\r\n\x1a\n":
                raise ValueError("Expected a PNG signature")
            stream.seek(0)
        return {"bytes": os.fstat(stream.fileno()).st_size,
                "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}


def signed_json(path, identity):
    raw = path.read_bytes()
    if len(raw) != identity["bytes"] or hashlib.sha256(raw).hexdigest() != identity["sha256"]:
        raise ValueError("Plot index differs from the producer manifest")
    return json.loads(raw)


def equivalence_fields(index):
    if index["schema"] != "q151-actual-phase-history-figures-v1":
        raise ValueError("Unknown phase-history plot schema")
    for key in ("contract", "csv_sha256", "summary_sha256", "source_document_sha256"):
        if not re.fullmatch(r"[0-9a-f]{64}", index[key]):
            raise ValueError("Missing plotted-prefix identity")
    documents = index["actual_documents"]
    if not documents or len(documents) != index["actual_controls"]:
        raise ValueError("Missing plotted state documents")
    for row in documents:
        if not re.fullmatch(r"[0-9a-f]{64}", row["x_sha256"]) or not row["node_contract"]:
            raise ValueError("Missing state identity")
        if row["document"] is not None and not re.fullmatch(r"[0-9a-f]{64}", row["document_sha256"]):
            raise ValueError("Missing state-document hash")
    fields = {key: value for key, value in index.items() if key not in PRODUCER_FIELDS}
    return json.dumps(fields, sort_keys=True, allow_nan=False)


def same_prefix_plots(runs, output, destination, job):
    """Return candidates only after validating both plotted prefixes and CSV identities."""
    try:
        if not (output / FIGURE_INDEX).is_file() or not (output / "phase_history.csv").is_file():
            return {}
        args = job["args"]
        if args.count("--resume") != 1:
            return {}
        pointer = RESUME.fullmatch(args[args.index("--resume") + 1])
        if pointer is None:
            return {}
        run, attempt, case = pointer.groups()
        previous = runs / run / f"extension-{attempt}-{case}"
        runs = runs.resolve(strict=True)
        if previous.resolve(strict=True) != runs / run / f"extension-{attempt}-{case}":
            return {}
        if previous.resolve() == destination.resolve():
            return {}
        manifest = json.loads((previous / "run.json").read_bytes())
        if (manifest["run_id"], manifest["attempt"], manifest["case"]) != (run, attempt, case):
            return {}
        files = manifest["outputs"]
        old_output = previous / "output"
        old = signed_json(old_output / FIGURE_INDEX, files[FIGURE_INDEX])
        new = json.loads((output / FIGURE_INDEX).read_bytes())
        if (old["run_id"], old["attempt"], old["case"]) != (run, attempt, case):
            return {}
        if (new["run_id"], new["attempt"], new["case"]) != (
                destination.parent.name, destination.name.split("-", 2)[1], job["name"]):
            return {}
        if equivalence_fields(old) != equivalence_fields(new):
            return {}
        csv = file_identity(output / "phase_history.csv")
        if csv != files["phase_history.csv"] or csv != file_identity(old_output / "phase_history.csv"):
            return {}
        if csv["sha256"] != new["csv_sha256"] or set(old["figures"]) != PLOTS:
            return {}
        return {key: (runs, old_output / key, files[key])
                for key in PLOTS if files[key] == old["figures"][key]}
    except (AttributeError, IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError):
        return {}


def mirror_plot_or_copy(source, target, identity, candidate):
    if candidate is not None:
        try:
            runs, historical, signed = candidate
            regular = historical.resolve(strict=True)
            parts = regular.relative_to(runs).parts
            if (len(parts) == 5 and parts[0].isdigit()
                    and re.fullmatch(r"extension-[0-9]+-[A-Za-z0-9][A-Za-z0-9_-]{0,79}", parts[1])
                    and parts[2:4] == ("output", FIGURES) and parts[4] == source.name
                    and stat.S_ISREG(regular.lstat().st_mode)
                    and signed == identity == file_identity(regular, require_png=True)
                    and not os.path.lexists(target)):
                target.symlink_to(os.path.relpath(regular, target.parent))
                return
        except (KeyError, OSError, RuntimeError, TypeError, ValueError):
            pass
    # Replacing a previous link must never modify the older image.
    if target.is_symlink():
        target.unlink()
    shutil.copyfile(source, target)
