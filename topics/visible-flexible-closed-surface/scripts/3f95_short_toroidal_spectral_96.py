#!/usr/bin/env python3
"""Continue a rebuilt genuine toroidal 48 field on its unchanged frozen metric using spectral cuts."""
import argparse
import json
import os
from pathlib import Path
from types import SimpleNamespace
import importlib.util

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent


def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


B=load("3f95_short_toroidal_true_solve")
G=load("3f95_short_geometry_projection")
spectral=load("3f95_short_arc_frozen_spectral")
design=B.design
EXPECTED={
"pairs":("62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
         "5a3426e2c4d07d6d5bc2e7bea68faae33a628f1678f16461ff5d08b8d5345182",
         "83c409fa4754947ef9a0ef9092772ac194ff02fb622bd00de34e1c597af8d146"),
"turning":("0db13be6cb37b1e140481b32b25a5a56ac9d07942fb86de52dd4f4d00f45ae52",
           "c7555dede5a5fb17e64ecb38c9ca0c1f090da1ad088d3855932e040ac906118b",
           "dd8bbdf1b1010f261cca9e488b00eb27052c97177310cc86f69b1803c7842cde")}


class Delegate:
    def __init__(self,obj):self.original=obj
    def __getattr__(self,name):return getattr(self.original,name)


class Geometry(Delegate):
    def __init__(self,port,reach):
        super().__init__(G)
        self.port,self.reach=port,reach

    def prepare(self,band,models,x):
        # The spectral directions keep the actual sleeve geometry fixed. Replace
        # the old spherical W by the actual toroidal W before differentiating.
        lim=dict(norm=1.879,mixed=3.759,area=.015,support=self.reach,curvature=1/self.reach)
        result=[]
        for m in models:
            xyz,_,_,_,dirs=band.arrays(m,x,np.ones((m.shape[0],2)))
            P,V,U,A,B0,D,n,area=xyz
            rows=[row for row in G.geometry_rows(xyz,dirs,lim) if row[0]!="negative_support"]
            rho=np.linalg.norm(P[:,:,:2],axis=2)
            W,az=G.axial(P)
            R=self.port.center
            W[:,:,:2]*=(1-R/rho)[:,:,None]
            q=G.product(W,n)
            Q=(W-G.times(q,n))/area[:,:,None]
            dw=n.copy()
            dw[:,:,:2]=(1-R/rho)[:,:,None]*n[:,:,:2]+(R*np.sum(P[:,:,:2]*n[:,:,:2],axis=2)/rho**3)[:,:,None]*P[:,:,:2]
            dw[:,:,2]*=az
            rows.append(("negative_toroidal_support",q,-self.reach,
                         {0:dw,1:np.cross(U,Q),2:np.cross(Q,V)}))
            result.append((m,rows))
        return result

    @staticmethod
    def sample_feasible(o):
        return max(o["geometry_violations"].values())==0 and np.isfinite(o["gram"])


class ObservedDesign(Delegate):
    def __init__(self,port,reach):
        super().__init__(design);self.port,self.reach=port,reach

    def observe(self,m,x,g,cap):
        return B.torus.observe_field(self.port,m,x,g,self.reach)


