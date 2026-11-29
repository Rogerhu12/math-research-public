"""Read signed R836 derivatives and physical trust-region failures from a verified original archive."""
import argparse
import hashlib
import io
import json
import math
import os
from pathlib import Path
import time
import zipfile

import numpy as np


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def packed(item):
    return json.dumps(item, allow_nan=False, separators=(",", ":")).encode()


class Original:
    def __init__(self, archive):
        self.z = zipfile.ZipFile(archive)
        self.reads = {}
        raw = self.z.read("final.json")
        if digest(raw) != "195eb1a354e7d35e5fe156be598785c53bff7e0907751e207355b4b9814f7bc6":
            raise ValueError("different completed R836 endpoint")
        self.end = json.loads(raw)
        self.rows = {}
        self.units_sha = hashlib.sha256()
        with self.z.open("units.jsonl") as stream:
            for line in stream:
                self.units_sha.update(line)
                r = json.loads(line)
                if r["fingerprint"] != self.end["fingerprint"] or r["key"] in self.rows:
                    raise ValueError("changed or duplicate original unit")
                self.rows[r["key"]] = r["data"]
        if len(self.rows) != 14309 or self.end["accepted"] != 0:
            raise ValueError("incomplete R836 full native data")

    def arrays(self, key, fields, optional=()):
        spec = self.rows[key]
        raw = self.z.read(spec["name"])
        if spec["kind"] != "npz" or len(raw) != spec["bytes"] or digest(raw) != spec["sha256"]:
            raise ValueError("original data or ledger identity differs at " + key)
        self.reads[key] = spec
        with np.load(io.BytesIO(raw), allow_pickle=False) as archived:
            return {field: archived[field] for field in (*fields, *(s for s in optional if s in archived.files))}

    def one(self, key, field):
        return self.arrays(key,[field])[field]


def state_key(tag, x):
    return tag + "_state_" + digest(np.asarray(x, dtype="<f8").tobytes())


def projection(report, exact, derivative):
    error = exact - derivative
    i = int(np.argmax(abs(error)))
    report.update(l2_error=float(np.linalg.norm(error)), exact_l2=float(np.linalg.norm(exact)),
                  model_l2=float(np.linalg.norm(derivative)), peak=float(abs(error.flat[i])),
                  at_flat=i, signed_exact=float(exact.flat[i]), signed_model=float(derivative.flat[i]))
    return i


def blocks(r, phi, level):
    n = len(r) * len(phi)
    begin = 0
    for name in ("rr","radial_angular","angular_angular","darboux","laplacian_xy",
                 "negative_normal_trace","negative_normal_determinant",
                 "positive_normal_trace","positive_normal_determinant",
                 "outer_frame_normal","inner_frame_normal","soft_negative_form","soft_positive_form"):
        size = n * (2 if name == "laplacian_xy" else 1)
        yield name, slice(begin,begin+size), size//n
        begin += size
    for name, size in (("target_lengths", 16*(16*3+6) if level==1. else 0),
                       ("whole_shell_margins",12),("two_whole_cap_metric",2)):
        if size:
            yield name, slice(begin,begin+size), 0
            begin += size


def failure_reasons(a,b):
    reasons=[]
    if not b["rms_plus_shape"] < a["rms_plus_shape"]:
        reasons.append("merit")
    if b["curvature"] > max(100/3,a["curvature"])+1.e-8:
        reasons.append("curvature")
    if a["registered_entire_deep_physical_pass"] and not b["registered_entire_deep_physical_pass"]:
        reasons.append("deep")
    if a["shell_pass"] and not b["shell_pass"]:
        reasons.append("shell")
    for k in ("macro_margin","both_true_outer_cap_support_margin_estimate"):
        if a[k]>0 and b[k]<=0:
            reasons.append(k)
    if (b["radial_geodesic_is_target_row"] and a["true_pose_length_margin_estimate"]>=0
            and b["true_pose_length_margin_estimate"]<0):
        reasons.append("true_pose_length")
    return reasons


