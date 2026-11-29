"""Exact shared PVA interface from the complete material-curvature donor to R349.

The donor's final position is Gamma+s*ez+D with literal binary D3 harmonics.
Keep Gamma and its true material derivatives on both charts, so no finite
endpoint reprojection is needed. The receiving circle uses native increasing s.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile

for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[var]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
def module(stem):
    spec=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
design=module("3f95_short_long_r262_design")
api,base=design.api,design.base


def hashfile(path):
    obj=hashlib.sha256()
    with path.open("rb") as fin:
        for chunk in iter(lambda:fin.read(2**20),b""):obj.update(chunk)
    return obj.hexdigest()


class ArcPorts(design.Ports):
    def __init__(self,manifest,data):
        rec=json.loads(manifest.read_text())
        payload=manifest.parent/rec["payload_file"]
        if rec["version"]!="arc-material-R317-finite-donor-v1" or hashfile(payload)!=rec["payload_sha256"]:
            raise ValueError("Incompatible actual donor payload")
        self.manifest_sha=hashfile(manifest)
        self.payload_sha=rec["payload_sha256"]
        self.analytic=rec
        n,a,c,k=rec["shape"]
        if (a,c)!=(3,3) or n!=len(rec["s"]) or rec["s"][-1]!=.781 or payload.stat().st_size!=n*3*3*k*8:
            raise ValueError("Actual physical knot table or shape changed")
        self.actual=np.memmap(payload,mode="r",dtype="<f8",shape=(n,a,c,k))[-1].copy()
        self.u0,self.w,self.amp=rec["physical_start"],rec["ramp"],rec["amplitude"]
        self.A=rec["axis"]
        self.qn,self.qw=np.polynomial.legendre.leggauss(32)
        self.qn=(self.qn+1)/2
        self.qw=self.qw/2
        if hashfile(data)!=api.joint.ad.base.DATA_SHA:raise ValueError("Wrong original R21 prefix")
        meta=json.loads(api.native.META.read_text())
        bridge=json.loads(api.native.BRIDGE.read_text())
        if hashfile(api.native.BRIDGE)!=meta["bridge_parameter_certificate_sha256"]:
            raise ValueError("Wrong physical R21 common cut")
        class PreCut(api.joint.CommonCutSource):
            def __init__(self):
                api.joint.ad.base.Source.__init__(self,data,api.native.META)
                self.metric=api.joint.ExactMetric(meta,bridge,self.end)
        raw=api.Setup.__new__(api.Setup)
        raw.src=PreCut()
        raw.scale,raw.height,raw.s0=1.,0.,1.84
        raw.ring_sha=self.payload_sha
        # Positive physical f, p at the same s=.781 as the saved final row.
        a0,d,e=.4,.018,.0001
        f0,p0,t0=1+e*a0**4,4*e*a0**3,12*e*a0**2
        j=(1.44-t0)/d
        f1=f0+p0*d+t0*d*d/2+j*d**3/6
        p1=p0+t0*d+j*d*d/2
        mu=np.sqrt(1.44/f1)
        v=mu*(.781-a0-d)
        raw.f=f1*np.cosh(v)+p1*np.sinh(v)/mu
        raw.p=f1*mu*np.sinh(v)+p1*np.cosh(v)
        raw.mu2=mu*mu
        raw.modes=[(ax,3*m) for m in range(k) for ax in range(3) if ax!=1 or m]
        raw.left_coef=np.stack([self.actual[:,ax,m//3] for ax,m in raw.modes],axis=1)
        iz=raw.modes.index((2,0))
        raw.left_coef[0,iz]+=.781
        raw.left_coef[1,iz]+=1.
        super().__init__(raw)
        self._full_left={}
        self._full_lift={}

    def curve(self,u):
        u=(np.asarray(u)+np.pi/3)%(2*np.pi/3)-np.pi/3
        z=np.abs(u)
        sg=np.where(u<0,-1.,1.)
        w=self.w
        def alpha(x):
            v=(x-self.u0)/w
            t=np.clip(v,0,1)
            I=w*t**6*(21+t*(-60+t*(67.5+t*(-35+7*t))))
            I=np.where(v>1,x-self.u0-w/2,I)
            return .63*x+self.amp*I
        r=np.zeros_like(z)
        y=np.zeros_like(z)
        for l,h in ((0,self.u0),(self.u0,self.u0+w),(self.u0+w,np.pi/3)):
            d=np.clip(z-l,0,h-l)
            phase=alpha(l+d[:,None]*self.qn)
            r+=d*(np.sin(phase)@self.qw)
            y+=d*(np.cos(phase)@self.qw)
        x=self.A-r
        y*=sg
        co,si=np.cos(u),np.sin(u)
        angle=sg*alpha(z)-u
        c,s=np.cos(angle),np.sin(angle)
        t=np.clip((z-self.u0)/w,0,1)
        ka=.63+self.amp*t**5*(126+t*(-420+t*(540+t*(-315+70*t))))
        zero=np.zeros_like(u)
        return np.stack((np.stack((x*co+y*si,-x*si+y*co,zero),axis=1),
            np.stack((-s,c,zero),axis=1),np.stack((-ka*c,-ka*s,zero),axis=1)))

    def left(self,u):
        key=u.tobytes()
        if key not in self._full_left:
            q=super().left(u).copy()
            q[0]+=self.curve(u)
            self._full_left[key]=q
        return self._full_left[key]

    def left_field(self,t,u,L):
        key=t.tobytes(),u.tobytes(),L
        if key not in self._full_lift:
            partial=super().left_field(t,u,L)
            curve=self.curve(u)
            self._full_lift[key]={}
            for a,b in api.KEYS:
                h=base.upper.polynomials(t,a)[:,0]/L**a
                self._full_lift[key][a,b]=partial[a,b]+h[:,None,None]*curve[b]
        return self._full_lift[key]
def observer(ports,d,cap,space,x,frozen):
    sp,mo=space
    t=np.unique(np.clip(np.r_[0.,1.,(np.arange(169)+.313)/169,np.arange(sp+1)/sp,
                             np.arange(sp+1)/sp-2e-5,np.arange(sp+1)/sp+2e-5],0,1))
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(211)+.379)*np.pi/(3*211),
                         ports.u0,ports.u0+ports.w,ports.u0+ports.w/2])
    field=design.Field(ports,d,t,u,*space)
    g=design.target_frozen(ports,d,t,*frozen)
    ans=design.observe(field,x,g,cap)
    seam=design.Field(ports,d,np.array([0.,1.]),u,*space)
    direct=copy.copy(ports.raw)
    direct.scale,direct.height=d[1],d[2]
    expected=direct.point(d[0],u)
    init=ports.left(u)
    l,r=[],[]
    for (a,b),jet,v in zip(api.KEYS,seam.jets(x,api.KEYS),expected):
        yy=jet.reshape(2,len(u),3)
        l.append(float(np.linalg.norm(yy[0]-init[a,b],axis=1).max()))
        r.append(float(np.linalg.norm(yy[1]-v,axis=1).max()))
    if max(l+r)>2e-9:raise ArithmeticError(f"Actual donor/receiving seams {l} {r}")
    return dict(**ans,left_sixjet=l,right_sixjet=r,radial=len(t),angles=len(u),
                full_donor_sha=ports.payload_sha,target_sample_sha=design.arrsha(g))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--data",type=Path)
    p.add_argument("--design-steps",type=int,default=42)
    p.add_argument("--frozen-steps",type=int,default=38)
    args=p.parse_args()
    args.work.mkdir(parents=True,exist_ok=True)
    work=Path(tempfile.mkdtemp(prefix="complete-arc-r349-",dir=args.work))
    data=args.data or work/"m12-prefix-data.npz.gz"
    recover=module("2ecf-r262-four-field-reconstruction")
    if not args.data:recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    ports=ArcPorts(args.manifest,data)
    if ports.raw.src.common_start/ports.raw.src.metric.lam<=1.84:raise ValueError("Native R349 inlet is not pre-common")
    capdata=design.retained(ports,[1.84])[1.84]
    t=np.unique(np.r_[np.linspace(0,1,37),.007,.021,.979,.993])
    u=np.linspace(0,np.pi/3,53)
    base_score=design.score
    def geometry_score(o,c):
        violation=(max(o["k"]-8.53,0.)+max(.13-o["support"],0.)+
            max(o["norm"]-1.8795,0.)+max(o["mixed"]-3.759,0.))
        return base_score(o,c)+2.0*violation
    design.score=geometry_score
    choices=[]
    for lam in (.985,1.015,1.045):
        for h in (-.225,-.175,-.125,-.085,-.055):
            for L in (.65,.73,.83,.95,1.08,1.24):
                d=1.84,lam,h,L
                cap=design.cap_bounds(capdata,d)
                if not cap["cap_norm_gate"]:continue
                fld=design.Field(ports,d,t,u,4,2,False)
                obs=design.observe(fld,None,design.mean_metric(fld,None),cap)
                choices.append((design.score(obs,cap),d,cap,obs))
    choices.sort(key=lambda row:row[0])
    q,d,cap,init=choices[0]
    design.emit("complete_physical_input",donor_manifest=ports.manifest_sha,donor_payload=ports.payload_sha,
        donor=ports.analytic["observed"],kernel="original R21/R349 end to both poles",
        original_prefix_sha=hashfile(data),selected=d,screened=len(choices),seed=init,
        retained=cap,driver_sha=hashfile(Path(__file__)))
    # Dynamic metric residuals have the differentiation of BOTH angular means.
    # No other branch or frozen objective has its Jacobian changed here.
    dynamic=module("3f95_short_dynamic_metric")
    normal=design.band.normal_system
    design.band.normal_system=lambda model,x,g,cfg:dynamic.normal_system(design.band,model,x,g,cfg)
    space=(12,10)
    try:
        x,row=design.solve_stage(ports,d,cap,space,np.zeros((space[0]-1)*(3*space[1]+2)),
                                 args.design_steps,work/"variable")
    finally:design.band.normal_system=normal
    design.emit("new_metric_design",physical=d,result=row)
    frozen=space,x.copy()
    probes=np.unique(np.r_[np.linspace(0,1,193),.00001,.0001,.9999,.99999])
    target_sha=design.arrsha(np.r_[d,space,x])
    entry=design.save_field(work,"frozen-g",x=x,space=space,design=d,
        donor_sha=ports.payload_sha,donor_manifest_sha=ports.manifest_sha,
        target_sha=target_sha,t=probes,sampled_g=design.target_frozen(ports,d,probes,*frozen),
        midpoint_angles=181,anchor_width=.0001)
    design.emit("freeze",physical=d,target_sha=target_sha,saved=entry)
    prior=space
    for ns,nm in ((24,14),(48,22)):
        space=ns,nm
        warm=design.transfer(x,prior,space)
        x,row=design.solve_stage(ports,d,cap,space,warm,args.frozen_steps,work/f"frozen-{ns}",frozen)
        design.emit("fixed_level",target_sha=target_sha,physical=d,space=space,training=row,
                    independent=observer(ports,d,cap,space,x,frozen))
        prior=space
    design.emit("scope",definition="both full physical finite donor and entire original caps share the same analytic Gamma/harmonic and increasing native endpoint jets. Strong continuous Gram/reach still depend on bridge and donor certificates.")
if __name__=="__main__":main()
