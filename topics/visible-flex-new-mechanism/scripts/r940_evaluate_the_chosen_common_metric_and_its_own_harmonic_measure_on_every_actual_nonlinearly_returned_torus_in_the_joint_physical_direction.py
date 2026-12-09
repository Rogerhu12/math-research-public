"""Price all physical gates and the same intrinsic metric's measured harmonic spectrum on every new state."""
from pathlib import Path
import numpy as np
from joint_curved_target import JointTrial
from canonical_joint_normal import report
from actual_target_moments import integral_enclosures,midpoint,closure_bounds,align


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    F=JointTrial(p)
    f=F.field
    if 'target_harmonic_translation_increment' not in f:raise ArithmeticError('incorrect source direction')
    ts=np.unique(np.r_[F.original['time'],f['times'],(np.arange(19)+.249)/19])
    steps=(0.,1/32,.125,.375,1.)
    records=F.price(ts,steps,out)
    m=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    src=F.source;K=m['k'];s=m['scale']
    for i,h in enumerate(steps):
        a=np.load(out/f'actual-complete-local-torus-world-step-{i}.npz')
        coeff=src['density_coefficients']+h*f['density_increment']
        E,Z,proof=integral_enclosures(src['density_frequencies'],coeff,K)
        C=np.array([midpoint(E[tuple(k)]) for k in K])
        v=f['target_harmonic_translation_base']+h*f['target_harmonic_translation_increment']
        v=np.unwrap(2*np.pi*v,axis=0)/(2*np.pi)
        v=np.column_stack([np.interp(ts,f['target_harmonic_time'],v[:,j]) for j in range(2)])
        P=a['moments'];upper=[];lower=[];trial=[];beta=[]
        for j,z in enumerate(P):
            uv,bb=align(z,C,K,s,[v[j],a['shift'][j],beta[-1] if j else np.zeros(2)])
            upper.append(uv);beta.append(bb)
            low,_=closure_bounds(z,C,s,K);lower.append(low)
            trial.append(float(np.max(abs(z*np.exp(2j*np.pi*K@v[j])-C)/s)))
        if max(lower)>max(upper)+1e-10:raise ArithmeticError('alignment of actual geometric target failed')
        r=records[i];r['true_metric_measure']=[max(lower),max(upper)]
        r['predicted_translations_true_upper']=max(trial)
        print('actual co-designed target measure geometric comparison',h,r['registered_global_target_error'],
            r['geometry'],max(lower),max(upper),max(trial),r['explicit_positive_measure_upper'],flush=True)
        np.savez_compressed(out/f'actual-chosen-torus-metric-moments-and-physical-upper-and-lower-{i}.npz',
            times=ts,frequencies=K,center=C,intervals=np.asarray([E[tuple(k)] for k in K]),normalizer=Z,
            physical=P,translations=beta,predicted_translation=v,upper=upper,lower=lower)
    obj=dict(times=len(ts),material_sites=len(F.registered),geometric_sites=len(F.geom),certificates=F.certificates,rows=records)
    report(out,'whole-joint-nonlinear-physical-and-intrinsic-torus-results.json',obj)
    report(out,'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json',
        dict(time_count=len(ts),true_material_points=len(F.registered),true_geometry_points=len(F.geom),rows=records))


if __name__=='__main__':main()
