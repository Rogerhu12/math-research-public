"""Phase snapshots and independent chart-basis transfer checks for q151."""
import hashlib
import inspect
import numpy as np


LEGACY_PATH_SHA='3ab419cf85328fa552002e8fb0aeb0ccbb15071d04de297b036dbd0548875eef'
LEGACY_SOLVER_CLASS_SHA='9c577a532e796d361ea672679247fb520735ade4acef94eadfbdfa904e2d407d'


def unchanged_legacy_solver(cls):
    return hashlib.sha256(inspect.getsource(cls).rstrip().encode()).hexdigest()==LEGACY_SOLVER_CLASS_SHA


def phase_angles(step):
    if not np.isfinite(step) or step<=0 or step>180 or abs(180/step-round(180/step))>1.e-9:
        raise ValueError('phase snapshot spacing must evenly divide the 180-degree period')
    return [float(step*j) for j in range(1,round(180/step))]


def sampler_audit(s,require=True):
    """Verify every normalized extra field across independent and global chart evaluation."""
    numerator=np.zeros(len(s.enrichment))
    denominator=np.zeros(len(s.enrichment))
    adjoint=0.
    rng=np.random.default_rng(124)
    u=np.unique(np.linspace(0,s.grid.nt-1,min(s.grid.nt,11),dtype=int))
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            same=np.flatnonzero((s.grid.side==side)&((s.grid.dq<0)==(chart=='shoulder')))
            q=same[np.unique(np.linspace(0,len(same)-1,min(len(same),4),dtype=int))]
            view=s.sample(chart,s.grid.q[q],s.grid.u[u],side)
            for i,(actual,original) in enumerate(zip(view.basis.extra,s.basis.extra)):
                expected=original[:,q][:,:,u]
                numerator[i]+=np.sum((actual-expected)**2)
                denominator[i]+=np.sum(expected**2)
            v=rng.normal(size=s.size)
            probe=view.basis.apply(v)
            f=rng.normal(size=probe.shape)
            a=float(view.jet_adjoint(f)@v)
            b=float(np.vdot(f,probe))
            adjoint=max(adjoint,abs(a-b)/max(1.,abs(a),abs(b)))
    errors=np.sqrt(numerator/np.maximum(denominator,1.e-30))
    i=int(np.argmax(errors))
    result=dict(max_individual_extra_relative=float(errors[i]),worst_enrichment=s.enrichment[i],
                force_adjoint_relative=adjoint,tolerance=1.e-7,
                passed=bool(max(float(errors[i]),adjoint)<1.e-7))
    if require and not result['passed']:
        raise ValueError('Independent phase chart transfer failed: '+str(result))
    return result
