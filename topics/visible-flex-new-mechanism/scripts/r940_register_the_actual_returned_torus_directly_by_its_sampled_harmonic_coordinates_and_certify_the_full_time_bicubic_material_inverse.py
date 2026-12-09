"""Use a genuine whole-time material atlas fitted to the actual physical harmonic coordinates; test the chosen comparison density in that atlas."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.ndimage import spline_filter
from return_jets import invariants
from canonical_joint_normal import material,report
from coupled_physical_world import CoupledPhysicalWorld
from shared_covector import signed
from entire_target_chart import TargetChart


Q=2**22


def cubic(t):
    b=np.stack([(1-t)**3, 3*t**3-6*t*t+4, -3*t**3+3*t*t+3*t+1, t**3],axis=1)/6.
    d=np.stack([-(1-t)**2/2,1.5*t*t-2*t,-1.5*t*t+t+.5,.5*t*t],axis=1)
    return b,d


def values(c,z):
    n,m=c.shape[:2];f=z*np.array([n,m]);ij=np.floor(f).astype(int)
    a,ax=cubic(f[:,0]-ij[:,0]);b,by=cubic(f[:,1]-ij[:,1])
    u=z.copy();D=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
    for i in range(4):
        for j in range(4):
            v=c[(ij[:,0]+i-1)%n,(ij[:,1]+j-1)%m]
            u+=(a[:,i]*b[:,j])[:,None]*v
            D[:,:,0]+=(n*ax[:,i]*b[:,j])[:,None]*v
            D[:,:,1]+=(m*a[:,i]*by[:,j])[:,None]*v
    return u,D


def derivative_boxes(c):
    n,m=c.shape[:2];ds=[]
    for d,N in ((0,n),(1,m)):
        dif=N*(c-np.roll(c,1,axis=d))
        offsets=[(i,j) for i in (range(3) if d==0 else range(-1,3))
                 for j in (range(-1,3) if d==0 else range(3))]
        x=[np.roll(dif,(-i,-j),axis=(0,1)) for i,j in offsets]
        ds.append((np.minimum.reduce(x),np.maximum.reduce(x)))
    return np.stack([s[0] for s in ds],axis=-1),np.stack([s[1] for s in ds],axis=-1)


def det_floor(lo,hi):
    if np.max(np.abs(np.stack([lo,hi])))>=2**30:raise ValueError('exact signed integer product range')
    aa=lambda r,s: np.stack([q[...,r,s] for q in (lo,hi)])
    a,b,c,d=[aa(i,j) for i,j in ((0,0),(0,1),(1,0),(1,1))]
    ad=np.minimum.reduce([v*w for v in a for w in d]);bc=np.maximum.reduce([v*w for v in b for w in c])
    return int(np.min(ad-bc))


def whole_time(cloud):
    old=None;out={n:None for n in (16,15,14,12,10,8,4)}
    for C in cloud:
        new=derivative_boxes(C)
        if old is not None:
            base_lo=np.minimum(new[0],old[0]);base_hi=np.maximum(new[1],old[1])
            for n in out:
                eye=(16*Q)*np.eye(2,dtype=np.int64)
                q=det_floor(n*base_lo+eye,n*base_hi+eye)
                out[n]=q if out[n] is None else min(out[n],q)
        old=new
    return out


def registered_fixed(c,z):
    x=z.copy()
    for it in range(40):
        u,D=values(c,x);v=np.linalg.solve(D,(u-z)[...,None])[...,0]
        if np.max(abs(u-z))<5e-12:return x
        before=np.linalg.norm(u-z,axis=1)
        found=np.zeros(len(x),bool);nextx=x.copy()
        for h in np.exp2(-np.arange(10)):
            y=x-h*v
            keep=(np.linalg.norm(values(c,y)[0]-z,axis=1)<before)&~found
            nextx[keep]=y[keep];found|=keep
        x=nextx
    last=np.max(abs(values(c,x)[0]-z))
    if last>3e-9:raise ArithmeticError(('global material inverse Newton residual',last))
    return x


def price_chart(data,cc,sites,W,target,beta):
    u,D=values(cc,sites)
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    H=np.einsum('pai,ab,pbj->pij',D,target.M,D)
    Q0=np.linalg.inv(np.linalg.cholesky(H));lam=np.linalg.eigvalsh(Q0@G@Q0.swapaxes(1,2))/target.density_scale
    phases=np.exp(2j*np.pi*(u@target.freq.T))
    cc,ss=np.split(target.u,2)
    c0=cc-1j*ss
    def fixed_values(v):
        weights=c0*np.exp(2j*np.pi*(target.freq@v))
        f=np.column_stack([weights,2j*np.pi*weights[:,None]*target.freq])
        vals=(phases@f).real
        return vals[:,0],vals[:,1:]
    def compute(v):
        log,g=fixed_values(v)
        eig=lam*np.exp(-log)[:,None]
        low,hi=1-eig[:,0],eig[:,1]-1
        ia=np.argmax(low);ib=np.argmax(hi)
        if low[ia]>=hi[ib]:return float(low[ia]),eig[ia,0]*g[ia]
        return float(hi[ib]),-eig[ib,1]*g[ib]
    # A local convex epigraph in the two shifts is used for trial selection only.
    # The following evaluated world extrema use the full actual sample each time.
    from scipy.optimize import linprog
    v=np.array(beta);best=compute(v)[0];rad=.04
    for _ in range(12):
        log,g=fixed_values(v);eig=lam*np.exp(-log)[:,None]
        err=np.r_[1-eig[:,0],eig[:,1]-1];gr=np.vstack([eig[:,0,None]*g,-eig[:,1,None]*g])
        ix=np.argpartition(err,-90)[-90:]
        M=np.c_[gr[ix],-np.ones(len(ix))]
        lp=linprog([0.,0.,1.],A_ub=M,b_ub=-err[ix],bounds=[(-rad,rad),(-rad,rad),(None,None)],method='highs')
        if not lp.success:break
        x=lp.x[:2];trials=[]
        for h in (.25,.5,1.):
            y=v+h*x;trials.append((compute(y)[0],y))
        a,y=min(trials,key=lambda w:w[0])
        if a>=best-2e-10:rad*=.5
        else:v=y;best=a
        if rad<.0002:break
    return best,v


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    D=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    m=np.load(p/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz')
    source=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    target=TargetChart(D['density_frequencies'],D['density_coefficients'],np.linalg.inv(D['H']),D['area'],D['normalizer'])
    ts=m['times'];shape=(77,89);x=material(shape,0.)
    coeff=[];interpolation=[]
    for t in ts:
        W=source.jets(t,x);_,P=invariants(W,shape)
        f=P.U.reshape(-1,2)-x
        f=f.reshape(*shape,2)
        for ax in (0,1):f=np.unwrap(2*np.pi*f,axis=ax)/(2*np.pi)
        C=np.stack([spline_filter(f[:,:,d],order=3,mode='grid-wrap') for d in range(2)],axis=-1)
        fixed=np.rint(Q*C).astype(np.int64);coeff.append(fixed)
        pred=values(fixed/Q,x)[0]-x
        interpolation.append(float(np.max(abs(pred-f.reshape(-1,2)))))
    coeff=np.asarray(coeff);cert=whole_time(coeff)
    n=max([k for k,v in cert.items() if v>0],default=0)
    if not n:raise ArithmeticError(('no certified material homotopy substep',cert))
    c=coeff*(n/(16*Q));actual=[];sh=[];us=[];tensors=[]
    sites=material((49,57),.381)
    for i,t in enumerate(ts):
        W=source.jets(t,sites)
        u,Dmap=values(c[i],sites)
        Tu=np.linalg.solve(Dmap.swapaxes(1,2),W[:,1:3])
        gu=Tu@Tu.swapaxes(1,2)
        us.append(u);tensors.append(gu[:,[0,0,1],[0,1,1]])
        seeds=[m['translation'][i],sh[-1] if i else m['translation'][i]]
        a,beta=min([price_chart(None,c[i],sites,W,target,seed) for seed in seeds],key=lambda kv:kv[0])
        actual.append(a);sh.append(beta)
        if (i+1)%12==0:print('canonical registered physical image and chosen intrinsic density',i+1,len(ts),max(actual),flush=True)
    fullmarks=source.model.registered
    active=np.unique(np.concatenate([np.asarray(x['labels'],dtype=int) for x in source.model.measures]))
    marks=fullmarks[active];measures=[]
    for rec in source.model.measures:
        r=dict(rec);r['labels']=np.searchsorted(active,np.asarray(rec['labels'],dtype=int));measures.append(r)
    q0=source.model.chart(0.,marks)[0];z0=values(c[0],q0)[0]+sh[0]
    X=source.jets(0.,q0)[:,0];cap=2.63482161374534
    # Retain every candidate pair of target origin translations and actual two-sign physical motions.
    trials=[];nend=32;g=np.indices((nend,nend)).reshape(2,-1).T/nend
    seeds=np.vstack((np.asarray(sh[-1])[None,:],g))
    for S in np.array_split(seeds,33):
        q1=registered_fixed(c[-1],(z0[None,:,:]-S[:,None,:]).reshape(-1,2))
        Y=np.vstack([source.jets(1.,q1[j:j+1000])[:,0] for j in range(0,len(q1),1000)]).reshape(len(S),len(marks),3)
        for shift,y in zip(S,Y):trials.append([*shift,*[v/cap for v in signed(X,y,measures)]])
    tr=np.asarray(trials);score=tr[:,2:].min(axis=1)
    final=dict(chosen_fraction=[n,16],whole_jacobian_lower_numerator=cert[n],whole_denominator=(16*Q)**2,
        all_actual_global_det_bounds=cert,physical_metric_maximum=float(max(actual)),times=len(ts),
        every_sampled_harmonic_interpolation_error=float(max(interpolation)),
        realized_signed_at_metric_optimal_terminal=tr[0].tolist(),
        best_sampled_endpoint_origin_by_both_signs=tr[np.argmax(score)].tolist(),
        independently_tested_terminal_translations=len(tr),site_count=len(sites))
    np.savez_compressed(out/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz',
        times=ts,integer_control=coeff,denominator=Q,fraction=np.array([n,16]),translation=sh,
        spectral=actual,endpoint_test=tr,interpolation_error=interpolation,
        material_sites=sites,canonical_u=np.array(us),canonical_gram=np.array(tensors))
    report(out,'canonical-material-registration-with-the-same-actual-intrinsic-density-and-physical-markers.json',final)
    print('entire physical and marked comparison from the certified harmonic atlas',final,flush=True)

if __name__=='__main__':main()
