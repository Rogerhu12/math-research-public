"""Vary the actual incoming material cut inside one complete gentle donor.

Only the physical subset is changed. Its existing analytic Gamma, native
quintic PVA, full threefold spectrum, protected arm footprints and chosen
original cap are retained. The cut derivative is one-sided at each C2 knot.
"""
import argparse
import copy
import importlib.util
import json
import math
import os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
HERE=Path(__file__).resolve().parent

def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(s);s.loader.exec_module(obj)
    return obj

core=module("3f95_short_arc_gentle_r349")
reg,design,geo,proj=core.reg,core.design,core.geo,core.proj
H=np.array(((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,.5,-1.5,1.5,-.5),
           (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,.5,-1,.5)),dtype=np.longdouble)


class IncomingCuts:
    def __init__(self,manifest,data):
        self.original=core.GentlePorts(manifest,data)
        rec=self.original.analytic
        self.rows=np.memmap(manifest.parent/rec["payload_file"],mode="r",dtype="<f8",shape=tuple(rec["shape"]))
        self.mesh=np.asarray(rec["s"])
        self.end=float(self.mesh[-1])
        self.lo=.65
        if self.end<=self.lo:raise ValueError("No outer constant-curvature cut interval")

    def at(self,s,rotation=0):
        if not self.lo<=s<=self.end:raise ValueError("Cut outside the unmasked constant-curvature part")
        mesh=self.mesh
        j=min(len(mesh)-2,int(np.searchsorted(mesh,s,side="right"))-1)
        a,b=np.longdouble(mesh[j]),np.longdouble(mesh[j+1])
        h=b-a
        t=(np.longdouble(s)-a)/h
        rows=np.asarray(self.rows[j:j+2],np.longdouble).reshape(6,3,-1)
        coeff=[]
        for d in range(4):
            w=np.zeros(6,dtype=np.longdouble)
            for m in range(5,d-1,-1):
                w=w*t+H[:,m]*math.prod(range(m-d+1,m+1))
            w*=h**(np.arange(6)%3-d)
            coeff.append(np.einsum("r,rck->ck",w,rows))
        if s==mesh[j]:coeff[:3]=list(self.rows[j])
        if s==mesh[j+1]:coeff[:3]=list(self.rows[j+1])
        coeff=np.asarray(coeff,float)
        obj=copy.copy(self.original)
        raw=copy.copy(self.original.raw)
        obj.actual=coeff[:3].copy()
        old_f,old_p,mu2=raw.f,raw.p,raw.mu2
        mu=math.sqrt(mu2);delta=mu*(s-self.end)
        raw.f=old_f*math.cosh(delta)+old_p*math.sinh(delta)/mu
        raw.p=old_f*mu*math.sinh(delta)+old_p*math.cosh(delta)
        channels=np.stack([coeff[:,axis,n//3] for axis,n in raw.modes],axis=1)
        iz=raw.modes.index((2,0))
        channels[0,iz]+=s;channels[1,iz]+=1.
        raw.left_coef=channels[:3].copy()
        core.design.Ports.__init__(obj,raw)
        obj._full_left,obj._full_lift={},{}
        tangent=copy.copy(raw);tangent.left_coef=channels[1:].copy()
        obj.incoming_tangent=core.design.Ports(tangent)
        obj.incoming_cut=float(s)
        obj.incoming_native_span=j
        return reg.registered(obj,rotation)


def source_column(ports,model,L,keys):
    """Physical derivative of the six bridge fields with respect to native s0."""
    jets=ports.incoming_tangent.left_field(model.t,model.u,L)
    return [jets[key] for key in keys]


def check(family,d,cut,rotation,space,x):
    p=family.at(cut,rotation);j=p.incoming_native_span
    l,r=family.mesh[j:j+2]
    sign=1 if r-cut>=cut-l else -1
    room=r-cut if sign==1 else cut-l
    h=sign*min(3e-6,room/6)
    if abs(h)<1e-10:raise ArithmeticError("Insufficient one-sided native radial cell")
    t=np.array([0.,.025,.24,.61,.95,1.])
    u=np.unique(np.r_[np.linspace(0,np.pi/3,39),p.u0,p.u0+p.w])
    m=design.Field(p,d,t,u,*space)
    native=source_column(p,m,d[3],core.arc.api.KEYS)
    values=[m.jets(x,core.arc.api.KEYS)]
    for k in (1,2,3):
        trial=design.Field(family.at(cut+k*h,rotation),d,t,u,*space)
        values.append(trial.jets(x,core.arc.api.KEYS))
    errs=[]
    for m,(z0,z1,z2,z3) in enumerate(zip(*values)):
        fd=(-11*z0+18*z1-9*z2+2*z3).reshape(len(t),len(u),3)/(6*h)
        errs.append(float(np.max(abs(fd-native[m]))/max(1.,np.max(abs(native[m])))))
    if max(errs)>8e-6:raise ArithmeticError(("Actual native cut column disagrees with all-position stencil",cut,j,h,errs))
    return dict(cut=cut,span=int(j),step=h,six_relative=errs)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","from-work","cap-box","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--name",default="fixed-target.npz")
    a=p.parse_args()
    family=IncomingCuts(a.manifest,a.data)
    capdata=json.loads(a.cap_box.read_text())
    if (capdata["schema"]!="actual-R349-complete-lower-placement-and-later-cut-box-v1"
       or capdata["certificate_sha"]!=core.arc.hashfile(HERE/"3f95_short_r349_lower_placements.cjs")):
        raise ValueError("Use the proven physical cap placement box")
    pack=list(a.from_work.rglob(a.name))
    if len(pack)!=1:raise ValueError("Need one exact prior 24/14 or finer frozen coefficient packet")
    with np.load(pack[0],allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]));sp=tuple(map(int,f["space"]));x=f["x"].copy()
        phase=int(f["rotation"]);target=str(f["target_sha"])
        if str(f["donor"])!=family.original.payload_sha:raise ValueError("Wrong complete incoming native field")
    cap=dict(retained_norm_upper=capdata["norm_upper"],retained_mixed_upper=capdata["mixed_upper"],
        retained_W_lower=capdata["new_W_lower"],retained_z_lower=capdata["new_z_lower"],
        retained_original_K=capdata["max_intrinsic_curvature"],complete_retained_proof=True,cap_norm_gate=True)
    t=np.unique(np.r_[0.,1.,(np.arange(79)+.31)/79,np.arange(sp[0]+1)/sp[0]])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(83)+.37)*np.pi/(3*83),family.original.u0,family.original.u0+family.original.w])
    end=family.end
    tests=[check(family,d,s,phase,sp,x) for s in (end,float(end-.0543),float(end-.1841))]
    orig=reg.registered(family.original,phase)
    recovered=family.at(end,phase)
    max_rim=float(np.max(abs(orig.left(u)-recovered.left(u))))
    if max_rim>2e-13:raise ArithmeticError("The final native cut differs from the actual original interface")
    rows=[]
    for travel in (0.,.002,.007,.016,.035,.065,.10,.15,.21,.29):
        cut=end-travel
        if cut<family.lo:continue
        q=family.at(cut,phase)
        for z in (d[2],max(capdata["height"][0],d[2]-.5*travel),max(capdata["height"][0],d[2]-travel)):
            for L in (d[3],d[3]+.5*travel):
                physical=(d[0],d[1],z,L)
                fm=design.Field(q,physical,t,proj.mid,*sp);g=design.mean_metric(fm,x)
                model=design.Field(q,physical,t,u,*sp)
                obs=design.observe(model,x,g,dict(cap,L=L))
                rows.append(dict(incoming=cut,physical=physical,phase=phase,
                    sampled=proj.compact(obs),solver_feasible=geo.sample_feasible(obs)))
        q.left_fields.clear();q._full_lift.clear()
    win=min(rows,key=lambda q:(not q["solver_feasible"],q["sampled"]["gram"]))
    report=dict(schema="actual-native-incoming-cut-column-and-closure-screen-v1",source=core.arc.hashfile(Path(__file__)),
        donor=family.original.payload_sha,warm_packet=core.arc.hashfile(pack[0]),old_target=target,
        checks=tests,final_original_ninejet=max_rim,outer_length=end,screened=len(rows),
        best=win,rows=rows,scope="New physical designs with true capped exterior; each sampled target is an unfrozen angular mean.")
    with a.out.open("x") as fp:json.dump(report,fp);fp.write("\n")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"}),flush=True)

if __name__=="__main__":
    main()
