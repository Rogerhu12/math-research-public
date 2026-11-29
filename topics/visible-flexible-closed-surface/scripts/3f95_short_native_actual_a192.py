#!/usr/bin/env python3
"""Rebuild one real nested native branch from its archived source and refine its actual frozen metric."""
import argparse
import gc
import hashlib
import io
import importlib.util
import json
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np

HERE=Path(__file__).resolve().parent
HIST=dict(native="25897c093c99305386d67e0389a4cd42f1650b5d27e1f6088838714f07229356",
          donor="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90",
          target="053a8fa098ac2de8830b193ceda25038ea20ae080cd9c80c491001f711bee00e",
          packet="579fb44059800665a7a2e5d0e0ffb233fb9abca3823c9874ab8cb2e8a882a07a",
          common="084c6a919512b90044c00adc712612cc3873fe3f288c248fe11c896c60ad8470",
          field="146670859e8e6610e26a954aa5fefd811e01860280ca10c57a5afb9ddd04af37",
          coefficient="359125040fe2990083e7a4f3e60c1e280ea8e64cdc90686a354a7dd33e393e87")
D=(1.8384999999999998,.8,.16288965514498227,.9)
CUT=.7292000000000001
OLD_HOT=(.04639175257731959,.06357388316151202,.17353951890034364)


def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda:f.read(1<<20),b""):
            h.update(data)
    return h.hexdigest()


def high_sites(hot,stage,x):
    out=set()
    for field,g in ((stage.train,stage.fixed[0]),(stage.common,stage.fixed[1])):
        v,u=[a.reshape(*field.shape,3) for a in field.jets(x,((1,0),(0,1)))]
        mean,delta,off=hot.components(v,u,g)
        norm=np.hypot(delta,off)
        for branch in (mean-norm,mean+norm):
            i,_=np.unravel_index(np.argmax(np.abs(branch)),branch.shape)
            out.add(float(field.t[i]))
    return out


