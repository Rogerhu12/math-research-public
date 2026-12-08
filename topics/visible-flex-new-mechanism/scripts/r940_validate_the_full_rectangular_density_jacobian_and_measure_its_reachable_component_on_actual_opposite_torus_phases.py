"""Check the complete physical Jacobian against actual independent directions before the multi-time constrained Gauss-Newton solve."""
from pathlib import Path
import json
import numpy as np
from harmonic_world import grid
from density_mob import Family
from class_reserve import interp
import normal_density as n
import free_harmonic_density as fd
import density_jac as dj

def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    par=np.load(root/'geometry-reserved-canonical-conformal-controls.npz');ct,cc,cap=par['times'],par['coeff'],float(par['diameter_cap'])
    real=np.load(root/'true-period-projected-normal-world-density-controls.npz');ts=real['times']
    fam=Family(root);ref=None;rng=np.random.default_rng(1084351);allj=[];ells=[];tests=[];points=grid(39,45,.317).reshape(-1,2)
    for t in [0.,.5,1.]:
        pars=interp(t,ct,cc);st,ref=n.inputs(fam,pars,t,(55,63),(65,73),points,cap,ref)
        h=.30*interp(t,ts,real['normal']);shift=interp(t,ts,real['shifts'])
        d=fd.HarmonicSamples(st,h,shift,points);J=dj.columns(d,6);allj.append(J);ells.append(d.ell)
        v=rng.normal(size=J.shape[1]);v/=np.linalg.norm(v)
        f=rng.normal(size=len(points));f/=np.linalg.norm(f)
        lhs=d.adjoint(f)@v;rhs=f@(J@v)
        err=abs(lhs-rhs);best=1e50;steps=[]
        for eps in [2e-5,5e-6]:
            x=[fd.HarmonicSamples(st,h+a*eps*v[:-2],shift+a*eps*v[-2:],points).ell for a in [-1,1]]
            actual=(x[1]-x[0])/(2*eps)
            e=float(np.max(abs(actual-J@v)));best=min(best,e);steps.append(e)
        if err>2e-7 or best>8e-5:raise ArithmeticError(('full rectangular physical-density Jacobian',t,err,steps))
        sv=np.linalg.svd(J/len(J)**.5,compute_uv=False)
        tests.append([t,err,steps,float(sv[0]),float(sv[-1]),int(sum(sv>sv[0]*1e-6))])
    Z=np.zeros_like(allj[0]);A=np.vstack([np.hstack([-allj[0],allj[1],Z]),np.hstack([-allj[0],Z,allj[2]])])
    difference=np.r_[ells[1]-ells[0],ells[2]-ells[0]]
    U,S,V=np.linalg.svd(A,full_matrices=False);rows=[]
    for cutoff in [1e-3,1e-5,1e-7]:
        k=S>S[0]*cutoff;co=U[:,k].T@difference
        res=difference-U[:,k]@co
        rows.append([cutoff,int(k.sum()),float(np.linalg.norm(res)/np.linalg.norm(difference)),float(np.max(abs(res))),
                     float(np.max(abs(V[k].T@(co/S[k]))))])
    report=dict(points=len(points),joint_rows=len(difference),joint_columns=A.shape[1],phase_checks=tests,
                baseline_peak=float(np.max(abs(difference))),linearized_response=rows)
    np.savez_compressed(out/'real-three-phase-harmonic-density-jacobians-and-fields.npz',world_times=[0.,.5,1.],canonical_points=points,operators=allj,logdensity=ells)
    (out/'actual-coupled-density-jacobian-validation.json').write_text(json.dumps(report))
    print('true canonical density Jacobian and unconstrained tangent image',report,flush=True)
if __name__=='__main__':main()
