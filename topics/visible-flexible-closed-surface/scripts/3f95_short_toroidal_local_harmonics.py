#!/usr/bin/env python3
"""Refine the measured high-frequency inlet of a complete native-atom torus, at its original metric."""
import argparse
import gc
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("actual_atoms",HERE/"3f95_short_toroidal_native_atoms.py")
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
B,S=A.B,A.S
DESIGN=B.design
END=.25

class LocalField:
    def __init__(self,parent,t,u,n,high):
        self.shape,self.t,self.u=(len(t),len(u)),t,u
        self.operator=False
        # The physical native extension is identically zero outside the physical
        # windows. Including its true common inlet keeps arbitrary singleton
        # probes on either side of the quarter annulus well defined.
        ts=np.unique(np.r_[0.,t]);ids=np.searchsorted(ts,t)
        raw=A.Grid("same-position local basis",ts,u,parent.source,parent.port,parent.x,parent.frozen)
        self.base={k:v[ids].reshape(-1,3) for k,v in raw.actual(parent.atoms).items()}
        # k is the D3 group index; the physical material frequency is 3k.
        channels=[(axis,3*k) for k in parent.frequencies for axis in range(3) if axis!=1 or k]
        self.factors={}
        for a,b in A.K:
            r=DESIGN.base.radial(np.clip(t/END,0.,1.),n,a)/(parent.port.length*END)**a
            r[(t==0)|(t>=END)]=0.
            self.factors[a,b]=r,DESIGN.base.angular(channels,u,b)
        self.nn=(n-1)*len(channels)
    jets=DESIGN.base.Field.jets

class LocalDesign(S.ObservedDesign):
    def __init__(self,parent):
        super().__init__(parent.port,.115);self.parent=parent
    def Field(self,ports,d,t,u,n,h):
        return LocalField(self.parent,t,u,n,h)

