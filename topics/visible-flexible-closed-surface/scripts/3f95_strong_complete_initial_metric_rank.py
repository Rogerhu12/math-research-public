"""Certify that the actual full h24 initial first fundamental form is positive on its entire bridge."""
import argparse
import copy
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
from mpmath import iv


HERE=Path(__file__).resolve().parent


def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T=load("3f95_strong_initial_metric_time_harmonics")
C=load("3f95_strong_99958_correlated_gram")
I=C.I
ARM="3f95_strong_reduced_rigid_arms.cjs"
EXPECTED="f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39"


def cross(a,b):
    return [I.sub(I.mult(a[(j+1)%3],b[(j+2)%3]),I.mult(a[(j+2)%3],b[(j+1)%3])) for j in range(3)]


def arm_model():
    source=HERE/"2ecf-r327-material-curvature-two-arms.cjs"
    if T.sha(source)!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd":
        raise ValueError("The original R327 two-arm source differs")
    entry="if(typeof require==='function' && require.main===module){"
    old="const specs=[[1.45,true,1.15],[1.45,true,1.05]];"
    new="const specs=[[1.45,true,.86],[1.45,true,.76]];"
    text=source.read_text()
    if text.count(entry)!=1 or text.count(old)!=1:
        raise ValueError("Unexpected original two-arm source")
    formula=text.split(entry)[0].replace(old,new)
    h=hashlib.sha256(formula.encode()).hexdigest()
    if h!="ef25962a20ad1049ba30d6e08602152df3f3689cb4565f22e3653be0965beb56":
        raise ValueError("The shortened R327 material model differs")
    return h


def body(inp):
    fields={k:v for k,v in inp.identity.items() if k in ("collar","port","frozen","seed","native_grid","native_coeff","native_certificate")}
    if len(fields)!=7:
        raise ValueError("The initial metric requires the complete seven actual input files")
    arm=arm_model()
    return dict(definition="first fundamental form of the complete actual material position at its registered initial phase",
        surface="R327 height .350 two circular shoulders; mirrored upper and lower actual quartic + h24 + physical filled R329 disks",
        arms={"material_model_sha256":arm,"wrapper_sha256":T.sha(HERE/ARM),"root_straight":[.24,.24],"bend_angle":[1.45,1.45],
              "terminal_straight":[.86,.76],"law":"short","held":"entire upper rigid arm"},
        initial_phase_binary64=T.ETA0.hex(),phase_paths=[T.ETA0.hex(),float(0).hex()],mark="identity on h24, material angle u and true u-eta",
        both_bridge_charts="s=1.23*t; t=0 quartic end, t=1 true raised M15 rim; lower by its registered reflection",
        cap_radius="27/40",cap_height="31/20",bridge_initial_metric=inp.identity["bridge_initial_metric_sha256"],
        actual_files=fields)


