#!/usr/bin/env python3
"""Screen actual low-scale R21 segments against complete gentle donor cuts, then solve."""
import argparse
import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent


def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


native=load("3f95_short_arc_native_homotopy")
arc,design=native.arc,native.design
KEYS=native.KEYS


def jetrank(left,right,scale,height_bounds):
    # Scale a true physical (a,b)-jet by lambda^(1-a). Optimize the sole
    # translational parameter exactly on the sampled position trace.
    other=right*scale**(1-np.arange(3))[:,None,None,None]
    height=float(np.clip((left[0,0,:,2]-other[0,0,:,2]).mean(),*height_bounds))
    other[0,0,:,2]+=height
    delta=left-other
    weights={(0,0):1.,(1,0):.26,(0,1):.35,(2,0):.047,(1,1):.064,(0,2):.040}
    terms={f"{a}{b}":float(np.sqrt(np.mean(np.sum(delta[a,b]**2,axis=-1)))) for a,b in KEYS}
    score=float(np.sqrt(sum((weights[a,b]*terms[f"{a}{b}"])**2 for a,b in KEYS)))
    return score,height,terms


def candidate_pairs(family,cap,upper_scale,source_count,entrance_count,keep,length_range=None):
    s0_values=np.linspace(family.lo,family.end,source_count)
    scales=np.unique(np.linspace(cap["lambda"][0],min(upper_scale,cap["lambda"][1]),5))
    if upper_scale<cap["lambda"][0]:
        raise ValueError("Requested scale lies below the certified cap box")
    ends=cap["cut_by_restriction"] if hasattr(family.original.raw.src,"common_cut_target") else cap["cut_interval"]
    # Keep the historical sampling when no extended physical window was requested.
    first_length,last_length=(.25,.74) if length_range is None else length_range
    starts=np.linspace(max(.15,ends[0]-last_length/scales[0]),ends[1]-first_length/scales[-1],entrance_count)
    u=(np.arange(65)+.5)*np.pi/(3*65)
    pools={}
    for phase in (0,1):
        ports=[family.at(float(x),phase) for x in s0_values]
        left=[port.left(u) for port in ports]
        for begin in starts:
            raw=ports[0].right(float(begin),1.,0.,u)
            for scale_id,scale in enumerate(scales):
                for j,s0 in enumerate(s0_values):
                    score,height,terms=jetrank(left[j],raw,float(scale),cap["height"])
                    item=dict(source_cut=float(s0),begin=float(begin),scale=float(scale),
                              height=height,phase=phase,jet_rms=terms,jet_score=score)
                    pools.setdefault((phase,scale_id),[]).append(item)
    cases=[]
    for pool in pools.values():
        selected=[]
        for item in sorted(pool,key=lambda v:v["jet_score"]):
            if all(abs(item["begin"]-r["begin"])>.08 or
                   abs(item["source_cut"]-r["source_cut"])>.055 for r in selected):
                selected.append(item)
            if len(selected)==keep:break
        cases.extend(selected)
    return cases,ends


def geometry_gate(z):
    return z["k"]<8.55 and z["support"]>.118 and z["norm"]<1.8795 and z["mixed"]<3.759 and z["area"]>.015 and z["zmin"]>.463


def observe_family(family,item,end_limits,L,t,u,train_ids,validation_ids):
    s0,sc,h,phase=item["source_cut"],item["scale"],item["height"],item["phase"]
    end=item["begin"]+L/sc
    if not end_limits[0]<=end<=end_limits[1]:return None
    d=(end,sc,h,L)
    ports=family.at(s0,phase)
    strip=native.NativeSegment(ports,d)
    levels={}
    for sigma in (.125,.5,1.):
        model=design.Field(strip.at(sigma),d,t,u,4,2,False)
        # Exact coordinates in the field's evaluator. The train angle means
        # define a finite comparison target only for this seed and sigma.
        V,U=[v.reshape(model.shape+(3,)) for v in model.jets(None,((1,0),(0,1)))]
        g=np.stack([np.sum(a[:,train_ids]**2,axis=2).mean(axis=1) for a in (V,U)],axis=1)
        limited=copy.copy(model);limited.u=u[validation_ids]
        limited.shape=(len(t),len(validation_ids))
        limited.base={k:v.reshape(len(t),len(u),3)[:,validation_ids].reshape(-1,3)
                      for k,v in model.base.items()}
        row=design.observe(limited,None,g,dict(L=L))
        if not all(np.isfinite(row[k]) for k in ("gram","k","area","support","norm","mixed","zmin")):
            return None
        levels[str(sigma)]=row
    def loss(z):
        return (z["gram"]+.12*max(0,z["k"]-8.45)+4*max(0,.118-z["support"])
                +4*max(0,z["norm"]-1.8795)+4*max(0,z["mixed"]-3.759)
                +4*max(0,.463-z["zmin"])+4*max(0,.015-z["area"]))
    score=sum(w*loss(z) for w,z in zip((.45,.35,.20),levels.values()))
    return dict(**item,physical=d,levels=levels,screen_loss=score,
                first_gate=geometry_gate(levels["0.125"]),half_gate=geometry_gate(levels["0.5"]))