def dense(proj,hot,stage,x,t,g,n):
    ports=stage.ports
    u=2*np.pi*np.arange(n)/(3*n)
    all_v=np.empty((len(t),n,3));all_u=np.empty_like(all_v)
    caches=[getattr(ports,k,None) for k in ("_full_lift","_full_left","left_fields","left_tables","native_tables")]
    caches.append(ports.family.tables)
    keep=[set(c) if isinstance(c,dict) else set() for c in caches]
    for a in range(0,n,64):
        b=min(n,a+64)
        model=proj.design.Field(ports,proj.D,t,u[a:b],*stage.space)
        v,w=[val.reshape(*model.shape,3) for val in model.jets(x,((1,0),(0,1)))]
        all_v[:,a:b]=v;all_u[:,a:b]=w
        for c,old in zip(caches,keep):
            if isinstance(c,dict):
                for key in set(c)-old:del c[key]
    mean,dev,off=hot.components(all_v,all_u,g)
    peaks=[]
    for i,t0 in enumerate(t):
        rays=[hot.peak_groups(mean[i],dev[i],off[i],branch,stage.space[1]) for branch in (0,1)]
        worst=max(rays,key=lambda z:z["peak"])
        peaks.append(dict(t=float(t0),peak=worst["peak"],u=worst["u"],branch=worst["branch"],
                          signed_bands=worst["bands"]))
    return peaks


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("historical-scripts","manifest","data","early","cap-box","out"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--wide",type=Path,help="Actual source of parent_wide_sha, default next to --cap-box as wide-box.json")
    p.add_argument("--allow-new-target",action="store_true")
    p.add_argument("--steps",type=int,default=20)
    p.add_argument("--peak-steps",type=int,default=12)
    p.add_argument("--top",type=int,default=3)
    p.add_argument("--angles",type=int,default=16384)
    p.add_argument("--exchange-rounds",type=int,default=0)
    p.add_argument("--exchange-steps",type=int,default=12)
    o=p.parse_args()
    if o.exchange_rounds<0 or o.exchange_steps<1:raise ValueError("Invalid physical peak exchange budgets")
    if min(o.steps,o.peak_steps,o.top)<1 or o.angles<16384 or o.angles&(o.angles-1):
        raise ValueError("Positive genuine solves and a power-of-two dense angular grid are required")
    fp=o.historical_scripts/"3f95_short_arc_native_homotopy.py"
    if sha(fp)!=HIST["native"]:
        raise ValueError("The actual 800de nested native driver must be read unchanged")
    if sha(o.data)!="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0":
        raise ValueError("The original physical R21 receiver prefix changed")
    cap_history=HERE.parent/"notes"/"2026-11-29-3f95-short-actual-nested-a-cap-receipt.json"
    old_cap_sha="24f867b020b23dfc2359c7f3a140e4ecec0fa996bb8e09a6ea7b588ddbe60893"
    if sha(cap_history)!=old_cap_sha:
        raise ValueError("The original literal 1400-byte A cap receipt changed")
    old_cap=json.loads(cap_history.read_bytes())
    current_cap=json.loads(o.cap_box.read_bytes())
    current_cap_sha=sha(o.cap_box)
    wide=o.wide or o.cap_box.parent/"wide-box.json"
    early_sha=sha(o.early)
    wide_raw=wide.read_bytes()
    if (current_cap["earlier_source_receipt"]!=early_sha or current_cap["parent_wide_sha"]!=sha(wide)
            or json.loads(wide_raw)["earlier_source_receipt"]!=early_sha
            or wide_raw.count(early_sha.encode())!=1):
        raise ArithmeticError("Current cap, wide proof, and actual early source fail their byte binding")
    previous_early=old_cap["earlier_source_receipt"]
    original_wide=wide_raw.replace(early_sha.encode(),previous_early.encode())
    if hashlib.sha256(original_wide).hexdigest()!=old_cap["parent_wide_sha"]:
        raise ArithmeticError("The parent wide proof differs beyond its actual early-receipt link")
    excluded={"earlier_source_receipt","parent_wide_sha"}
    if {k:v for k,v in old_cap.items() if k not in excluded}!={k:v for k,v in current_cap.items() if k not in excluded}:
        raise ArithmeticError("A mathematical bound, geometry, or source in the current cap changed")
    early_data=json.loads(o.early.read_bytes())
    replay_early=dict(early_data,seconds=4.172971698999959)
    early_hash_if_timing_only=hashlib.sha256((json.dumps(replay_early)+"\n").encode()).hexdigest()
    math_report=dict(current_cap_sha=current_cap_sha,original_cap_sha=old_cap_sha,current_wide=sha(wide),
                     original_wide_except_early_link_rebuilt=True,exact_cap_math_and_all_sources_equal=True,
                     current_early=early_sha,original_early=previous_early,
                     early_matches_after_only_original_timings=early_hash_if_timing_only==previous_early)
    native=load(fp)
    native.receiver.cap_budget(o.cap_box,o.early)
    o.out.mkdir(parents=True,exist_ok=False)
    baseline=o.out/"actual-96"
    captured={}
    original=native.module
    def load_observed(name):
        m=original(name)
        if name=="3f95_short_arc_frozen_spectral":
            refine=m.refine
            def track(proj,stage,x,steps,top):
                y,row=refine(proj,stage,x,steps,top)
                captured.update(proj=proj,stage=stage,x=y.copy(),row=row)
                return y,row
            m.refine=track
        return m
    native.module=load_observed
    os.environ["ASTRA_FIXED_FRAME_STEPS"]="6"
    os.environ["ASTRA_FIXED_STRETCH_LINE"]="1"
    # This read-only diagnostic follows the actual simultaneous old/new comparison.
    os.environ["ASTRA_FIXED_HOTSPOT_SPECTRUM"]="0"
    original_argv=sys.argv
    sys.argv=[str(fp),"--manifest",str(o.manifest),"--data",str(o.data),"--early",str(o.early),
              "--cap-box",str(o.cap_box),"--out",str(baseline),"--physical",",".join(map(repr,D)),
              "--incoming-cut",repr(CUT),"--rotation","1","--nested-design",
              "--homotopy-steps","14","--design-steps","28","--fixed-steps","30","--peak-steps","24","--top","3"]
    try:native.main()
    finally:sys.argv=original_argv
    if not captured:raise ArithmeticError("The real 96 frame did not return its selected field")
    proj,old,x,row=[captured[k] for k in ("proj","stage","x","row")]
    frozen=old.frozen;ports=old.ports
    if tuple(proj.D)!=D or ports.sigma!=1 or ports.payload_sha!=HIST["donor"] or tuple(old.space)!=(96,30):
        raise ArithmeticError("Physical donor, domain, or full continuation changed")
    target=proj.metric_id(ports,*frozen,"frozen")
    g=proj.design.target_frozen(ports,D,old.common.t,*frozen)
    if target!=row["target_sha"] or proj.design.arrsha(g)!=row["common_target_sha"]:
        raise ArithmeticError("Accepted physical field and its recovered frozen metric disagree")
    packet=baseline/"native-continuation-fixed.npz"
    with np.load(packet,allow_pickle=False) as z:
        stored={k:z[k].copy() for k in z.files}
        if str(z["cap_certificate"])!=current_cap_sha:
            raise ArithmeticError("The actual frozen NPZ does not bind the actual current cap receipt")
        if not (str(z["target_sha"])==target and np.array_equal(z["physical"],D)
                and np.array_equal(z["space"],frozen[0]) and np.array_equal(z["x"],frozen[1])
                and np.array_equal(z["t"],old.common.t) and np.array_equal(z["g"],g)):
            raise ArithmeticError("The saved literal metric coefficients/domain do not reproduce this stage")
    def archive_sha(arrays):
        handle=io.BytesIO()
        np.savez_compressed(handle,**arrays)
        return hashlib.sha256(handle.getvalue()).hexdigest()
    if archive_sha(stored)!=sha(packet):
        raise ArithmeticError("The raw current NPZ cannot be reproduced with its literal arrays and metadata")
    historical_metadata=dict(stored,cap_certificate=np.asarray(old_cap_sha,dtype=stored["cap_certificate"].dtype))
    comparable_packet=archive_sha(historical_metadata)
    math_report.update(actual_raw_packet=sha(packet),single_metadata_comparison_sha=comparable_packet,
                       original_packet=HIST["packet"],comparable_to_original_packet=comparable_packet==HIST["packet"])
    own=[f for f in baseline.rglob("step-%03d.npz"%row["step"]) if sha(f)==row["field_sha"]]
    if len(own)!=1:raise ArithmeticError(("The accepted physical field needs one actual archive",own))
    with np.load(own[0],allow_pickle=False) as z:
        if not np.array_equal(z["x"],x) or str(z["target_sha"])!=target:
            raise ArithmeticError("The returned 96 coefficients differ from the actual archived field")
    actual=dict(target=target,packet=sha(packet),common=proj.design.arrsha(g),field=sha(own[0]),
                coefficient=proj.design.arrsha(x))
    if actual["coefficient"]!=row["coefficient_sha"]:
        raise ArithmeticError("The recovered 96 coefficient identity changed")
    same={k:v==HIST[k] for k,v in actual.items()}
    physical_parent=(all(same[k] for k in ("target","common","field","coefficient")) and comparable_packet==HIST["packet"])
    if not physical_parent and not o.allow_new_target:
        raise ArithmeticError(("Historical byte comparison failed. Independent rebounds need explicit permission",actual,same))
    proj.emit("actual_native_96_parent",historical=same,actual=actual,field_file=str(own[0].relative_to(o.out)),
              cap_source_comparison=math_report,
              classification=("original_target_and_field" if physical_parent else
              "original_target_new_realization" if same["target"] and same["common"] else "newly_bound_target"),
              old_common=row["common"],old_training=row["training"])
    common=(old.common.t.copy(),old.common.u.copy())
    ports.family.tables.clear()
    gc.collect()
    os.environ["ASTRA_FIXED_FRAME_STEPS"]="0"
    nested=load(HERE/"3f95_short_arc_nested_level.py")
    messages={}
    emit=proj.emit
    def capture(event,**kw):
        if event=="same_g_three_grid_successor":messages.update(kw)
        emit(event,**kw)
    proj.emit=capture
    try:
        child=nested.continue_level(proj,ports,old.cap,old.space,x,common,frozen,o.out/"same-g-192",
                                    o.steps,o.peak_steps,o.top)
    finally:proj.emit=emit
    if child is None or not messages:
        raise ArithmeticError("No physical 192 field passed all three real geometric observers")
    y,child_row=child
    if (messages["target"]!=target or child_row["target_sha"]!=target or
            messages["common_target_sha"]!=actual["common"] or
            child_row["coefficient_sha"]!=proj.design.arrsha(y)):
        raise ArithmeticError("The nested physical successor changed its frozen metric or stored field")
    final=proj.Stage(ports,old.cap,(192,42),o.out/"dense-192",common,frozen)
    hot=load(HERE/"3f95_short_arc_hotspot_spectrum.py")
    tail=load(HERE/"3f95_short_arc_hotspot_fourier_tail.py")
    t=np.asarray(sorted(set(OLD_HOT)|high_sites(hot,old,x)|high_sites(hot,final,y)))
    dense_g=proj.design.target_frozen(ports,D,t,*frozen)
    a,b=[dense(proj,hot,st,x0,t,dense_g,o.angles) for st,x0 in ((old,x),(final,y))]
    amax=max(z["peak"] for z in a);bmax=max(z["peak"] for z in b)
    rec=dict(target=target,common_target=actual["common"],same_literal_metric_at_latitudes=proj.design.arrsha(dense_g),
             physical=D,historical=same,cap_source_comparison=math_report,actual_parent=actual,actual_child=child_row,
             fixed_latitudes=t.tolist(),angles=o.angles,coarse=a,fine=b,
             old_dense=amax,new_dense=bmax,dense_decreased=bmax<amax,three_grid=messages,
             old_tail=tail.material_bounds(proj,old,x,t,o.angles),
             new_tail=tail.material_bounds(proj,final,y,t,o.angles),
             evaluation_and_fft_roundoff_enclosed=False)
    path=o.out/"actual-96-192-comparison.json"
    path.write_bytes(proj.canonical(rec)+b"\n")
    proj.emit("actual_native_192_comparison",target=target,parent=actual["field"],child=child_row["field_sha"],
              old_three=messages["ancestor_union_peak"],new_three=messages["union_peak"],old_dense=amax,new_dense=bmax,
              old_peak=max(a,key=lambda z:z["peak"]),new_peak=max(b,key=lambda z:z["peak"]),receipt=sha(path))
    if not messages["union_decreased"] or not bmax<amax:
        raise ArithmeticError("The actual 192 field did not improve both same-site comparisons")
    if o.exchange_rounds:
        exchange=load(HERE/"3f95_short_native_a192_peak_exchange.py")
        exchange.refine(proj,old,final,y,child_row,o.out/"actual-192-peak-exchange",
                        o.exchange_rounds,o.exchange_steps,o.top,o.allow_new_target)


if __name__=="__main__":
    main()