def main(o):
    if o.spans<128 or o.angles<64 or not np.isfinite(o.floor) or o.floor<0:
        raise ValueError("Insufficient starting cover")
    data=T.Actual(None,o.prefix)
    d=body(data)
    F=data.F
    if F.active or F.records or not F.mark_identical or F.seed[:3]!=(1.23,24,11):
        raise ValueError("The requested initial position is the actual complete unmarked h24 seed")
    # Evaluate the printed Hermite endpoint with the same interval error allowance
    # that the correlated consumer uses to reach the exact R330 native disk trace.
    info=json.loads(o.prefix.read_text())
    port=json.loads(Path(info["port"]["path"]).read_text())
    cert=Path(info["native_certificate"]["path"])
    actual_cert=Path(info["native_grid"]["path"]).parent/"r332-r330-candidate-proof.json"
    if cert.resolve()!=actual_cert.resolve() or T.sha(cert)!=data.identity["native_certificate"]:
        raise ValueError("The registered seven-file receipt and native disk use different certificates")
    disk=json.loads(cert.read_text())
    if (not disk["Gram_certified_less_than_2e_9"] or disk["rational_R_mouth"]!="27/20" or
            np.max(np.asarray(disk["true_minus_printed_mouth_upper"],dtype=float))>=1e-14):
        raise ValueError("No matching uniformly directed exact right cuff repair")
    ends=copy.copy(F.real_ends)
    printed=np.asarray(port["cylindricalRadialPVA"]).copy()
    printed[0,2,0]+=1.55-port["correctedAxisHeight"]
    ends.rc=np.stack([printed[:,axis,k//3] for axis,k in ends.rm],axis=1)
    _,dc=ends.incoming_modes(80)
    d["incoming_80_binary_sha256"]=hashlib.sha256(np.ascontiguousarray(dc,dtype="<f8").tobytes()).hexdigest()
    d["literal_true_rc_binary_sha256"]=hashlib.sha256(np.ascontiguousarray(F.real_ends.rc,dtype="<f8").tobytes()).hexdigest()
    d["source_sha256"]={k:T.sha(HERE/k) for k in ("3f95_strong_streamed_inlet.py","3f95_strong_replay_raised.py",
        "3f95_strong_raised_bridge.py","2ecf-r262-material-curvature-k617-cut.py","3f95_r338_closed_meshes.py",
        "3f95_r329_m15_port_replay.py","3f95_short_curvature_bridge.py")}
    model=NS(L=F.L,ends=ends,frozen=F.seed,core=(None,None,None))
    o.work.mkdir(parents=True,exist_ok=True)
    table=C.framefile(o.work,o.angles)
    angular=C.raw.angular.AngularFrame(model,o.angles,json.loads(table.read_text()))
    phys=C.raw.Physical(model,angular,{Q(0),Q(1),Q(.095)},False)
    half=I.iv_pair(iv.pi/(6*o.angles))[1]
    pieces=sorted(set(phys.ends)|{Q(i,o.spans) for i in range(o.spans+1)})
    todo=list(zip(pieces,pieces[1:]))
    minimum=float("inf")
    maximum=0.
    lower_area2=float("inf")
    accepted=0
    history=[]
    for depth in range(o.depth+1):
        following=[]
        passed=0
        for left,right in todo:
            jets=phys.jets(left,right,half,((1,0),(0,1)))
            v,u=([C.raw.angular.widen(z,3e-12) for z in jets[k]] for k in ((1,0),(0,1)))
            area2=I.normsq(cross(v,u))
            trace=I.add(I.normsq(v),I.normsq(u))
            lo=float(np.min(I.lo(np.maximum(0,area2[0])/trace[1])))
            hi=float(np.max(trace[1]))
            if not np.isfinite(lo+hi) or hi<=0:
                raise ArithmeticError("Invalid outward metric bounds")
            if lo>o.floor:
                passed+=1
                minimum=min(minimum,lo)
                maximum=max(maximum,hi)
                lower_area2=min(lower_area2,float(np.min(area2[0])))
            else:
                m=(left+right)/2
                following.extend(((left,m),(m,right)))
        history.append(dict(level=depth,radial=len(todo),passed=passed,unresolved=len(following)//2))
        accepted+=passed
        todo=following
        if not todo:break
    if todo or sum(Q(a["passed"],2**a["level"]) for a in history)!=len(pieces)-1:
        raise ArithmeticError(("The complete closed-cylinder rank cover is unresolved",history))
    result=dict(stage="actual-h24-entire-initial-metric-positive-definite",initial_metric=T.identifier(d),
        bridge_metric=d["bridge_initial_metric"],matches_f7=d["bridge_initial_metric"]==EXPECTED,
        metric_definition=d,half_sector=o.angles,angular_leakage="complete native 3073 coefficients, all sectors included",
        actual_pieces=len(phys.rows),initial_radial=len(pieces)-1,cover=history,accepted_radial=accepted,
        final_half_sector_cells=accepted*o.angles,lower_metric_eigenvalue=minimum,upper_metric_eigenvalue=maximum,
        lower_area_squared=lower_area2,position_frame_sha256=T.sha(table),consumer=T.sha(__file__),
        directed_sources={k:T.sha(HERE/k) for k in ("3f95_strong_99958_correlated_jets.py",
            "3f95_strong_99958_correlated_frame.py","3f95_strong_99958_directed_meridian.py",
            "3f95_strong_outer_bridge_geometry.py","3f95_strong_finite_collar_geometry.py")})
    (o.work/"complete-initial-metric.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    T.emit(**result)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--fixture",action="store_true")
    ap.add_argument("--prefix",type=Path)
    ap.add_argument("--work",type=Path)
    ap.add_argument("--spans",type=int,default=512)
    ap.add_argument("--angles",type=int,default=256)
    ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--floor",type=float,default=.005)
    o=ap.parse_args()
    if o.fixture:
        v=[I.pt(z) for z in (1.,0.,1.)]
        u=[I.pt(z) for z in (0.,2.,1.)]
        a=I.normsq(cross(v,u));b=I.add(I.normsq(v),I.normsq(u))
        if not a[0]>8.99 or not b[1]<7.01:raise ArithmeticError("The directed rank fixture failed")
        T.emit("two-arms-model-and-directed-rank-fixture",model=arm_model(),wrapper=T.sha(HERE/ARM),area=a[0],trace=b[1])
    elif o.prefix and o.work:
        main(o)
    else:
        ap.error("Supply --fixture or both --prefix and --work")
