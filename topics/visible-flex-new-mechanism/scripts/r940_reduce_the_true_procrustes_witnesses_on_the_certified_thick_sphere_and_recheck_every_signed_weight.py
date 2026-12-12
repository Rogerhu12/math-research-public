"""Compress the actual signed certificates before assigning a full marked annulus."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog, minimize
from flint import arb,ctx
import r940_certify_the_marked_endpoints_and_actual_normal_tube_after_two_global_normal_circulation_steps as ends

tube,parent,dy=ends.tube,ends.parent,ends.dy


def values(x,y,w,sign):
    # w is nonnegative and normalized at every accepted candidate.
    w=w / w.sum()
    a=x-w@x; b=y-w@y
    U,sv,Vh=np.linalg.svd((w[:,None]*b).T@a)
    Q=U@np.diag([1.,1.,sign*np.linalg.det(U@Vh)])@Vh
    residual=np.sum((b-a@Q.T)**2,axis=1)
    return w@residual,residual


def compress(x,y,w,seed):
    w=w/w.sum()
    F=np.column_stack((np.ones(len(x)),x,y,(x[:,:,None]*y[:,None,:]).reshape(-1,9),
                       np.sum(x*x+y*y,axis=1)))
    features=(F/np.maximum(1.,abs(F).max(axis=0))).T
    keep=w>0
    q=linprog(np.random.default_rng(seed).normal(size=keep.sum()),A_eq=features[:,keep],b_eq=features@w,
              bounds=(0,None),method='highs')
    assert q.success
    v=np.zeros(len(w)); v[keep]=q.x
    assert np.count_nonzero(v>1e-9)<=17 and abs(features@v-features@w).max()<1e-7
    return v/v.sum()


def optimize(x,y,ids,signs):
    n=len(ids); a=x[ids];b=y[ids]
    def constraint(z):
        return np.array([values(a,b,z[:n],k)[0]-z[-1] for k in signs])
    def jac(z):
        rows=[]
        for sign in signs:
            e,res=values(a,b,z[:n],sign)
            rows.append(np.r_[(res-e)/max(z[:n].sum(),1e-15),-1.])
        return np.asarray(rows)
    obj=np.r_[np.zeros(n),-1.]
    result=minimize(lambda z:obj@z,np.r_[np.full(n,1/n),0.],jac=lambda z:obj,method='SLSQP',
        bounds=[(0.,1.)]*n+[(0.,100.)],
        constraints=[dict(type='eq',fun=lambda z:z[:n].sum()-1,jac=lambda z:np.r_[np.ones(n),0.]),
                     dict(type='ineq',fun=constraint,jac=jac)],
        options=dict(ftol=5e-12,maxiter=200))
    w=np.maximum(result.x[:n],0.);w/=w.sum()
    return min(values(a,b,w,k)[0] for k in signs),w


def shrink(x,y,start,signs,lower):
    ids=np.array(sorted(set(int(i) for i in start)))
    value,w=optimize(x,y,ids,signs)
    if value<=lower**2:return None
    while len(ids)>3:
        tests=[]
        for j in np.argsort(w):
            q=np.delete(ids,j);score,v=optimize(x,y,q,signs)
            if score>lower**2:
                tests.append((score,q,v))
                if w[j]<1e-7:break
        if not tests:break
        value,ids,w=max(tests,key=lambda item:item[0])
    out=np.zeros(len(x));out[ids]=w
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    def get(pattern):return np.load(next(root.rglob(pattern)))
    original=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    updated=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ep=json.loads((root/'original-six-step-geometry'/'directed-two-ends-and-the-positive-polynomial-material-map.json').read_text())
    P=updated['physical'];axes=original['axes']
    assert np.array_equal(frozen['physical'],updated['original']) and np.array_equal(frozen['axes'],axes)
    assert np.array_equal(P[0],frozen['physical'][0]) and np.any(P[1:]!=frozen['physical'][1:])
    assert len(P)==5 and len(updated['directions'])==2
    S=tube.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    F=np.moveaxis(S[:,:,:len(P)],2,0);(a0,m0),_,_=tube.initial.price.true_moments(S[:,:,-1])
    ref=m0*m0-4*arb.pi()*a0;off=dy(float(bal['offset']))+dy(float(frozen['offset']))
    ends=[]
    for i in (0,1):
        (a,m),_,_=tube.initial.price.true_moments(F[i])
        scale=(ref/(m*m-4*arb.pi()*a)).sqrt();d=off+(m0-scale*m)/(4*arb.pi());ends.append((scale,d))
    previous=json.loads(next(root.rglob('changed-normal-world-signed-endpoints.json')).read_text())
    assert all(previous['passes']) and previous['diameter_upper'][0] < 7.09976557
    D0=dy(float(previous['diameter_upper'][0]))
    # Identical stored material field, including its literal rounded terminal polynomial.
    cc=frozen['field'][1];bank=parent.angular.polynomials(int(np.sqrt(len(cc)))-1);coef=[[dy(v) for v in row] for row in cc]
    rays=[parent.initial.e.unit([dy(y) for y in x]) for x in frozen['marked']];ax=[[dy(v) for v in x] for x in axes]
    c0,c1=[[dy(y) for y in z] for z in P[:2]]
    XX=[parent.angular.exact_position(x,c0,ax,*ends[0]) for x in rays]
    YY=[parent.angular.exact_position(parent.angular.mapped(x,coef,bank),c1,ax,*ends[1]) for x in rays]
    X=np.array([[float(a.mid()) for a in z] for z in XX])
    Y=np.array([[float(a.mid()) for a in z] for z in YY])
    raw=frozen['weights']; active=np.any(raw>0,axis=0);orig=np.flatnonzero(active)
    x,y=X[active],Y[active]
    required=3*D0.upper()/10
    lower=float(required)+cfg['reserve']
    candidates=[]; both=[]
    for seed in range(cfg['seeds']):
        car=[compress(x,y,w[active],seed+911*k) for k,w in enumerate(raw)]
        starts=[np.flatnonzero(w>1e-10) for w in car]
        each=[shrink(x,y,s,[k],lower) for s,k in zip(starts,(1,-1))]
        each=[w if a is None else a for w,a in zip(car,each)]
        candidates.append(each)
        if seed<cfg['joint_starts']:
            q=shrink(x,y,np.union1d(*starts),[1,-1],lower)
            if q is not None:both.append([q,q]);candidates.append([q,q])
        print('REAL SUPPORT COMPRESSION',seed,[len(s) for s in starts],
              [np.count_nonzero(w) for w in each],min(np.count_nonzero(np.any(v,axis=0)) for v in candidates),flush=True)
    for ix,choice in enumerate(sorted(candidates,key=lambda v:np.count_nonzero(np.any(v,axis=0)))):
        weights=np.zeros_like(raw);weights[:,active]=choice
        signs=[tube.initial.price.signed(XX,YY,w,sg) for w,sg in zip(weights,(1,-1))]
        if not all(x>required for x in signs):continue
        keep=np.flatnonzero(np.any(weights>0,axis=0))
        np.savez_compressed(out/'sparse-directed-two-step-marked-physical-witnesses.npz',indices=keep,
            material=frozen['marked'][keep],weights=weights[:,keep],full_weights=weights)
        info=dict(count=len(keep),old_count=len(orig),per_sign=[np.count_nonzero(w).item() if hasattr(np.count_nonzero(w),'item') else int(np.count_nonzero(w)) for w in weights],
                  same_weights=bool(np.array_equal(weights[0],weights[1])),marks=keep.tolist(),signs=[str(w) for w in signs],required=str(required))
        print('DIRECTED SPARSE FULL-WORLD WITNESSES',info,flush=True)
        (out/'directed-sparse-world-motion-witnesses.json').write_text(json.dumps(info))
        return
    raise RuntimeError('finite sparse suggestions did not pass the true interval Procrustes test')


if __name__=='__main__':
    main()
