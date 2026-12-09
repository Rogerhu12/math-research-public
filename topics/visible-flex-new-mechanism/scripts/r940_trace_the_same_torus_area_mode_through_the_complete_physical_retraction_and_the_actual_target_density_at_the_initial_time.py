"""Trace the active physical and intrinsic complex coefficient separately along the actual nonlinear direction through the initial torus."""
from pathlib import Path
import hashlib
import numpy as np
from joint_curved_target import JointTrial
from canonical_joint_normal import at_coeff,moment,K,B,report
from actual_target_moments import integral_enclosures,midpoint
from return_jets import PeriodAreaReturn,Retract,invariants
import geometry as E


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=JointTrial(p);d=f.field;m=np.load(p/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz')
    c=f.source['density_coefficients'];k=f.source['density_frequencies'];v=d['density_increment']
    ix=int(np.flatnonzero((K==[1,-1]).all(axis=1))[0]);scale=m['scale'][ix]
    W=f.parent.jets(0.,f.work);Z=f.parent.jets(0.,f.held)
    b=at_coeff(0.,d['times'],d['xyz']);fieldsha=hashlib.sha256(np.ascontiguousarray(b).tobytes()).hexdigest()
    p0=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73));goal=p0.target.copy()
    sd=E.Basis(f.held,*f.shape,2).jets(b);wd=f.work_basis.jets(b)
    explicit=E.Basis(f.work,*b.shape[:2],2).jets(b)
    independent_hodge_difference=float(np.max(abs(explicit-wd)))
    t0=m['target'][ix];pbase=m['physical'][0,ix]
    tc=(m['target_derivative']@v)[ix];ref=[0.0016960954100397295,0.0016973595054060745,0.0017011954585569187,
            0.0017117595758162389,0.0017405834981596801];steps=[0.,1/32,.125,.375,1.]
    rows=[]
    for h in [-1.e-4,0.,.0001,.001,.003,.008,1/64,1/32,.125,.375,1.]:
        if h:
            p0.target=goal+h*d['shared_period_area_increment'];rc,res,_=p0.return_to_target(W+h*wd,B,1.)
            zz=Retract(Z+h*sd,B,1.).apply(rc)
        else:zz=Z;rc=np.zeros(6)
        P=moment(invariants(zz,(77,89))[1])[ix]
        E1,_,_=integral_enclosures(k,c+h*v,[(1,-1)])
        C=midpoint(E1[1,-1]);ds=abs(abs(P)-abs(C))/scale
        a=dict(h=h,physical=[P.real,P.imag],intrinsic=[C.real,C.imag],scaled_amplitude=float(ds),
               partial_physical=float((abs(P)-abs(pbase))/scale),partial_intrinsic=float((abs(C)-abs(t0))/scale),
               affine_return=rc.tolist(),old_112_reference=(ref[steps.index(h)] if h in steps else None))
        rows.append(a)
    a0=rows[1];C=lambda pair:complex(*pair);M=lambda a,s:C(a[s])
    dd=(M(rows[2],'intrinsic')-M(rows[0],'intrinsic'))/(2.e-4)
    dp=(M(rows[2],'physical')-M(rows[0],'physical'))/(2.e-4)
    ans=dict(source_fieldhash=fieldsha,mode=K[ix].tolist(),index=ix,scale=scale,held_shape=f.shape,
             workspace_difference=independent_hodge_difference,central_raw_physical=[dp.real,dp.imag],
             central_raw_target=[dd.real,dd.imag],analytic_target=[tc.real,tc.imag],target_derivative_error=abs(dd-tc),
             maximum_difference_from_the_already_saved_112_phase_run=max(abs(v['scaled_amplitude']-v['old_112_reference'])
             for v in rows if v['old_112_reference'] is not None),rows=rows)
    report(out,'one-active-torus-time-and-mode-with-separate-physical-and-intrinsic-contributions.json',ans)
    print('direct active initial phase torus response',ans,flush=True)


if __name__=='__main__':main()
