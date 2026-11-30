"""Refine the paid positive Darboux ray on the same R924 metric with a fourth-order SE(3) step."""
from fractions import Fraction
from pathlib import Path
import hashlib
import io
import json
import zipfile
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy.optimize import least_squares
from r938_registered_darboux_shooting_and_true_enneper_frames import (
    Model, L, EPS, LIMIT, SCALE, hard, hard_pose, gram_radius, smooth, physical, F1, P1)

OUT = Path('refined-darboux')
PARENT_SHA = 'f8624f2470a4fab4953c9e4b60b6f06bc745aa72a08f98f59a5afbb27cdb5038'


def inputs(points, n, knots):
    s = np.asarray(points)
    model = SimpleNamespace(n=n, sign=1)
    model.K = gram_radius(s)[3]
    model.floor = np.hypot(model.K, 1.e-8) / LIMIT
    ramps = [1-smooth((d-EPS)/.055) for d in (s, L-s)]
    model.W = BSpline.design_matrix(s/L, knots, 3).toarray()
    model.W *= ((1-ramps[0])*(1-ramps[1]))[:, None]
    model.offset = np.zeros_like(s)
    for side, ramp in enumerate(ramps):
        r = hard(s, bool(side))
        ab = 2/((SCALE if side else 1.)*(1+r*r)**2)
        lower = np.hypot(ab**2, 1.e-8)/LIMIT
        p = (ab-lower)/(LIMIT-lower)
        model.offset += ramp*np.log(p/(1-p))
    model.angle_base = np.full_like(s, np.pi/2)
    return model


class Fourth:
    def __init__(self, radial, n=16):
        self.n, self.sign = n, 1
        knots = np.r_[np.zeros(4), np.linspace(0.,1.,n-2)[1:-1], np.ones(4)]
        unit_cuts = {Fraction(i,radial) for i in range(radial+1)}
        unit_cuts.update(Fraction(i,n-3) for i in range(n-2))
        cuts = {Fraction(47,40)*u: float(Fraction(47,40)*u) for u in unit_cuts}
        ee,dd,span=Fraction(1,2048),Fraction(11,200),Fraction(47,40)
        for exact,actual in ((ee,EPS),(2*ee,2*EPS),(ee+dd,EPS+.055),
                    (span-ee-dd,L-(EPS+.055)),(span-2*ee,L-2*EPS),(span-ee,L-EPS)):
            cuts[exact]=actual
        self.edges = np.asarray([cuts[t] for t in sorted(cuts)])
        self.ds = np.diff(self.edges)
        self.s = (self.edges[:-1]+self.edges[1:])/2
        self.mid = inputs(self.s,n,knots)
        self.K = self.mid.K
        self.gauss = [inputs(self.s+sgn*self.ds*np.sqrt(3)/6,n,knots) for sgn in (-1,1)]
        self.engine = SimpleNamespace(ds=np.repeat(self.ds/2,2),
            K=np.zeros(2*len(self.s)), exact_edges={}, cached=None,
            coefficients=self.stages)
        for i,(x,y) in enumerate(zip(self.edges[:-1],self.edges[1:])):
            right = x>=L-EPS
            if not right and y>EPS:continue
            m = (x+y)/2
            for j,(lo,hi) in enumerate(((x,m),(m,y))):
                p,f = hard_pose(lo,right);q,g = hard_pose(hi,right)
                self.engine.exact_edges[2*i+j] = f.T@g, f.T@(q-p)
        self.cached=None

    def stages(self,c):
        aa,bb = (Model.coefficients(m,c) for m in self.gauss)
        # For Y'=Y A, the earlier node has positive larger weight in the first exponential.
        wa,wb = .5+np.sqrt(3)/3,.5-np.sqrt(3)/3
        def pair(a,b):
            return np.stack((wa*a+wb*b,wb*a+wa*b),axis=1).reshape((-1,)+a.shape[1:])
        return tuple(pair(a,b) for a,b in zip(aa,bb))

    def integrate(self,c):
        if self.cached is not None and np.array_equal(self.cached[0],c):return self.cached[1]
        data = dict(Model.integrate(self.engine,c))
        data['positions'] = data['positions'][::2]
        data['frames'] = data['frames'][::2]
        k,o,a,_,_,p,b = Model.coefficients(self.mid,c)
        data.update(k=k,omega=o,angular_second=a,principal_large=p,principal_other=b,
                    gauss_error=k*a-o*o-self.K)
        self.cached = (c.copy(),data)
        return data


