"""Correct the returned 6.22%-larger original waist while reading every cap and shoulder row."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.linalg import null_space

action=sys.argv[1]
s,root=map(lambda x:Path(x).resolve(),sys.argv[2:4])
helper=Path(__file__).with_name("199e704e_construction_bf5e_ports.cjs").resolve()
sys.path.insert(0,str(s))
from fit_common_continuous_space import build
from fit_current_observations_old_response import restored, actual_shoulder, spatial_rhs

p=s/"parameters"
jrel=Path("keep-shared-shoulder/joint-full72-axis-return.json")
crel=Path("keep-shared-cap/joint-full72-axis-return-cap.json")
node=["node","--max-old-space-size=4900"]
raw=p/"keep-shared-cap/raw-100.json"
base=root/"direction/1"
shoulder=root/"shoulder/shoulder-1"
cap=root/"cap/cap-1"
out=root/"out";out.mkdir(exist_ok=True,parents=True)
read=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def run(*args):
    print(json.dumps({"program":[str(x) for x in args]}),flush=True)
    subprocess.run(list(map(str,args)),cwd=s,check=True)
def save(p,d):
    p.write_text(json.dumps(d,allow_nan=False,indent=2)+"\n")
def need(ok,msg):
    if not ok:
        raise ValueError(msg)
F="b85cdf8b9b08cddbad79980db5a05828d908072df4ae7c6c68eb189f4b9e4ebd"
C="f4ae585beee3f0079f5619308daad4b403acc807ebd8c2bdfd2035397aa00ca3"
curve="0cec7e65d4c726f0c5914b5dedebcfc6de874d01d3b07281d05e96db2e262596"
if action=="transfer":
    frac=sys.argv[4]
    run(*node,helper,"transfer",s,root/"direction"/frac/crel,root/"cap"/("cap-"+frac),out/("directed-"+frac+".json"))
elif action=="plan":
    need(sha(shoulder/"field.json")==F and sha(cap/"quintic.json")==C,"input body")
    run(*node,helper,"tangent",s,shoulder/"field.json",base/crel,out/"native.json")
    native=read(out/"native.json");cols=native["columns"]
    paid=root/"matrix";m=read(restored(paid,"common-model.json","65b7481a0cfafd5f13fed87e3c89cb1059ac4ae4a2ef215ea611233b0e8748ab"))
    entries={"cap":"cap/quintic-response.json","cap_space":"cap/spatial-response.json","shoulder":"shoulder/response/response.json","shoulder_space":"shoulder/response/cartesian-response.npz"}
    files={k:restored(paid,v,m["sources"][k]) for k,v in entries.items()}
    manifest=read(restored(paid,"shoulder/response/cartesian-response.json","75fb74d9f6efa7b53796bbe6bcf33f6f0da47c5de31a9fb169fd11cd1061c668"))
    space_cap=read(files["cap_space"])
    with np.load(files["shoulder_space"]) as f:
        space=dict(f)
    groups,units,polar=build(read(files["cap"]),space_cap,read(files["shoulder"]),space,manifest)
    j=read(shoulder/"direct-jets.json");cs=read(cap/"cartesian.json");ce=read(cap/"edge.json")
    need(j["field_sha256"]==F and cs["identity"]["field"]==C and cs["identity"]["canonical"]==j["curve"]==curve,"true spatial identity")
    rhs=spatial_rhs("shoulder",actual_shoulder(j),space["target"],False)
    for side in ["inner","outer"]:
        d=cs["sides"][side]
        rhs.update(spatial_rhs("cap_"+side,np.asarray(d["baseline"]).transpose(1,0,2),np.asarray(space_cap["sides"][side]["reference"]).transpose(1,0,2),True))
        dn=np.asarray(ce[side+"_slope_difference"]);weights=np.full(len(dn),2**-.5);weights[0]=1
        rhs["cap_"+side+"_dn"]=dn*weights
    names=m["mode_order"];order=[cols.index(n) for n in names]
    prior=np.r_[[.018,.004,.004,.004,.004,.00015],
                [(0.002 if n[0]=="z" else 0.00016)/(int(n[1:])/2)**3.5 for n in names]]
    factor=prior/np.r_[polar,units]
    rhs["shoulder_original_endpoint"]=np.asarray(native["base"])
    rhs["material_gap_change"]=np.zeros(1)
    native_H=np.pad(np.asarray(native["J"])[:,order]*prior[6:],((0,0),(6,0)))
    dgap=np.r_[np.zeros(6),np.asarray(native["gapJac"])[order]*prior[6:]]
    A=[];b=[]
    for key in ("M","N"):
        start=48+(key=="N")
        rhs["shoulder_cone_tail_"+key]=np.asarray(native["cone"]["base"][key])[start:]
    need(set(rhs)=={g["name"] for g in groups},"42 complete observations")
    for g in groups:
        name=g["name"]
        if name in ("material_gap_change","shoulder_original_endpoint"):
            continue
        M=g["matrix"]*factor;v=rhs[name]
        if "_cone_tail_" in name:
            key=name[-1];first=48+(key=="N")
            M=np.pad(np.asarray(native["cone"][key])[order,first:].T*prior[6:],((0,0),(6,0)))
        if "_jet" in name:
            idx=int(name.split("_jet")[1][0]);scale=[4e-5,4e-4,4e-4,.007,.007,.007][idx]
            if name.startswith("cap_inner_") and idx==3:scale=.01
        else:scale=3e-4
        A.append(M/scale);b.append(v/scale)
    A=np.vstack(A+[np.eye(134)*.35]);b=np.concatenate(b+[np.zeros(134)])
    # Preserve the actual enlarged waist exactly to first order. The free
    # equator enforces its first 48 zero M rows inside the original solve.
    Zg=null_space(dgap[None,:]);H=native_H[48:]@Zg;v=np.asarray(native["base"])[48:]
    rs=np.maximum(np.linalg.norm(H,axis=1),1e-15);U,sv,Vh=np.linalg.svd(H/rs[:,None],full_matrices=True)
    candidates=[]
    for tol in (1e-11,1e-9,1e-7,1e-5,1e-3):
        rank=int(np.sum(sv>sv[0]*tol));xp=Zg@(Vh[:rank].T@(-(U[:,:rank].T@(v/rs))/sv[:rank]))
        Z=Zg@Vh[rank:].T
        x=xp+Z@np.linalg.lstsq(A@Z,-(A@xp+b),rcond=1e-10)[0]
        step=min(1.,3/max(1e-12,abs(x).max()))
        predicted=np.max(abs(v+native_H[48:]@(step*x)))
        merit=np.linalg.norm(A@(step*x)+b)/np.sqrt(len(b))
        candidates.append(dict(rank=rank,tol=tol,step=step,endpoint=float(predicted),rms=float(merit),
            x=x,dG=float(dgap@(step*x)),score=float(predicted/.00025+.06*merit)))
    ix=min(range(len(candidates)),key=lambda i:candidates[i]["score"]);choice=candidates[ix];x=choice["step"]*choice["x"]
    need(abs(dgap@x)<1e-9 and np.isfinite(x).all(),"waist constraint")
    print(json.dumps({"stage":"returned_field_corrector","G":native["gap"],"current_endpoint":max(abs(v)),
        "singular_range":[sv[0],sv[-1]],"candidates":[{k:v for k,v in c.items() if k!="x"} for c in candidates],"chosen":ix}),flush=True)
    model={"raw":curve,"mode_order":names,"units":list(units),"candidates":[{"coordinates":(x*factor).tolist()}],
           "G":native["gap"],"current_endpoint":float(max(abs(v))),"fresh_native_sha":sha(out/"native.json"),
           "source_shoulder":F,"source_cap":C,"matrix_shape":[len(b)-134,134],"step":choice["step"],"endpoint_predicted":choice["endpoint"]}
    save(out/"model.json",model)
    for f in ("1","0.5"):
        run(sys.executable,s/"materialize_common_shape_step.py","--raw",raw,"--shared",base/jrel,"--cap",base/crel,
            "--model",out/"model.json","--candidate","0","--fraction",f,"--out",out/f)
else:
    frac=sys.argv[4];control=root/"correction"/frac;target=read(root/"correction/model.json")
    current=out/(action+"-"+frac);current.mkdir(exist_ok=True)
    if action=="shoulder":
        need(sha(shoulder/"field.json")==F,"different prior shoulder")
        common=[v for k,path in {"support":p/"keep-shared-shoulder/equator-support.json","raw":raw,
                "fixed":p/"keep-shoulder/fixed-target.json","physical":p/"keep-shoulder/physical.json"}.items() for v in ("--"+k,path)]
        field=current/"field.json"
        run(*node,s/"shared_raw_shoulder.cjs",*common,"--joint",control/jrel,"--order","48","--radial","290","--equator","free",
          "--linear-solver","structured","--radial-rule","lobatto6","--rays","1024","--sub","6","--warm-field",shoulder/"field.json",
          "--field",field,"--checkpoint",current/"checkpoint.json","--edge-jets",current/"edge.json","--out",current/"audit.json")
        f=read(field)["field"]["final"]
        print(json.dumps(dict(stage="corrected_actual_shoulder",field=sha(field),G=f["gap"],previous=target["G"],inner_F=f["f"],
                              endpoint=max(map(abs,[*f["left"],*f["right"],f["mean"]])))),flush=True)
        run(*node,s/"read_analytic_shoulder_terminal_jets.cjs",*common,"--joint",control/jrel,"--field",field,
            "--field-sha256",sha(field),"--rays","1024","--step",".0005","--sub","6","--out",current/"direct.json","--jets-out",current/"direct-jets.json")
    elif action=="cap":
        need(sha(cap/"quintic.json")==C,"different prior cap")
        run(os.environ["DENO_BIN"],"run","--allow-all","--v8-flags=--max-old-space-size=4900",helper,"cap",s,control/crel,cap/"quintic.json",current)
    else: raise ValueError(action)