def original_trials(src, row, tag, x):
    initial = state_key(tag,x) + "_whole_physical_pair"
    trials=[]
    for key in src.rows:
        if key == initial or not key.startswith(tag+"_state_") or not key.endswith("_whole_physical_pair"):
            continue
        doc=src.arrays(key,["x","regular"],["reason","work","independent"])
        if not bool(doc["regular"]):
            reason = doc["reason"].tobytes().decode()
            trials.append(dict(key=key,regular=False,reason=reason))
            continue
        report=dict(key=key,regular=True)
        for name in ("work","independent"):
            a,b=row["initial"][name],json.loads(doc[name].tobytes())
            report[name]=dict(reasons=failure_reasons(a,b),merit=b["rms_plus_shape"],
                eta=b["eta"],curvature=b["curvature"],margin=b["true_pose_length_margin_estimate"],
                merit_change=b["rms_plus_shape"]-a["rms_plus_shape"],curvature_change=b["curvature"]-a["curvature"])
        trials.append(report)
    return trials


def inspect_check(src, station, tag, x, check_steps):
    root=state_key(tag,x)
    it=next(k[:-len("_full_spectrum")] for k in src.rows if k.startswith(tag+"_it0_")
            and k.endswith("_full_spectrum") and "_horizontal_" not in k)
    j=station["detail"]["direction"]
    d,pred=src.arrays(it+f"_complete_check_prediction_{j}",["d","pred"]).values()
    geometry=src.arrays(tag+"_same_material_transfer_work",["r","phi"])
    r,phi=geometry["r"],geometry["phi"]
    slices=list(blocks(r,phi,station["level"]))
    if slices[-1][1].stop!=len(pred):
        raise ValueError("actual historical full residual rows disagree with physical layout")
    coeff0=src.one(root+"_horizontal_position_and_raw_flux","coeff")
    dc=np.zeros_like(coeff0)
    for i,weight in enumerate(d):
        dc += weight*src.one(root+f"_full_horizontal_response_{i}","dc")
    by_eps=[]
    original={float(t[0]):t[1:] for t in station["detail"]["all_errors"]}
    for k,eps in enumerate(check_steps):
        if eps not in original:
            skipped=[]
            for sign in (-1,1):
                key=it+f"_check_{j}_{k}_side_{sign}"
                doc=src.arrays(key,["x","regular"],["reason"])
                if not np.array_equal(doc["x"],x+sign*eps*d):
                    raise ValueError("wrong original skipped side parameter")
                skipped.append(dict(key=key,regular=bool(doc["regular"]),
                    reason=doc.get("reason",np.empty(0,dtype=np.uint8)).tobytes().decode()))
            if all(v["regular"] for v in skipped):
                raise ValueError("original expected an unavailable direction side")
            by_eps.append(dict(eps=eps,skipped=skipped))
            continue
        ref_error,ref_size=original[eps]
        side=[]
        for sign in (-1,1):
            key=it+f"_check_{j}_{k}_side_{sign}"
            z=src.arrays(key,["rows","x","regular"])
            if not z["regular"] or not np.array_equal(z["x"],x+sign*eps*d):
                raise ValueError("signed trial does not represent this displacement")
            coeff=src.one(state_key(tag,z["x"])+"_horizontal_position_and_raw_flux","coeff")
            side.append((z["rows"],coeff))
        diff=(side[1][0]-side[0][0])/(2*eps)
        actual_dc=(side[1][1]-side[0][1])/(2*eps)
        trace=dict(eps=eps,original_error=ref_error,original_size=ref_size)
        recomputed=float(np.linalg.norm(diff-pred))
        if not math.isclose(recomputed,ref_error,rel_tol=2e-12,abs_tol=2e-18):
            raise ValueError("reread derivative norms disagree with the original accepted receipt")
        test={}
        projection(test,actual_dc,dc)
        test["at_coefficient_coordinate"]=list(map(int,np.unravel_index(test["at_flat"],dc.shape)))
        trace["horizontal_coefficients"]=test
        split={}
        for name,index,nc in slices:
            out={}
            loc=projection(out,diff[index],pred[index])
            if nc:
                t,axis=divmod(loc,nc)
                ir,ip=divmod(t,len(phi))
                out.update(r=float(r[ir]),phi=float(phi[ip]),component=axis)
            split[name]=out
        trace["block_errors"]=split
        by_eps.append(trace)
    return dict(verification="same original work rows, direction and both independently refitted horizontal fields",
                step_results=by_eps)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--complete-original-directory",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    if os.environ.get("GITHUB_ACTIONS")!="true" or os.environ.get("GITHUB_REPOSITORY","").lower()!="rogerhu12/math-research-public":
        raise RuntimeError("require the completed public science input")
    start=time.monotonic()
    verification=json.loads((a.complete_original_directory/"complete-r836-paid-native-provider.json").read_bytes())
    selection=a.complete_original_directory/"selected-original-arrays-receipt.json"
    chosen=json.loads(selection.read_bytes()) if selection.is_file() else None
    source_name="selected-native-arrays.zip" if chosen is not None else "original-complete.zip"
    src=Original(a.complete_original_directory/source_name)
    if (verification["source"]["artifact_id"]!=15296448044 or verification["new_units"]!=14309
            or verification["documents"]["units.jsonl"]["sha256"]!=src.units_sha.hexdigest()):
        raise ValueError("original index differs from verified administrative receipt")
    cfg=json.loads(Path("topics/visible-flex-new-mechanism/computations/r836-horizontal-dirichlet-and-whole-finite-position-20261129.json").read_bytes())
    reports=[]
    for row in src.end["actual"]["history"]:
        stage,level=row["stage"],float(row["level"])
        idx=0 if stage else (0.,.125,.375,.625,.875,1.).index(level)
        tag=f"r836_s{stage}_d{row['depth']}_l{idx}_{level.hex()}"
        x=np.zeros(row["height_dimension"])
        item=dict(stage=stage,level=level,status=row["status"])
        if row["status"]=="actual_complete_differential_not_verified":
            item["differential"]=inspect_check(src,row,tag,x,cfg["check_steps"])
        elif row["status"]=="all_real_steps_exhausted":
            item["trials"]=original_trials(src,row,tag,x)
        reports.append(item)
    result=dict(identity=src.end["fingerprint"],inherited_seconds=src.end["new_science_seconds"],
                retained_new_units=14309,accepted=0,source_receipts_read=src.reads,stages=reports,
                extra_field_evaluations=0,extra_factored_matrices=0,diagnostic_seconds=time.monotonic()-start)
    if chosen is not None:
        if (chosen["original_archive_sha256"]!=verification["source"]["artifact_sha256"]
                or chosen["original_etag"]!=verification["strong_etag"]
                or any(v["name"] not in chosen["original_array_members"] for v in src.reads.values())):
            raise ValueError("selected original range provenance mismatch")
        result["original_array_selection"]=chosen
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_bytes(packed(result))
    for sta in reports:
        if "differential" in sta:
            z=next(x for x in sta["differential"]["step_results"] if "block_errors" in x)
            lead=sorted(z["block_errors"].items(),key=lambda kv:-kv[1]["l2_error"])[:4]
            print("R836_ORIGINAL_ERROR_ROWS",sta["stage"],packed(lead).decode(),
                  "HORIZONTAL_RESPONSE",packed(z["horizontal_coefficients"]).decode(),flush=True)
        if "trials" in sta:
            tally={}
            for d in sta["trials"]:
                defects=("domain: "+d["reason"] if not d["regular"] else
                    repr((d["work"]["reasons"],d["independent"]["reasons"])))
                tally[defects]=tally.get(defects,0)+1
            print("R836_ORIGINAL_REJECTIONS",sta["level"],packed(tally).decode(),flush=True)
    print("R836_ORIGINAL_ERROR_ROWS_END",a.out.stat().st_size,digest(a.out.read_bytes()),result["diagnostic_seconds"])


if __name__=="__main__":main()
