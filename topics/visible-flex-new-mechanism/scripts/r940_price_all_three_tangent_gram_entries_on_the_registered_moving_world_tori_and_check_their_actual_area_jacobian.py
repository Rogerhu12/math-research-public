"""Check actual registered world metrics and the density derivative on the exchanged physical fields."""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
from harmonic_world import grid
from density_mob import Family
from class_reserve import interp
from free_density_world import local
from real_chart import RealWorldSamples,price_metric
from real_jac import columns
import normal_density as n


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    source=np.load(p/'exchanged-time-physical-normal-density-coefficients.npz')
    seed=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
    T,C=source['times'],source['coefficients'];cap=float(source['diameter_cap'])
    fam=Family(p);rng=np.random.default_rng(971682);fd=[];phase=None
    z=grid(39,45,.217).reshape(-1,2)
    for t in (0.,.5,1.):
        pars=interp(t,seed['times'],seed['coeff'])
        st,phase=n.inputs(fam,pars,t,(55,63),(39,45),z,cap,phase)
        v=local(C,T,t);sample=RealWorldSamples(st,v[:-2],st.shift+v[-2:],z)
        j=columns(sample,6)
        for _ in range(2):
            d=rng.normal(size=len(v));d/=np.linalg.norm(d)
            w=rng.normal(size=len(z));w/=np.linalg.norm(w)
            rhs=j@d;tr=abs(w@rhs-sample.adjoint(w)@d)
            errors=[]
            for h in (2e-5,5e-6):
                sl=[]
                for sign in (-1.,1.):
                    a=v+sign*h*d
                    sl.append(RealWorldSamples(st,a[:-2],st.shift+a[-2:],z).ell)
                errors.append(float(np.max(abs((sl[1]-sl[0])/(2*h)-rhs))))
            fd.append([t,float(tr),errors]);print('actual registered tangent test',fd[-1],flush=True)
            if tr>3e-7 or min(errors)>8e-5:raise ArithmeticError(('actual full world tangent differential',fd[-1]))
    phase=None;rows=[];records=[];old=[]
    tt=np.unique(np.r_[T,np.arange(99)/98])
    z=grid(61,67,.271).reshape(-1,2)
    for t in tt:
        pars=interp(t,seed['times'],seed['coeff'])
        st,phase=n.inputs(fam,pars,float(t),(85,95),(37,43),z,cap,phase)
        v=local(C,T,t);ss=RealWorldSamples(st,v[:-2],st.shift+v[-2:],z)
        # Evaluate the interpolated log-density used by the preceding search at precisely the same inverse point.
        from harmonic_world import wrapcoef
        raw=np.log(ss.o.density/np.linalg.det(ss.o.D)/ss.o.density.mean())
        interpolated=ss.b.jets(wrapcoef(raw,*st.sh))[:,0,0]
        old.append(interpolated)
        rows.append(SimpleNamespace(phase=SimpleNamespace(ref=phase),ell=ss.ell,worldG=ss.worldG))
        records.append([float(np.min(np.linalg.det(ss.DU))),ss.herr,float(np.max(abs(ss.ell-interpolated)))])
    report=price_metric(rows);report.update(times=len(tt),points=len(z),audits=fd,
        min_chart=float(np.min(np.array(records)[:,0])),max_harmonic_residual=float(np.max(np.array(records)[:,1])),
        prior_log_interpolation_error=float(np.max(np.array(records)[:,2])))
    np.savez_compressed(out/'entire-actual-pulled-world-gram-and-its-common-center.npz',times=tt,
        z=z,G=np.array([s.worldG for s in rows]),ell=np.array([s.ell for s in rows]),old_log=old,chart=records)
    (out/'whole-registered-world-tangent-metrics-and-differentials.json').write_text(json.dumps(report))
    print('all three world Gram entries in the actual marked lifted material map',report,flush=True)
if __name__=='__main__':main()
