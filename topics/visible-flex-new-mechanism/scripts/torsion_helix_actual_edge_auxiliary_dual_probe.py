"""Diagnose the actual unresolved original-edge / auxiliary dual contacts.

This is a numerical local probe of already returned dual boxes, not a new
global cover and not a reach certificate. Every field comes from the addressed
true core/cloud and the corrected twelve auxiliary weights. No Frenet closure,
tetrahedralization, ray tracing, or old frontier traversal is repeated.
"""
import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter_ns
from types import SimpleNamespace
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial import cKDTree
from torsion_helix_physical_halfturn_carrier_fit import Core

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dot(a,b):return np.sum(a*b,axis=-1)

class Physical:
    def __init__(self,args):
        self.core=Core(args)
        c=self.core
        self.L,self.w,self.r=c.L,c.w,c.r
        self.extra=c.fsites[840:].copy()
        self.q=c.q[840:].copy()
        self.theta=2*(c.D/10)**2
        self.n=4096
        self.ss=np.arange(self.n)*self.L/self.n
        with np.load(args.cloud,allow_pickle=False) as z:
            raw=z["centers_grid"]/int(z["grid_denominator"])
            nu=int(z["nu"])
            self.tree=cKDTree(raw)
            self.nu=nu
        # Cubic interpolation is used only for this diagnostic. All derivatives
        # below differentiate that very same physical position map.
        self.frame=c.rawframe
    def at(self,s,u):
        s=np.asarray(s)%self.L
        f=self.frame(s);fs=self.frame(s,1);fss=self.frame(s,2)
        a=np.sqrt(1+u*u)
        n=(f[...,2,:]+u*f[...,1,:])/a
        p=f[...,0,:]+u*f[...,3,:]-self.r*n
        ds=fs[...,0,:]+u*fs[...,3,:]-self.r*(fs[...,2,:]+u*fs[...,1,:])/a
        du=f[...,3,:]-self.r*(f[...,1,:]-u*f[...,2,:])/a**3
        dss=fss[...,0,:]+u*fss[...,3,:]-self.r*(fss[...,2,:]+u*fss[...,1,:])/a
        return p,ds,du,dss
    def nearest(self,a):
        _,ids=self.tree.query(a,k=12)
        seeds=[]
        for idx in np.atleast_1d(ids):
            s=(int(idx)//self.nu)*self.L/self.n
            u=-self.w+2*self.w*(int(idx)%self.nu)/(self.nu-1)
            if not any(abs(((s-b[0]+self.L/2)%self.L)-self.L/2)<self.L/512 and abs(u-b[1])<self.w/2 for b in seeds):
                seeds.append((s,u))
        choices=[]
        for s,u in seeds:
            def obj(v):
                p,ds,du,_=self.at(*v);d=p-a
                return float(d@d-2*self.r*self.r),2*np.array([d@ds,d@du])
            fit=minimize(obj,np.array([s,u]),jac=True,method="L-BFGS-B",
                bounds=[(s-self.L/48,s+self.L/48),(-self.w,self.w)],
                options=dict(ftol=3.e-15,gtol=2.e-12,maxiter=120,maxls=30))
            val,g=obj(fit.x)
            choices.append(dict(power=val,s=float(fit.x[0]%self.L),u=float(fit.x[1]),gradient=g.tolist(),success=bool(fit.success)))
        chosen=min(choices,key=lambda z:z["power"])
        ap=np.sum((self.extra-a)**2,axis=1)-2*self.q
        lowest=min(chosen["power"],float(np.min(ap)))
        return dict(original=chosen,auxiliary_powers=ap.tolist(),theta=lowest),choices
    def pair_point(self,s,j,upper,branch,theta=None):
        u=self.w if upper else -self.w
        p,cs,cu,_=self.at(s,u);d=self.extra[j]-p
        dp=d-cs*(d@cs)/(cs@cs)
        A=(d@d+2*(self.r*self.r-self.q[j]))/2
        if dp@dp<1.e-16:return None
        v0=A*dp/(dp@dp)
        theta=self.theta if theta is None else theta
        rem=2*self.r*self.r+theta-v0@v0
        if rem<=0:return None
        direction=np.cross(cs,dp);direction/=np.linalg.norm(direction)
        v=v0+branch*np.sqrt(rem)*direction;a=p+v
        lam=np.clip((v@d)/(d@d),0.,1.)
        half_gap=np.sum((v-lam*d)**2)-2*theta
        return dict(s=float(s%self.L),auxiliary=int(j),upper=bool(upper),branch=int(branch),theta_requested=float(theta),
                    dual=a.tolist(),segment_projection=float(lam),low_gradient_gap=float(half_gap),
                    boundary_one_sided=float(v@cu*(1 if upper else -1)),
                    original_point=p.tolist(),tangent_orthogonality=float(v@cs),
                    equal_power_error=float((np.sum((a-self.extra[j])**2)-2*self.q[j])-theta))
    def inspect_pair(self,pair):
        if pair is None:return None
        a=np.array(pair["dual"]);nearest,_=self.nearest(a)
        pair["actual_all_generator_minimum"]=nearest
        pair["active_power_gap"]=float(pair["theta_requested"]-nearest["theta"])
        pair["numerically_relevant"]=(pair["boundary_one_sided"]>=-1.e-9 and pair["active_power_gap"]<1.e-8)
        return pair

def main(args):
    start=perf_counter_ns();cfg=json.loads(Path(args.config).read_text())
    geo=Physical(args);records=[];out=dict(identity=cfg["identity"],source_sha256=sha(__file__),
        actual_inputs=geo.core.addr,source_frontier_return=cfg["frontier_summary_sha256"],
        repeated_global_cover=0,repeated_rays=0,points=records,
        approximate_interpolation_scope="Actual cubic interpolants of directed true cloud nodes; no directed C2 enclosure is claimed",
        exact_target_from_support=geo.core.sup["exact_D_upper"])
    result=Path(args.output);result.parent.mkdir(parents=True,exist_ok=True)
    def save():
        out["science_ns"]=perf_counter_ns()-start
        result.write_text(json.dumps(out,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n")
    allpairs=[];probed=[]
    for b in cfg["actual_unresolved_examples"]:
        a=(np.array(b[:3],float)+np.array(b[3:],float))/(2*(1<<22))
        actual,_=geo.nearest(a)
        s=actual["original"]["s"];j=int(np.argmin(actual["auxiliary_powers"]));upper=actual["original"]["u"]>0
        row=dict(integer_box=b,dual=a.tolist(),actual=actual,pairs=[])
        for branch in (-1,1):
            pair=geo.pair_point(s,j,upper,branch)
            row["pairs"].append(geo.inspect_pair(pair))
        records.append(row);save()
        # Search each newly identified local branch once; the returned boxes
        # can be adjacent points on the same branch.
        if any(j==jj and upper==uu and abs(((s-ss+geo.L/2)%geo.L)-geo.L/2)<geo.L/80 for ss,jj,uu in probed):
            continue
        probed.append((s,j,upper))
        for branch in (-1,1):
            def objective(z):
                p=geo.pair_point(float(z),j,upper,branch)
                if p is None:return 100.
                return p["low_gradient_gap"]+100*max(0.,-p["boundary_one_sided"])
            fit=minimize_scalar(objective,bounds=(s-geo.L/80,s+geo.L/80),method="bounded",
                 options=dict(xatol=2.e-11,maxiter=120))
            pair=geo.inspect_pair(geo.pair_point(float(fit.x),j,upper,branch))
            if pair is not None:
                pair["local_optimizer_success"]=bool(fit.success)
                allpairs.append(pair)
        out["new_local_pair_extrema"]=allpairs;save()
    # Diagnostic finite differences use the same physical interpolated centers.
    sample=records[0]["actual"]["original"]
    s,u=sample["s"],sample["u"];p,ds,du,_=geo.at(s,u)
    check=[]
    for step in (geo.L/2**17,geo.L/2**18):
        cs=(geo.at(s+step,u)[0]-geo.at(s-step,u)[0])/(2*step)
        cu=(geo.at(s,u+step)[0]-geo.at(s,u-step)[0])/(2*step)
        check.append(dict(step=step,s_error=float(np.linalg.norm(cs-ds)),u_error=float(np.linalg.norm(cu-du))))
    out["same_position_derivative_checks"]=check
    out["status"]="finished new numerical local active geometry probes; no continuum reach assertion"
    save();print("ACTUAL_EDGE_AUXILIARY_PROBE "+json.dumps(out,sort_keys=True,allow_nan=False),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for key in ("cloud","finite-archive","core-return","spec","support-return","material-return","config","output"):
        ap.add_argument("--"+key,required=True)
    main(ap.parse_args())
