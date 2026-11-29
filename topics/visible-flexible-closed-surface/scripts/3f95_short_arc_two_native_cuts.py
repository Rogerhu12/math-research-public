"""Optimize both genuine native cuts, the placement and the bridge length.

The fifth physical column is the third derivative of the actual radial
quintic on the incoming donor. Each trial rebuilds its complete boundary
jet before acceptance. After design all five physical parameters are fixed.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import LinAlgError
HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


inc=module("3f95_short_arc_incoming_cut")
receiver=module("3f95_short_r349_common_receiver")
core=inc.core
placed,proj,design,geo,metric=core.placed,core.proj,core.design,core.geo,core.metric
band,joint=placed.band,placed.joint


def physical(v):
    return float(v[2]),float(v[0]),float(v[1]),float(v[3])


class Level:
    def __init__(self,family,rotation,box,space,common,work):
        self.family,self.rotation,self.cap,self.space,self.work=family,rotation,box["cap"],space,work
        self.lo=np.array([*box["lower"],box["cut"][0],box["length"][0],family.lo])
        self.hi=np.array([*box["upper"],box["cut"][1],box["length"][1],family.end])
        n=space[0]
        t=np.unique(np.r_[0.,1.,(np.arange(3*n+3)+.5)/(3*n+3),np.arange(n+1)/n])
        self.train=(t,proj.mid)
        self.common=common
        work.mkdir()

    def state(self,v,x,other=True,ports=None,train=None,gtrain=None):
        d=physical(v);cap=dict(self.cap,L=d[3])
        ports=ports or self.family.at(float(v[-1]),self.rotation)
        a=train or placed.field(ports,d,*self.train,self.space)
        ga=gtrain if gtrain is not None else design.mean_metric(a,x)
        oa=design.observe(a,x,ga,cap)
        if not other:return ports,a,ga,oa
        b=placed.field(ports,d,*self.common,self.space)
        ref=placed.field(ports,d,self.common[0],proj.mid,self.space)
        gb=design.mean_metric(ref,x)
        return ports,(a,b),(ga,gb),(oa,design.observe(b,x,gb,cap))

    def columns(self,ports,d,m,x):
        four=placed.physical_jets(ports,d,m,x,core.cut_column.right_cut_derivative)
        fifth=inc.source_column(ports,m,d[3],geo.KEYS)
        return [np.concatenate((a,b[...,None]),axis=-1) for a,b in zip(four,fifth)]

    def save(self,it,v,x,gs,obs,phase,details):
        d=physical(v)
        target=proj.identity(dict(mode="moving-181-true-both-cuts",physical=d,incoming=float(v[-1]),
            source=self.family.original.payload_sha,registration=self.rotation,space=self.space,
            x=design.arrsha(x),angular_mean=design.arrsha(proj.mid)))
        a=design.save_field(self.work,"step-%03d"%it,x=x,space=self.space,physical=d,incoming=float(v[-1]),
             donor=self.family.original.payload_sha,rotation=self.rotation,target_sha=target)
        row=dict(step=it,space=self.space,physical=d,incoming=float(v[-1]),field_sha=a["sha"],
            coefficient_sha=design.arrsha(x),target_sha=target,feasible=all(map(geo.sample_feasible,obs)),
            train=proj.compact(obs[0]),common=proj.compact(obs[1]),training_g=design.arrsha(gs[0]),
            common_g=design.arrsha(gs[1]),phase=phase,solver=details)
        with (self.work/"steps.jsonl").open("ab") as f:f.write(proj.canonical(row)+b"\n")
        proj.emit("five_native_field",**row)
        return row

    def run(self,x,v,steps,top):
        v=np.asarray(v,dtype=float)
        if np.any(v<self.lo-1e-12) or np.any(v>self.hi+1e-12):raise ValueError("Starting physical coordinates leave the proven box")
        ports,models,gs,obs=self.state(v,x)
        row=self.save(0,v,x,gs,obs,"input",{})
        best=(obs[1]["gram"],x.copy(),v.copy(),row) if row["feasible"] else None
        damping=.002;done=0
        for it in range(1,steps+49):
            d=physical(v)
            ps=[self.columns(ports,d,m,x) for m in models]
            H,B,P,grad,w=joint.assemble(band,models[0],x,gs[0],placed.OPTIONS,ps[0])
            guards=geo.prepare(band,list(models),x)
            oldloss=band.objective(models[0],x,gs[0],w,placed.OPTIONS)[0]
            oldv=max(map(proj.violation,obs))
            restore=not all(map(geo.sample_feasible,obs))
            accepted=False;wall=False
            for attempt in range(7):
                amount=(1.,.65,.35,.15,.05,.015,0.)[attempt] if restore else 0.
                guard=(proj.restoration_halfspaces(guards,amount) if restore
                       else proj.buffered(guards) if wall and attempt>=2 else guards)
                rhs=np.zeros_like(grad) if restore else grad
                try:
                    dx,rep=joint.project_system(H,B,P,rhs,damping,guard,ps,v,self.lo,self.hi,top)
                except (ValueError,ArithmeticError,LinAlgError):
                    damping*=5;continue
                if not np.isfinite(dx).all():damping*=5;continue
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    q=v+alpha*dx[-5:]
                    if np.any(q<self.lo-5e-9) or np.any(q>self.hi+5e-9):continue
                    q=np.clip(q,self.lo,self.hi);y=x+alpha*dx[:-5]
                    p,a,g,oa=self.state(q,y,False)
                    loss=band.objective(a,y,g,w,placed.OPTIONS)[0]
                    if not np.isfinite(loss) or (not restore and loss>=oldloss):continue
                    if not restore and not geo.sample_feasible(oa):wall=True;continue
                    trial=self.state(q,y,True,ports=p,train=a,gtrain=g)
                    ob=trial[-1]
                    if not all(np.isfinite(list(proj.compact(o).values())).all() for o in ob):continue
                    feasible=all(map(geo.sample_feasible,ob))
                    if not feasible:
                        wall=True
                        if not restore or max(map(proj.violation,ob))>=oldv*(.8 if attempt<3 else .99999):continue
                    ports,models,gs,obs=trial;x,v=y,q
                    row=self.save(it,v,x,gs,obs,"restore" if restore else "descent",
                        dict(**rep,damping=damping,alpha=alpha,prior_loss=float(oldloss),loss=float(loss)))
                    if feasible and (best is None or ob[1]["gram"]<best[0]):best=(ob[1]["gram"],x.copy(),v.copy(),row)
                    damping=max(1e-9,damping*(.7 if alpha<.25 else .45))
                    done+=int(not restore);accepted=True;break
                if accepted:break
                damping*=5
            if not accepted or done>=steps:break
        if best is None:raise ArithmeticError("No actual five-parameter state passed both geometry grids")
        proj.emit("five_native_selected",selected=best[3],true_descent_steps=done,requested=steps)
        return best[1],best[2],best[3]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ("manifest","data","early","cap-box","from-work","out"):
        p.add_argument("--"+a,type=Path,required=True)
    p.add_argument("--name",default="fixed-target.npz")
    p.add_argument("--endpoint-report",type=Path);p.add_argument("--endpoint-cache",type=Path)
    p.add_argument("--parent-cache",type=Path);p.add_argument("--parent-report",type=Path)
    p.add_argument("--design-steps",type=int,default=38)
    p.add_argument("--fixed-steps",type=int,default=28)
    p.add_argument("--peak-steps",type=int,default=16)
    p.add_argument("--top",type=int,default=3)
    o=p.parse_args()
    if min(o.design_steps,o.fixed_steps,o.top)<1 or o.peak_steps<0:raise ValueError("Positive solve parameters required")
    if bool(o.endpoint_report)!=bool(o.endpoint_cache):raise ValueError("Both original common endpoint inputs are required")
    sha=core.arc.hashfile
    family=inc.IncomingCuts(o.manifest,o.data)
    capbox,cap=receiver.cap_budget(o.cap_box,o.early)
    rec=list(o.from_work.rglob(o.name))
    if len(rec)!=1:raise ValueError("Need one actual warm metric packet")
    with np.load(rec[0],allow_pickle=False) as z:
        d=tuple(map(float,z["physical"]));sp=tuple(map(int,z["space"]));x=z["x"].copy()
        phase=int(z["rotation"]);oldtarget=str(z["target_sha"]);tc=z["t"].copy();gc=z["g"].copy()
        if str(z["donor"])!=family.original.payload_sha or sp not in ((24,14),(48,22)):
            raise ValueError("Different warm donor or space")
    pre=core.reg.registered(family.original,phase)
    if not np.array_equal(gc,metric.target(design,pre,d,tc,sp,x)):
        raise ArithmeticError("Preceding actual frozen metric was not recovered")
    deep=o.endpoint_report is not None
    if deep:
        receiver.install(family.original,o.data,o.endpoint_report,o.endpoint_cache,o.parent_cache,o.parent_report)
    box=dict(lower=[capbox["lambda"][0],capbox["height"][0]],upper=[capbox["lambda"][1],capbox["height"][1]],
        length=(.22,.78),cut=capbox["cut_by_restriction"] if deep else capbox["cut_interval"],cap=cap)
    original=family.at(family.end,phase)
    v=[d[1],d[2],d[0],d[3],family.end];proj.D=d
    common=proj.common_grid(original)
    placed.WIDTH=placed.mod("3f95_short_arc_length_column")
    checks=placed.native_checks(original,d,sp,x,core.cut_column.right_cut_derivative)
    source_test=inc.check(family,d,family.end,phase,sp,x)
    o.out.mkdir(parents=True,exist_ok=False)
    proj.emit("five_native_start",warm=sha(rec[0]),old_target=oldtarget,coefficients=design.arrsha(x),physical=v,
        cap=sha(o.cap_box),deep=deep,four_checked=checks,fifth_checked=source_test)
    levels=(sp,) if sp==(48,22) else (sp,(48,22))
    for new in levels:
        if sp!=new:x=design.transfer(x,sp,new)
        level=Level(family,phase,box,new,common,o.out/("design-%d"%new[0]))
        x,v,row=level.run(x,v,o.design_steps,o.top);sp=new
    d=physical(v);s0=float(v[-1]);ports=family.at(s0,phase);proj.D=d
    final=proj.common_grid(ports)
    common=(np.union1d(common[0],final[0]),common[1])
    design.target_frozen=lambda *a:metric.target(design,*a)
    old_id=proj.metric_id
    proj.metric_id=lambda *a:proj.identity(dict(core=old_id(*a),donor_sha=ports.payload_sha,incoming=s0,
        registration=phase,complete_germ=metric.DEFINITION,source_sha=sha(Path(__file__)),
        incoming_source=sha(HERE/"3f95_short_arc_incoming_cut.py"),cap_certificate=sha(o.cap_box),
        germ_source=sha(HERE/"3f95_short_r349_c2_metric.py"),gentle_source=sha(HERE/"3f95_short_arc_gentle_r349.py"),
        actual_receiver=ports.raw.src.source_identity if deep else sha(o.data)))
    frozen=(sp,x.copy());tid=proj.metric_id(ports,*frozen,"frozen")
    g=design.target_frozen(ports,d,common[0],*frozen)
    packet=design.save_field(o.out,"five-fixed-metric",x=x,space=sp,physical=d,incoming=s0,
        donor=ports.payload_sha,rotation=phase,target_sha=tid,t=common[0],g=g,
        cap_certificate=sha(o.cap_box),receiver_endpoint_sha=sha(o.endpoint_cache) if deep else "",
        receiver_endpoint_report_sha=sha(o.endpoint_report) if deep else "",
        source_sha=sha(Path(__file__)),incoming_source=sha(HERE/"3f95_short_arc_incoming_cut.py"))
    proj.emit("five_native_freeze",target=tid,packet=packet["sha"],incoming=s0,physical=d,
        common_metric=design.arrsha(g),cap_certificate=sha(o.cap_box),predecessor=row["field_sha"])
    for n in ((48,22),(96,30)):
        warm=x if sp==n else design.transfer(x,sp,n)
        f=proj.Stage(ports,dict(cap,L=d[3]),n,o.out/("fixed-%d"%n[0]),common,frozen)
        x,row=f.run(warm,o.fixed_steps,o.top)
        if row["target_sha"]!=tid or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("The new fixed complete metric changed")
        sp=n
        proj.emit("five_native_fixed",target=tid,incoming=s0,physical=d,accepted=row,
                  actual_two_jets=proj.seam(ports,sp,x,common[1]))
    if o.peak_steps:
        mm=module("3f95_short_arc_frozen_spectral")
        f=proj.Stage(ports,dict(cap,L=d[3]),sp,o.out/"fixed-spectrum-96",common,frozen)
        y,row=mm.refine(proj,f,x,o.peak_steps,o.top)
        if row["target_sha"]!=tid or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("The signed spectrum changed the complete metric")
        proj.emit("five_native_spectrum",target=tid,incoming=s0,physical=d,selected=row,
                  actual_two_jets=proj.seam(ports,sp,y,common[1]))


if __name__=="__main__":
    main()
