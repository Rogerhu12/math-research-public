"""Certify the complete positive exterior of the original 128 columns after genuine per-column cuts.

First run all three stages of astra-fa7bea82-waist-restore-inputs.py. The only floating
quantity used to select a cut is verified anew by rational arithmetic before acceptance.
"""
import argparse
import gzip
import importlib.util
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def require(ok, why):
    if not ok:
        raise ValueError(why)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def up(x):
    scale = 1 << 140
    n = (x.numerator*scale*scale+x.denominator-1)//x.denominator
    v = isqrt(n)
    return F(v+(v*v<n),scale)


def radii(repo, work, restore):
    src = work/"source"
    parent = restore.manifest(repo, restore.PARENT, restore.PARENT_SHA)
    indices = parent["roles"]
    reader_path = indices["candidate_reader"]
    helper = load(src/(restore.TOP+"scripts/fourfold_codazzi_true_root_trial_inputs.py"), "ramp_inputs")
    reader, _ = helper.candidate_reader(np, (src/reader_path).read_bytes())
    base = reader(src/indices["base_index"])
    direction = reader(src/indices["direction_index"])
    # Keep every original cell endpoint. The partition helper only consumes the scalar-row intervals.
    rows = []
    index = json.loads((src/"original-row-parts-index.json").read_bytes())
    for part in index["parts"]:
        data = (src/part["file"]).read_bytes()
        require(restore.sha(data)==part["sha256"] and len(data)==part["bytes"], "whole original scalar rows")
        rows.extend({"interval":r["interval"]} for r in json.loads(gzip.decompress(data))["rows"])
    carrier = load(repo/(restore.TOP+"scripts/fourfold_codazzi_whole_selected_signed_source_carrier.py"),"ramp_partition")
    a,b = F("0.2383968742994"),F("0.2383968743003")
    conf = SimpleNamespace(ROOT=(a,b),CONTROL=(F(1,20),F(9,50)),NEGATIVE_CUT=b-F(1,200),
                           POSITIVE_CUT=F(1192029371497,5000000000000),OUTER=F(25,8))
    plan = carrier.partition(conf, rows, base, direction)
    require(restore.sha(restore.canonical([[i,t,str(l),str(r)] for i,t,l,r in plan])) ==
            "1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f", "exact whole R200 partition")
    pos = [x for x in plan if x[2]>=b]
    require(len(pos)==4655 and pos[-1][3]==F(25,8), "same original positive interval")
    return [pos[0][2]]+[x[3] for x in pos]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--work",type=Path,required=True)
    args=p.parse_args()
    work=args.work
    restore=load(Path(__file__).with_name("astra-fa7bea82-waist-restore-inputs.py"),"ramp_restore")
    rs=radii(args.repo,work,restore)
    graph=json.loads((work/"anchors/index.json").read_bytes())["positive_state_192"]
    selection=[None]*128
    costs=[None]*128
    m=np.r_[4*np.arange(1,193),0,4*np.arange(1,193)]
    for i in sorted(map(int, graph)):
        if not 32<=i<4655:
            continue
        data=(work/"anchors/positive_state_192"/(str(i)+".bin")).read_bytes()
        require(len(data)==385*128*8 and restore.sha(data)==graph[str(i)],"same complete signed R200 cut")
        matrix=np.frombuffer(data,dtype="<f8").reshape(385,128)
        ell=min(F(1,1024),F(25,8)-rs[i])
        d=1/float(ell)**.5
        s=(float(ell)/3)**.5
        proposal=208*((d+1100*s)*np.linalg.norm(matrix,axis=0)+172*s*np.linalg.norm(m[:,None]*matrix,axis=0))
        for j in range(128):
            target=F(8,10**7*(j+1))
            if selection[j] is not None or proposal[j]>float(target)*1.0001:
                continue
            col=[F(float(x)) for x in matrix[:,j]]
            H=up(sum(x*x for x in col))
            G=up(sum((int(k)*x)**2 for k,x in zip(m,col)))
            size=208*(up(1/ell)*H+up(ell/3)*(1100*H+172*G))
            if size<target:
                selection[j]=i
                costs[j]=size
    require(all(x is not None for x in selection),"every original physical input receives a true exterior")
    fees=[up(sum(x*x for x in costs[a:b])) for a,b in ((0,96),(96,128),(0,128))]
    result={"original_proposal_log_sha256":restore.GRAPH_SHA,
            "applied_granted_generator":[172,1100],"fixed_height_return":208,
            "selected_positive_cuts":selection,"exact_radii":[str(rs[i]) for i in selection],
            "per_column_upper":list(map(str,costs)),"group_upper":list(map(str,fees)),
            "omitted_original_column_cells":sum(4655-i for i in selection),
            "remaining_prefix_column_cells_after_R210":sum(i-32 for i in selection)}
    raw=restore.canonical(result)
    (work/"positive-ramp.json").write_bytes(raw)
    print("positive-ramp",len(raw),restore.sha(raw))
    print("bands",[(max(selection[a:b]),min(selection[a:b]),float(fees[k])) for k,(a,b) in enumerate(((0,96),(96,128),(0,128)))])
    print("radii",[(str(rs[i]),float(rs[i])) for i in (max(selection[:96]),max(selection[96:]))])
    print("column-cells",result["omitted_original_column_cells"],result["remaining_prefix_column_cells_after_R210"])


if __name__=="__main__":
    main()