class Stage:
    def __init__(self,parent,space,work,tr,cm):
        self.parent,self.space,self.work,self.ports,self.frozen=parent,space,work,parent.port,parent.frozen
        self.cap={"L":parent.port.length}
        self.train=LocalField(parent,*tr,*space);self.common=LocalField(parent,*cm,*space)
        self.fixed=self.frozen(tr[0]),self.frozen(cm[0])
        self.work.mkdir();self.records=work/"accepted.jsonl"
        self.view=SimpleNamespace(D=parent.port.d,design=LocalDesign(parent),geo=S.Geometry(parent.port,.115),
            band=DESIGN.band,module=S.load,arc=B.torus.inc.core.arc,emit=B.emit,
            OPTIONS=SimpleNamespace(peak_weight=5.,support=-1e20,sw=0.,kw=.02,kappa=8.15),buffered=lambda rows:rows)
    def record(self,step,x,gt,gc,obs,branch,diag):
        coef=DESIGN.arrsha(x)
        packet=DESIGN.save_field(self.work,"step-%03d"%step,x=x,space=self.space,frequencies=self.parent.frequencies,
            local_end=END,target_sha=self.frozen.identity,coefficient_sha=coef,base_sha=self.parent.archive)
        row=dict(step=step,field_sha=packet["sha"],coefficient_sha=coef,target_sha=self.frozen.identity,
            common_target_sha=DESIGN.arrsha(gc),training_target_sha=DESIGN.arrsha(gt),branch=branch,
            feasibility=[o["geometry_violations"] for o in obs],fine=[o["gram"] for o in obs],
            feasible=all(self.view.geo.sample_feasible(o) for o in obs),projection=diag)
        with self.records.open("ab") as f:f.write(B.canonical(row)+b"\n")
        B.emit("localized_torus_spectral_field",**row)
        return row

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for v in ("manifest","data","base-work","spectral-work","native-work","out"):p.add_argument("--"+v,type=Path,required=True)
    p.add_argument("--kind",choices=tuple(A.EXPECTED),required=True)
    p.add_argument("--high",type=int,default=72)
    p.add_argument("--radial",type=int,default=24)
    p.add_argument("--resume-search",action="store_true",help="Recheck the already saved physical steps in this output directory")
    p.add_argument("--steps",type=int,default=18)
    p.add_argument("--top",type=int,default=5)
    o=p.parse_args()
    if not 40<=o.high<=110 or not 12<=o.radial<=48:raise ValueError("Unsupported measured local dimension")
    o.out.mkdir(parents=True,exist_ok=o.resume_search)
    root=json.loads((o.spectral_work/"actual-torus-spectral-96.json").read_text())
    atom=json.loads((o.native_work/"native-atom-result.json").read_text())
    pack=o.native_work/"native-atom-field.npz";ms=o.base_work/"complete-frozen-metric.npz"
    if (A.sha(pack)!=atom["extended_field"] or tuple(atom["parent"])!=(root["target"],root["child"],root["child_coefficient"])
        or A.sha(ms)!=root["target_packet"] or root["kind"]!=o.kind or root["donor"]!=B.DONOR):raise ValueError("Different physical ancestry")
    with np.load(pack,allow_pickle=False) as z:
        x=z["x"].copy();atoms=z["atoms"].copy();shape=z["shape"].copy()
        if str(z["target_sha"])!=root["target"] or str(z["parent_sha"])!=root["child"]:raise ValueError("Wrong stored state")
    if DESIGN.arrsha(x)!=root["child_coefficient"] or DESIGN.arrsha(atoms)!=atom["atom_sha"]:
        raise ValueError("Wrong actual physical coefficients")
    with np.load(ms,allow_pickle=False) as z:
        ref=z["x"].copy();refshape=z["shape"].copy();sp=tuple(map(int,z["space"]))
        info=json.loads(str(z["definition"]));selected=str(z["selected_design_field"])
    source=B.torus.inc.IncomingCuts(o.manifest,o.data)
    if source.original.payload_sha!=B.DONOR:raise ValueError("Wrong R358 source")
    o.decay,o.threshold=info["rate"],info["threshold"]
    donor=source.at(B.TRUE_CUT,0)
    port=B.Modal(donor,o,shape,{})
    restore=o.out/"resumed-frozen" if o.resume_search else o.out
    if o.resume_search:restore.mkdir(exist_ok=False)
    frozen=B.Frozen(B.Modal(donor,o,refshape,{}),sp,ref,selected,restore)
    if frozen.identity!=root["target"] or frozen.packet["sha"]!=root["target_packet"]:raise ValueError("Different frozen radial function")
    modes=tuple(range(13))+tuple(range(32,o.high+1))
    parent=SimpleNamespace(source=source,port=port,x=x,atoms=atoms,frozen=frozen,frequencies=modes,archive=A.sha(pack))
    common=B.common_grid(port);t,u=A.coefficient_grid(A.SPACE)
    tr=(np.unique(np.r_[t,END*(np.arange(4*o.radial)+.211)/(4*o.radial)]),
        np.unique(np.r_[0.,np.pi/3,(np.arange(3*o.high+41)+.371)*np.pi/(3*(3*o.high+41)),port.u0,port.u0+port.w]))
    size=o.radial,o.high
    records=o.out/"local"/"accepted.jsonl"
    if o.resume_search:
        saved=[json.loads(q) for q in records.read_text().splitlines()]
        last=saved[-1]
        packet=o.out/"local"/("step-%03d.npz"%last["step"])
        if A.sha(packet)!=last["field_sha"] or last["target_sha"]!=frozen.identity:raise ValueError("Different resumed metric or field")
        with np.load(packet,allow_pickle=False) as z:
            y=z["x"].copy()
            if tuple(z["space"])!=size or tuple(z["frequencies"])!=modes or str(z["base_sha"])!=parent.archive or float(z["local_end"])!=END:
                raise ValueError("Different localized physical space")
        if DESIGN.arrsha(y)!=last["coefficient_sha"]:raise ValueError("Different local coefficients")
    else:
        stage=Stage(parent,size,o.out/"local",tr,common)
        initial=np.zeros(stage.train.nn)
        os.environ["ASTRA_FIXED_STRETCH_LINE"]="1"
        for key in ("FRAME_STEPS","HOTSPOT_SPECTRUM","INTRINSIC_BALLS","PROPAGATION_STEPS","MATERIAL_ANGULAR_STEPS","MATERIAL_FULL_STEPS"):
            os.environ["ASTRA_FIXED_"+key]="0"
        y,last=S.spectral.refine(stage.view,stage,initial,o.steps,o.top)
        del stage,initial
        gc.collect()
    x0=np.zeros_like(y)
    wide,_,angles=B.torus.grid(139,631,port,True)
    lines=[json.loads(q) for q in (o.spectral_work/"spectral-96"/"accepted.jsonl").read_text().splitlines()]
    end=next(z for z in lines if z["field_sha"]==root["child"])
    rings={.045906474820143886,.16101438848920863,end["common"]["peak"][0],end["training"]["peak"][0]}
    rings.update(z["at"][0] for z in root["comparison"]["independent_full_circle"][:2])
    nu=root["comparison"]["dense_matched_circles"][2]["angular"]
    holdt=np.unique(np.r_[0.,1.,np.linspace(0.,.225,122),(.533+np.arange(97))/97])
    holdu=np.unique(np.r_[0.,np.pi/3,(np.arange(233)+.417)*np.pi/(3*233)])
    sets=[("parent_training",*A.coefficient_grid((48,27))),("child_training",*A.coefficient_grid(A.SPACE)),
          ("original_common",*common),("independent_full_circle",wide,angles),
          ("dense_matched_circles",np.array(sorted(rings)),2*np.pi*np.arange(nu)/(3*nu)),("holdout",holdt,holdu)]
    history=[json.loads(q) for q in records.read_text().splitlines()]
    # Test the selected endpoint and geometric half-steps on the six actual
    # parent grids. Every audit uses the same nonlinear PVA and original g.
    trials=[(f,x0+f*y) for f in (0.,1.,.5,.25,.125,.0625,.03125)]
    result={f:[] for f,_ in trials}
    for idx,(name,ts,us) in enumerate(sets):
        weighted={f:[] for f,_ in trials}
        for first in range(0,len(ts),24):
            part=ts[first:first+24];target_part=frozen(part)
            frozen.port.modal_cache.clear()
            for low in range(0,len(us),48):
                angles=us[low:low+48]
                m=LocalField(parent,part,angles,o.radial,o.high)
                raw={k:v.reshape(*m.shape,3) for k,v in m.base.items()}
                change={k:v.reshape(*m.shape,3)-raw[k] for k,v in zip(A.K,m.jets(y,A.K))}
                for f,_ in trials:
                    jumps={k:raw[k]+f*change[k] for k in A.K}
                    ob=B.torus.observe_field(port,A.JetView(part,angles,jumps),None,target_part,.115)
                    weighted[f].append((ob["gram"],max(ob["geometry_violations"].values()),ob["k"],ob["support"],ob["peak"]))
                del m,raw,change,jumps
        B.emit("audited_matched_local_torus_grid",grid=name,radial=len(ts),angular=len(us))
        for f,rows in weighted.items():
            worst=max(rows,key=lambda p:p[0]);result[f].append(dict(grid=name,gram=worst[0],peak=worst[4],
                violation=max(v[1] for v in rows),K=max(v[2] for v in rows),W=min(v[3] for v in rows)))
        old=(atom["observations"][idx] if idx<5 else atom["holdout"][1])["gram"]
        if abs(result[0.][-1]["gram"]-old)>2e-12:raise ArithmeticError(("Changed original native observer",name))
    base=result[0.];eligible=[f for f in result if f and all(v["violation"]==0 and v["gram"]<w["gram"] for v,w in zip(result[f],base))]
    chosen=min(eligible,key=lambda f:max(v["gram"] for v in result[f])) if eligible else 0.
    yy=chosen*y
    out=DESIGN.save_field(o.out,"local-spectral-selected",x=yy,parent_sha=parent.archive,space=size,local_end=END,
            frequencies=modes,target_sha=frozen.identity,coefficient_sha=DESIGN.arrsha(yy),original96=root["child"])
    row=dict(source=A.sha(Path(__file__)),target=frozen.identity,physical_parent=parent.archive,atom_sha=atom["atom_sha"],
        original96=root["child"],frequencies=modes,end=END,local_space=size,states=len(history),selected_factor=chosen,
        selected_field=out["sha"],selected_coefficients=DESIGN.arrsha(yy),same_target_six_grid_descent=bool(chosen),
        before=base,after=result[chosen],endpoint_field=last["field_sha"],historical_parent=atom["historical_match"])
    file=o.out/"localized-torus-result.json";file.write_bytes(B.canonical(row)+b"\n")
    B.emit("measured_local_torus_harmonics_result",receipt=A.sha(file),**row)
if __name__=="__main__":main()