def pose(m,c):
    a=m.integrate(c);p=a['positions'][-1];f=a['frames'][-1]
    j=a['jacobian'];df=j[3:].T.reshape(len(c),3,3)/.38
    delta=F1.T@f
    def skew(v):
        return np.stack((v[...,2,1]-v[...,1,2],v[...,0,2]-v[...,2,0],v[...,1,0]-v[...,0,1]),axis=-1)/2
    return np.r_[p-P1,skew(delta)],np.vstack((j[:3],skew(F1.T@df).T)),float(np.trace(delta))


def main():
    OUT.mkdir(exist_ok=True)
    raw=Path('axis-parent.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==PARENT_SHA
    with zipfile.ZipFile(io.BytesIO(raw)) as bundle:
        best=json.loads(bundle.read('best-independent-fine.json'))
    c=np.array(best['control'])
    assert len(c)==32 and best['positive_principal_branch']==1 and best['n']==16
    assert hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()==best['q_sha']
    history=[]
    scales=[(192,768),(384,1536),(768,3072)]
    for stage,(nodes,check_nodes) in enumerate(scales):
        m=Fourth(nodes);initial,j,initial_trace=pose(m,c)
        if initial_trace<=2:raise ValueError('outside the near-identity endpoint chart')
        _,_,perm=qr(j,mode='economic',pivoting=True);cols=np.sort(perm[:6])
        svals=np.linalg.svd(j[:,cols],compute_uv=False)
        if not np.isfinite(svals).all() or svals[-1]<=1.e-12:raise ValueError('rank-six shooting unresolved')
        anchor=c.copy()
        probe=np.sin(np.arange(6)+.51);probe/=np.linalg.norm(probe);eps=2.e-6
        def extend(x):
            t=anchor.copy();t[cols]=x;return t
        def evalx(x):
            r,J,tr=pose(m,extend(x))
            if tr<2:raise ValueError('endpoint chart lost')
            return r,J[:,cols]
        plus=evalx(c[cols]+eps*probe)[0];minus=evalx(c[cols]-eps*probe)[0]
        debit=float(np.max(np.abs((plus-minus)/(2*eps)-j[:,cols]@probe)))
        if not np.isfinite(debit) or debit>3.e-6:raise ValueError('signed numerical derivative failed')
        fit=least_squares(lambda x:evalx(x)[0],c[cols],jac=lambda x:evalx(x)[1],
                    xtol=1.e-14,gtol=1.e-14,ftol=1.e-14,max_nfev=24)
        c=extend(fit.x)
        coarse,coarse_j,ct=pose(m,c)
        fine=Fourth(check_nodes);rv,jv,tr=pose(fine,c)
        if min(ct,tr)<=2:raise ValueError('endpoint half-turn ambiguity')
        metrics=physical(fine,fine.integrate(c),c)
        record=dict(stage=stage,coarse_nodes=nodes,independent_nodes=check_nodes,
             starting_six=initial.tolist(),columns=cols.tolist(),singular_values=svals.tolist(),
             signed_derivative_debit=debit,nfev=fit.nfev,coarse=coarse.tolist(),
             independent_six=rv.tolist(),jacobian_grid_debit=float(np.max(abs(jv[:,cols]-coarse_j[:,cols]))),
             independent_position=metrics['endpoint_position_norm'],independent_frame=metrics['endpoint_frame_norm'],
             worst_ordered_pair=metrics['sampled_ordered_normal_ratio'],bad_ordered_pairs=metrics['violating_ordered_pairs'],
             principal_bound=metrics['maximum_sampled_principal'],q_sha=metrics['q_sha'],
             controls=c.tolist(),verified_continuous_root=False,full_surface=False)
        history.append(record)
        (OUT/'iterations.json').write_text(json.dumps(history,allow_nan=False)+'\n')
        np.savez_compressed(OUT/('stage-'+str(stage)+'.npz'),controls=c,
                edges=fine.edges,positions=metrics['position'],frames=metrics['frame'],endpoint_J=jv,
                principal=fine.integrate(c)['principal_large'],other=fine.integrate(c)['principal_other'])
        print('R938_REFINED_RAY',json.dumps(record,allow_nan=False),flush=True)


if __name__=='__main__':main()