def grids(fine):
    n,m=(103,109) if fine else (25,29)
    first=(np.arange(n)+.5)*np.pi/(3*n)
    second=np.r_[0,(np.arange(m)+.319)*np.pi/(3*m),np.pi/3]
    u,i=np.unique(np.r_[first,second],return_inverse=True)
    t=np.unique(np.r_[0,1,(np.arange(43 if fine else 11)+.619)/(43 if fine else 11)])
    return t,u,i[:n],i[n:]


def order(v):
    return (not v["first_gate"],v["screen_loss"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","early","cap-box","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--endpoint-report",type=Path);p.add_argument("--endpoint-cache",type=Path)
    p.add_argument("--parent-report",type=Path);p.add_argument("--parent-cache",type=Path)
    p.add_argument("--length-range",nargs=2,type=float,metavar=("MIN","MAX"),
                   help="Screen every admissible native interval in this physical length window")
    p.add_argument("--max-scale",type=float,default=.90)
    p.add_argument("--source-count",type=int,default=11)
    p.add_argument("--entrance-count",type=int,default=33)
    p.add_argument("--keep-per-scale",type=int,default=2)
    p.add_argument("--fine-candidates",type=int,default=8)
    p.add_argument("--solve",type=int,default=0,help="Try this many independent actual native homotopies")
    p.add_argument("--nested-design",action="store_true",help="Use nested physical spaces with future geometry coverage in each true continuation")
    p.add_argument("--exclude-physical",type=float,nargs=4,action="append",default=[],metavar=("CUT","SCALE","HEIGHT","LENGTH"),
                   help="Skip a previously tested physical placement to within 1e-8 in every scalar")
    p.add_argument("--all-selected",action="store_true",help="Finish all selected starts even after a feasible completion")
    p.add_argument("--homotopy-steps",type=int,default=14);p.add_argument("--design-steps",type=int,default=28)
    p.add_argument("--fixed-steps",type=int,default=30);p.add_argument("--peak-steps",type=int,default=18)
    a=p.parse_args()
    if (min(a.source_count,a.entrance_count)<3 or min(a.fine_candidates,a.keep_per_scale)<1 or a.solve<0
            or bool(a.endpoint_cache)!=bool(a.endpoint_report)):
        raise ValueError("Invalid physical screen limits")
    if a.length_range is not None and not (0<a.length_range[0]<a.length_range[1]):
        raise ValueError("Invalid physical length window")
    a.out.mkdir(parents=True,exist_ok=False)
    box,_=native.receiver.cap_budget(a.cap_box,a.early)
    family=native.inc.IncomingCuts(a.manifest,a.data)
    if a.endpoint_cache:
        native.receiver.install(family.original,a.data,a.endpoint_report,a.endpoint_cache,a.parent_cache,a.parent_report)
    cases,ends=candidate_pairs(family,box,a.max_scale,a.source_count,a.entrance_count,a.keep_per_scale,a.length_range)
    low_L,high_L=(.22,.78) if a.length_range is None else a.length_range
    native_lengths=[.28,.38,.50,.62,.75]
    if a.length_range is not None:
        native_lengths.extend([.78,.84,.90,.98,1.06])
    coarse=[]
    for item in cases:
        # Include endpoints of the true admissible length interval; do not
        # accidentally discard the best jet alignment at a material box face.
        low=max(low_L,item["scale"]*(ends[0]-item["begin"]))
        high=min(high_L,item["scale"]*(ends[1]-item["begin"]))
        if low>high:continue
        # Distinct grid choices can clip onto an endpoint to roundoff.
        # Retain one actual physical start per native length, including both
        # genuine ends even if the quotient puts a computed endpoint one ulp out.
        options=np.sort(np.clip(np.r_[low+1e-13,native_lengths,high-1e-13],low,high))
        options=[v for v in options if ends[0]<=item["begin"]+v/item["scale"]<=ends[1]]
        lengths=[v for i,v in enumerate(options) if i==0 or v-options[i-1]>1e-9]
        for L in lengths:
            row=observe_family(family,item,ends,float(L),*grids(False))
            if row is not None and not any(np.max(np.abs(np.subtract(row["physical"],old)))<=1e-8
                                           for old in a.exclude_physical):
                coarse.append(row)
    if not coarse:raise ArithmeticError("No admissible true source/receiver alignment")
    # Reserve one genuinely lowest-scale representative in the fine set.
    best=sorted(coarse,key=order)
    low=sorted((r for r in coarse if r["scale"]<=box["lambda"][0]+1e-10),key=order)
    fine_inputs=[]
    for r in low[:1]+best:
        if any(np.max(np.abs(np.subtract(q["physical"],r["physical"])))<=1e-9
               and abs(q["source_cut"]-r["source_cut"])<=1e-9
               and q["phase"]==r["phase"] for q in fine_inputs):continue
        fine_inputs.append(r)
        if len(fine_inputs)>=a.fine_candidates:break
    fine=[]
    for r in fine_inputs:
        item={k:r[k] for k in ("source_cut","begin","scale","height","phase","jet_rms","jet_score")}
        q=observe_family(family,item,ends,r["physical"][-1],*grids(True))
        if q is not None:fine.append(q)
    fine.sort(key=order)
    if not fine:raise ArithmeticError("No finite independent inlet observation")
    report=dict(excluded_previous_physical=a.exclude_physical,nested_design=a.nested_design,schema="real-gentle-to-low-R21-native-five-physical-screen-v1",
        source_sha=arc.hashfile(Path(__file__)),donor_sha=family.original.payload_sha,
        cap_sha=arc.hashfile(a.cap_box),native_sha=arc.hashfile(HERE/"3f95_short_arc_native_homotopy.py"),
        original_data_sha=arc.hashfile(a.data),endpoint_sha=arc.hashfile(a.endpoint_cache) if a.endpoint_cache else None,
        length_window=[low_L,high_L],low_scale=box["lambda"][0],coarse_cases=len(coarse),independent=fine)
    (a.out/"physical-screen.json").write_text(json.dumps(report,allow_nan=False)+"\n")
    for r in fine:
        print(json.dumps(dict(stage="physical_low_scale_seed",d=r["physical"],s0=r["source_cut"],
             rotation=r["phase"],loss=r["screen_loss"],k125=r["levels"]["0.125"]["k"],
             g125=r["levels"]["0.125"]["gram"],k1=r["levels"]["1.0"]["k"],
             g1=r["levels"]["1.0"]["gram"],first_gate=r["first_gate"])),flush=True)
    finished=0
    for j,r in enumerate(fine[:a.solve]):
        cmd=[sys.executable,"-u",str(HERE/"3f95_short_arc_native_homotopy.py"),"--physical",
             ",".join(map(repr,r["physical"])),"--incoming-cut",str(r["source_cut"]),
             "--rotation",str(r["phase"]),"--out",str(a.out/f"native-{j:02}")]
        if a.nested_design:cmd.append("--nested-design")
        for k in ("manifest","data","early","cap_box","endpoint_report","endpoint_cache","parent_cache","parent_report",
                  "homotopy_steps","design_steps","fixed_steps","peak_steps"):
            value=getattr(a,k)
            if value is not None:cmd.extend(["--"+k.replace("_","-"),str(value)])
        result=subprocess.run(cmd,check=False)
        print(json.dumps(dict(stage="physical_native_exit",index=j,d=r["physical"],code=result.returncode)),flush=True)
        if result.returncode==0:
            finished+=1
            if not a.all_selected:return
    if a.solve and not finished:raise ArithmeticError("All requested physical continuation starts failed")


if __name__=="__main__":
    main()
