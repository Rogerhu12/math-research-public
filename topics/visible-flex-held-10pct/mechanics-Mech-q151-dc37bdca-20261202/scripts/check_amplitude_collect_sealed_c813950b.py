"""Read actual native first segments and H150/0.6 successors; no shell model is constructed."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import tempfile
from unittest import mock

import amplitude_collect as collect
import amplitude_serial_provenance_c813950b as provenance


ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT/"results/amplitude_c813950b/runs"
FIRST = [("H150-h010","46962832362","46962837848"),("H150-h020","46962842766","46962845495"),
         ("H150-h040","46962850721","46962852901"),("H150-h060","46948623547","46949320372"),
         ("H150-h080","46962853848","46962860347"),("D150-h060","46962871390","46962873926")]


def canonical(case, level, host):
    directory = RUNS/host/f"serial-{case}-{level}-{host}"
    view = json.loads((directory/"post_seal/serial_native_accepted_small.json").read_text())
    return directory/next(f for f in view["source_files_sha256"] if f.endswith("_forward.json"))


def rejects(call, token):
    try:
        call()
    except ValueError as exc:
        if token.lower() not in str(exc).lower():
            raise
        return
    raise AssertionError("Expected rejection: "+token)


def test_fork_selection():
    # Selection only: three small mock bundle descriptors. No quantities are synthetic physics.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        directories, packets = {}, {}
        group = dict(case_id="toy",level="L",frame="polar_caps",family_order=24,angle_step_deg=1,
                     trajectory_fingerprint="unchanged")
        for key in ("p","x","y"):
            directory = root/key/f"serial-toy-L-{key}"
            directory.mkdir(parents=True)
            path = directory/"toy_L_serial_s1_forward.json"
            path.write_text("{}")
            (directory/"run.json").write_text(json.dumps(dict(run_id=key,serial_sealed_segment={"fixture":True})))
            directories[key] = path
            parent = None if key=="p" else "p"
            prefix = [{"entry_sha256":"initial","record":{"state":{"sha256":"initial-state"}}}]
            steps = prefix if parent is None else prefix+[{"entry_sha256":key,"record":{"state":{"sha256":key}}}]
            packets[key] = dict(host=key,directory=directory,docs={"forward":path},small=dict(group),
                                checkpoint=dict(steps=steps),checkpoint_sha="journal-"+key,seal_sha="seal-"+key,
                                seal=dict(parent_run_id=parent,parent_segment_sha256="seal-p",parent_fingerprint="unchanged",
                                          fingerprint="unchanged",prior_accepted=int(parent is not None),accepted_this_segment=1))
        def bundle(directory, manifest, origins):
            return packets[manifest["run_id"]]
        with mock.patch.object(provenance,"read_seal",bundle):
            inputs = list(directories.values())
            rejects(lambda:provenance.select_sealed(inputs),"forked")
            selected, _ = provenance.select_sealed(inputs,["x"])
            assert selected == [directories["x"]]
            rejects(lambda:provenance.select_sealed([directories["p"],directories["p"]]),"duplicate")
            packets["x"]["seal"]["parent_segment_sha256"] = "wrong"
            rejects(lambda:provenance.select_sealed([directories["p"],directories["x"]]),"predecessor boundary")


def check_same_source_h080():
    case, level, parent, child = "H150-h080", "P-F24-L12x16", "46962853848", "47022339741"
    paths = [canonical(case, level, run) for run in (parent, child)]
    rows, refs = collect.load_runs(paths, "polar_caps", "native_predecessor")
    assert len(rows) == 20 and len(refs) == 1
    by_index = {r["serial_journal_index"]: r for r in rows}
    assert sorted(by_index) == list(range(20))
    assert all(by_index[i]["serial_entry_source_run_id"] == parent for i in range(10))
    for i in range(10, 19):
        row = by_index[i]
        assert row["serial_entry_source_run_id"] == row["serial_readback_source_run_id"] == child
        assert row["serial_coefficient_source_run_id"] == parent
        assert row["state_sha256"] == by_index[9]["state_sha256"]
    last = by_index[19]
    assert last["alpha_deg"] == 135 and last["serial_readback_kind"] == "fresh_native_state_readback"
    assert last["serial_coefficient_source_run_id"] == last["serial_readback_source_run_id"] == child
    assert last["state_sha256"] == "f7c904478cff8019050b1497831fbd8a70537891d9214bf7f9ff3e12cf2b9286"
    bundles = [provenance.read_seal(p.parent, json.loads((p.parent/"run.json").read_text()), set()) for p in paths]
    original, updated = bundles
    assert "parent_segment_sha256" not in updated["seal"]
    assert provenance.verify_parent_binding(updated, original)
    corrupted = dict(original, seal_sha="0"*64)
    assert not provenance.verify_parent_binding(updated, corrupted)
    return dict(parent_run_id=parent, child_run_id=child, unchanged_prefix=10, new_strict_aliases=9,
                fresh_weak_boundary_at_135=1, terminal_state_sha256=last["state_sha256"],
                child_segment_sha256=updated["seal_sha"], parent_segment_sha256=original["seal_sha"],
                mismatched_parent_digest_rejected=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--same-source-h080", action="store_true", help="Also check the sealed 135-degree same-source successor")
    args = parser.parse_args()
    parents = [canonical(c,"P-F24-L"+mesh,run) for c,a,b in FIRST for mesh,run in (("12x16",a),("24x32",b))]
    children = [canonical("H150-h060","P-F24-L12x16","47008393513"),canonical("H150-h060","P-F24-L24x32","47014025382")]
    original,original_refs = collect.load_runs(parents,"polar_caps","native_predecessor")
    all_rows,refs = collect.load_runs(parents+children,"polar_caps","native_predecessor")
    child_only,_ = collect.load_runs(children,"polar_caps","native_predecessor")
    assert len(original)==99 and len(all_rows)==119 and len(child_only)==36
    assert sum(bool(r["serial_natural_origin_reference"]) for r in original)==12
    assert sum(bool(r["serial_natural_origin_reference"]) for r in all_rows)==12
    assert len(refs)==len(original_refs)==12
    witness = ROOT/"results/amplitude_c813950b/native_h060_sealed_through_120deg/steps.csv"
    with witness.open() as csvfile:
        data = {(r["level"],float(r["alpha_deg"])):r for r in csv.DictReader(csvfile)}
    totals = dict(immutable_prefix=0,retained_coefficient_and_new_angle=0,native_H_reassemblies=0,cached_native_H=0)
    for r in child_only:
        o = data[(r["level"],r["alpha_deg"])]
        assert r["state_sha256"]==o["state_sha256"] and r["serial_entry_sha256"]==o["entry_sha256"]
        assert r["serial_coefficient_source_run_id"]==o["state_source_run_id"]
        assert r["serial_coefficient_source_commit"]==o["state_source_commit"]
        assert r["serial_readback_source_run_id"]==o["readback_source_run_id"]
        assert r["serial_readback_source_commit"]==o["readback_source_commit"]
        assert r["serial_entry_source_run_id"]==o["entry_written_by_run_id"]
        assert r["serial_entry_source_commit"]==o["entry_source_commit"]
        assert r["serial_document_run_id"]==str(r["run_id"]) and r["serial_document_run_id"]!=r["serial_host_run_id"]
        assert r["serial_raw_native_state_source_commit"]==r["native_state_source_commit"]
        assert refs[r["receipt_id"]]["run_manifest_sha256"]
        for k in ("C_mm","U_J","Um_J","Ub_J","torque_Nmm"):
            assert float(o[k])==r[k]
        if r["serial_journal_index"]<8:
            assert r["serial_readback_source_run_id"]==r["serial_document_run_id"]
            totals["immutable_prefix"] += 1
        else:
            assert r["serial_coefficient_source_run_id"]==r["serial_document_run_id"]
            assert r["serial_readback_source_run_id"]==r["serial_tangent_source_run_id"]==r["serial_host_run_id"]
            assert r["serial_raw_native_state_source_commit"]!=r["serial_coefficient_source_commit"]
            totals["retained_coefficient_and_new_angle"] += 1
            totals["native_H_reassemblies"] += r["serial_tangent_source_kind"]=="same_field_native_reassembly"
            totals["cached_native_H"] += r["serial_tangent_source_kind"]=="same_field_native_tangent_cache"
    assert totals==dict(immutable_prefix=16,retained_coefficient_and_new_angle=20,native_H_reassemblies=2,cached_native_H=18)
    test_fork_selection()
    result = dict(status="passed",parents=len(parents),successors=len(children),first_rows=len(original),
        unique_accepted_per_selected_trajectory_total=len(all_rows),H150_h060_sealed_rows=len(child_only),
        verified_natural_origins=12,fork_selection_rejections_and_successes=4,provenance_checks=totals,
        collector_sha256=collect.digest(collect.__file__),selector_sha256=collect.digest(provenance.__file__),
        witness_sha256=hashlib.sha256(witness.read_bytes()).hexdigest(),new_equilibria=0,coefficient_arrays_read=0)
    if args.same_source_h080:
        result["same_source_H150_h080"] = check_same_source_h080()
    out = json.dumps(result,indent=2,allow_nan=False)+"\n"
    if args.output:
        args.output.write_text(out)
    else:
        print(out,end="")


if __name__ == "__main__":
    main()