class Stage:
    def __init__(self,args,port,space,work,common,frozen,shape):
        self.space,self.ports,self.work,self.frozen=space,port,work,frozen
        self.cap={"L":port.length}
        self.shape=np.array(shape)
        n,m=space
        t=np.unique(np.r_[0.,1.,B.FRACTION,np.arange(n+1)/n,(np.arange(3*n+3)+.5)/(3*n+3)])
        u=np.unique(np.r_[0.,np.pi/3,(np.arange(3*m+41)+.271)*np.pi/(3*(3*m+41))])
        self.train=design.Field(port,port.d,t,u,*space)
        self.common=design.Field(port,port.d,*common,*space)
        self.fixed=(frozen(t),frozen(common[0]))
        work.mkdir()
        self.records=work/"accepted.jsonl"
        self.view=SimpleNamespace(D=port.d,design=ObservedDesign(port,args.reach),geo=Geometry(port,args.reach),
                       band=design.band,module=load,arc=B.torus.inc.core.arc,emit=B.emit,
                       OPTIONS=SimpleNamespace(peak_weight=5.,support=-1e20,sw=0.,kw=.02,kappa=8.15),
                       buffered=lambda rows:rows)

    def record(self,step,x,gt,gc,obs,branch,diag):
        coef=design.arrsha(x)
        archive=design.save_field(self.work,"step-%03d"%step,x=x,shape=self.shape,space=self.space,
                   target_sha=self.frozen.identity,coefficient_sha=coef,donor=self.ports.payload_sha)
        z=dict(step=step,space=self.space,field_sha=archive["sha"],coefficient_sha=coef,target_sha=self.frozen.identity,
               training_target_sha=design.arrsha(gt),common_target_sha=design.arrsha(gc),
               training=obs[0],common=obs[1],branch=branch,projection=diag,shape=self.shape.tolist(),
               feasible=all(self.view.geo.sample_feasible(q) for q in obs))
        with self.records.open("ab") as f:f.write(B.canonical(z)+b"\n")
        B.emit("actual_toroidal_spectral_field",**z)
        return z


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("manifest","data","base-work","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--kind",choices=tuple(EXPECTED),required=True)
    p.add_argument("--allow-new-target",action="store_true")
    p.add_argument("--steps-48",type=int,default=18)
    p.add_argument("--steps-96",type=int,default=26)
    p.add_argument("--top",type=int,default=4)
    p.add_argument("--dense",type=int,default=4096)
    o=p.parse_args()
    if min(o.steps_48,o.steps_96,o.top)<1 or o.dense<2048 or o.dense&(o.dense-1):
        raise ValueError("Need both actual spectral levels and a resolved periodic observer")
    o.out.mkdir(parents=True,exist_ok=False)
    summary=json.loads((o.base_work/"physical-toroidal-solve.json").read_text())
    if summary["kind"]!=o.kind or not summary["same_target_strict_descent_on_all_four_grids"]:
        raise ValueError("Need the actual completed 24-to-48 toroidal same-metric search")
    sha=B.torus.inc.core.arc.hashfile
    packet=o.base_work/"complete-frozen-metric.npz"
    if sha(packet)!=summary["metric_archive"]:raise ArithmeticError("Different frozen target archive")
    with np.load(packet,allow_pickle=False) as z:
        info=json.loads(str(z["definition"]));ref=z["x"].copy();ref_shape=z["shape"].copy()
        ref_space=tuple(map(int,z["space"]));selected=str(z["selected_design_field"])
    if info["reference_coefficients"]!=design.arrsha(ref):raise ArithmeticError("Different frozen geometry")
    sf=o.base_work/"fixed-48"/("step-%03d.npz"%summary["steps"][1])
    if sha(sf)!=summary["parents"][1]:raise ArithmeticError("Different actual 48 field")
    with np.load(sf,allow_pickle=False) as z:
        x=z["x"].copy();shape=z["shape"].copy()
        if tuple(z["space"])!=(48,27) or str(z["target_sha"])!=summary["metric_id"]:
            raise ArithmeticError("Changed original 48 space or target")
    if design.arrsha(x)!=summary["coefficients"][1]:raise ArithmeticError("Different archived 48 coefficients")
    source=B.torus.inc.IncomingCuts(o.manifest,o.data)
    if source.original.payload_sha!=B.DONOR:raise ValueError("Require the complete canonical R358 source")
    o.decay,o.threshold,o.reach=float(info["rate"]),int(info["threshold"]),.115
    donor=source.at(B.TRUE_CUT,0);cache={}
    p0=B.Modal(donor,o,ref_shape,cache);port=B.Modal(donor,o,shape,cache)
    frozen=B.Frozen(p0,ref_space,ref,selected,o.out)
    if frozen.identity!=summary["metric_id"] or frozen.packet["sha"]!=summary["metric_archive"]:
        raise ArithmeticError("The complete physical frozen function or its archived reference changed")
    identity=(frozen.identity,sha(sf),design.arrsha(x))
    historical=identity==EXPECTED[o.kind]
    if not historical and not o.allow_new_target:raise ArithmeticError(("Different regenerated parent",identity))
    B.emit("actual_toroidal_48_spectral_parent",kind=o.kind,actual=identity,original=historical,
           shape=shape.tolist(),frozen_shape=ref_shape.tolist(),receiver_shape_locked_for_this_subspace=True)
    os.environ["ASTRA_FIXED_STRETCH_LINE"]="1"
    for var in ("FRAME_STEPS","HOTSPOT_SPECTRUM","INTRINSIC_BALLS","PROPAGATION_STEPS",
                "MATERIAL_ANGULAR_STEPS","MATERIAL_FULL_STEPS"):
        os.environ["ASTRA_FIXED_"+var]="0"
    common=B.common_grid(port)
    old=Stage(o,port,(48,27),o.out/"spectral-48",common,frozen,shape)
    x0,r0=spectral.refine(old.view,old,x.copy(),o.steps_48,o.top)
    oldpeak=float(summary["comparison"]["independent_full_circle"][1]["gram"])
    t,mid,u=B.torus.grid(139,631,port,True)
    rebuilt=B.fixed_observer(port,(48,27),x,t,u,frozen,.115)
    if abs(rebuilt["gram"]-oldpeak)>1e-12 or rebuilt["monitor_violation"]:
        raise ArithmeticError("The original 48 field and target did not reproduce the four-grid parent")
    check0=B.fixed_observer(port,(48,27),x0,t,u,frozen,.115)
    seed=x0 if check0["gram"]<=oldpeak and not check0["monitor_violation"] else x
    fine=(96,39)
    seed96,conversion=B.nested.embed(seed,(48,27),fine,port.length)
    B.emit("exact_toroidal_48_to_96",parent=design.arrsha(seed),conversion=conversion,old_grid=rebuilt,
           spectral_grid=check0,target=frozen.identity)
    child=Stage(o,port,fine,o.out/"spectral-96",common,frozen,shape)
    y,row=spectral.refine(child.view,child,seed96,o.steps_96,o.top)
    candidates=[((48,27),x),((48,27),x0),(fine,y)]
    sets=[("parent_training",old.train.t,old.train.u),("child_training",child.train.t,child.train.u),
          ("original_common",*common),("independent_full_circle",t,u)]
    fixed_t={.045906474820143886,.16101438848920863}
    for site in (rebuilt["at"],check0["at"],row["common"]["peak"],row["training"]["peak"]):fixed_t.add(site[0])
    ring=np.asarray(sorted(fixed_t));dense_u=2*np.pi*np.arange(o.dense)/(3*o.dense)
    sets.append(("dense_matched_circles",ring,dense_u))
    compare={}
    for name,ts,us in sets:
        compare[name]=[B.fixed_observer(port,sp,q,ts,us,frozen,.115) for sp,q in candidates]
    seams=B.actual_seams(port,y,fine,u)
    def decreases_from(index):
        return all(z[2]["gram"]<z[index]["gram"] and max(z[index]["monitor_violation"],z[2]["monitor_violation"])==0
                   for z in compare.values())
    seed_index=1 if seed is x0 else 0
    original_decrease=decreases_from(0)
    seed_decrease=decreases_from(seed_index)
    passed=original_decrease and seed_decrease
    result=dict(donor=source.original.payload_sha,original_parent=historical,kind=o.kind,
                target=frozen.identity,target_packet=sha(packet),parent=sha(sf),parent_coefficient=design.arrsha(x),
                state48=r0["field_sha"],coefficient48=r0["coefficient_sha"],child=row["field_sha"],
                child_coefficient=row["coefficient_sha"],locked_shape=shape.tolist(),space=fine,
                comparison=compare,seams=seams,embedded_parent_index=seed_index,
                five_grids_decreased_from_original_48=original_decrease,
                five_grids_decreased_from_embedded_parent=seed_decrease,
                all_five_geometry_and_decrease=passed)
    path=o.out/"actual-torus-spectral-96.json";path.write_bytes(B.canonical(result)+b"\n")
    B.emit("actual_toroidal_spectral_same_target_96",receipt=sha(path),**result)
    if not passed:raise ArithmeticError("The 96 candidate failed an actual matched geometry or descent comparison")


if __name__=="__main__":main()
