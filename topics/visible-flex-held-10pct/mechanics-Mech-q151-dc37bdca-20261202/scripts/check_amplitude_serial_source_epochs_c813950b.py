"""Three source-attribution checks on synthetic scalar rows; no shell model or NPY inputs."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import tempfile

import amplitude_serial_small_c813950b as legacy
import amplitude_serial_small_epochs_c813950b as revised


CASE, LEVEL = "fixture", "P-F24-L12x16"
OLD, NEW = "a"*40, "b"*40
OLD_RUN, NEW_RUN = "301", "302"


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def stamp(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",",":"), allow_nan=False))


def entries():
    result = []
    for i, (src, run) in enumerate(((OLD, OLD_RUN), (OLD, OLD_RUN), (NEW, NEW_RUN))):
        state = digest("synthetic state " + str(i))
        record = dict(alpha_deg=7.5*i, accepted_step=True, turnaround_alias=False,
                      state={"sha256":state}, native_state_source_commit=src,
                      entry_written_by_run_id=run, predictor_kind="synthetic",
                      parent_native_state_sha256=result[-1]["record"]["state"]["sha256"] if i else None,
                      native_readback=dict(state_sha256=state, control_C_mm=1.-i*.1, U_J=i*.001),
                      native_polish={"state_sha256":state})
        entry = dict(branch="forward", record=record,
                     parent_entry_sha256=result[-1]["entry_sha256"] if i else None)
        result.append(dict(entry,entry_sha256=stamp(entry)))
    return result


def write_input(directory, recipe, steps, transitions):
    key = stamp(recipe)
    prefix = f"{CASE}_{LEVEL}_serial_s7.5_{key[:12]}"
    journal = dict(fingerprint=key,recipe=recipe,first_run_id=OLD_RUN,status="fixture",steps=steps)
    doc = dict(case_id=CASE,level=LEVEL,run_id=OLD_RUN,source_commit=recipe["numerical_source_commit"],
               continuation_scheme="native_predecessor",native_polish_before_next_angle=True,
               native_polish_applied_after_compact_continuation=False,trajectory_fingerprint=key,branch="forward",
               anchor={"kind":"natural_A"},status="fixture",records=[step["record"] for step in steps])
    if transitions:
        doc["numerical_source_transitions"] = journal["numerical_source_transitions"] = transitions
    for suffix, value in (("checkpoint",journal),("forward",doc)):
        (directory/f"{prefix}_{suffix}.json").write_text(json.dumps(value)+"\n")


def run(module, directory, host):
    count = module.summarize(directory,CASE,LEVEL,host,f"serial-{CASE}-{LEVEL}-{host}","cycle")
    table = json.loads((directory/"serial_native_accepted_small.json").read_text())
    assert table["accepted_steps"] == count
    return table


def projected(table, name):
    idx = table["columns"].index(name)
    return [table["hashes"][r[idx]] if name.endswith("_i") and r[idx] is not None else r[idx] for r in table["rows"]]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    previous = dict(numerical_source_commit=OLD,script_sha256={"curve.py":digest("old")})
    current = dict(numerical_source_commit=NEW,script_sha256={"curve.py":digest("new"),"predictor.py":digest("add")})
    steps = entries()
    boundary = dict(kind="explicit_native_phase_predictor_continuation", prior_accepted=2,
                    old_source=OLD,new_source=NEW,old_fingerprint=stamp(previous),new_fingerprint=stamp(current),
                    prior_last_entry_sha256=steps[1]["entry_sha256"],
                    prior_last_state_sha256=steps[1]["record"]["state"]["sha256"],
                    parent_run_id=OLD_RUN,parent_segment_sha256=digest("fixture segment"),
                    parent_journal_sha256=digest("fixture original journal"),
                    changed_script_sha256={"curve.py":{"before":digest("old"),"after":digest("new")},
                                           "predictor.py":{"before":None,"after":digest("add")}})
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        old, good, bad = (root/k for k in ("old","good","bad"))
        for directory in (old, good, bad):
            directory.mkdir()
        write_input(old, previous, steps[:2], [])
        original, candidate = run(legacy, old, OLD_RUN), run(revised, old, OLD_RUN)
        assert original.pop("helper_sha256") == hashlib.sha256(Path(legacy.__file__).read_bytes()).hexdigest()
        assert candidate.pop("helper_sha256") == hashlib.sha256(Path(revised.__file__).read_bytes()).hexdigest()
        assert original == candidate, "Legacy table changed outside the identity of the reader"
        write_input(good, current, steps, [boundary])
        table = run(revised, good, NEW_RUN)
        assert table["numerical_source_transitions"] == [boundary]
        for field in ("entry_source_commit_i","state_source_commit_i","readback_source_commit_i"):
            assert projected(table,field) == [OLD,OLD,NEW]
        for field in ("entry_written_by_run_id","state_source_run_id","readback_source_run_id"):
            assert projected(table,field) == [OLD_RUN,OLD_RUN,NEW_RUN]
        assert table["script_sha256_by_numerical_source"] == {OLD:previous["script_sha256"],NEW:current["script_sha256"]}
        assert projected(table,"parent_state_sha256_i") == [None,*projected(table,"state_sha256_i")[:2]]
        wrong = copy.deepcopy(boundary)
        wrong["prior_last_entry_sha256"] = steps[0]["entry_sha256"]
        write_input(bad,current,steps,[wrong])
        try:
            run(revised,bad,NEW_RUN)
        except ValueError as error:
            if "predecessor boundary" not in str(error):
                raise
        else:
            raise AssertionError("Accepted a false predecessor at the epoch boundary")
    result = dict(status="passed", scope="three synthetic source-attribution fixtures",
                  unchanged_legacy_table_except_reader_hash=True, old_new_boundary_verified=True,
                  wrong_parent_boundary_rejected=True, prior_rows=2, new_rows=1,
                  legacy_sha256=hashlib.sha256(Path(legacy.__file__).read_bytes()).hexdigest(),
                  candidate_sha256=hashlib.sha256(Path(revised.__file__).read_bytes()).hexdigest(),
                  check_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), new_physical_solves=0)
    if args.out:
        args.out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
