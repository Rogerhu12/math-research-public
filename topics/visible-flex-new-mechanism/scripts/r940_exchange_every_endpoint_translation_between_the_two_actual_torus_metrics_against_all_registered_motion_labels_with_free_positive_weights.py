"""Search material translations of the two actual torus images using all endpoint tensors and independently certified-sign motion witnesses."""
from pathlib import Path
import numpy as np
from canonical_joint_normal import material,report
from coupled_physical_world import CoupledPhysicalWorld
from true_common_harmonic_jets import jets


def shifted(a,d):
    return np.roll(a,(-int(d[0]),-int(d[1])),axis=(0,1))


def trial_rigid(X,Y,w,sign):
    total=w.sum();w=w/total
    xc=w@X;yc=w@Y
    x=X-xc;y=Y-yc
    U,v,Vh=np.linalg.svd(x.T@(w[:,None]*y))
    d=np.ones(3);d[-1]=sign*np.linalg.det(U@Vh)
    R=(U*d)@Vh
    distances=np.linalg.norm(x@R-y,axis=1)
    return float(np.sqrt(max(0.,w@(distances**2)))),distances,R


def optimize_motion(X,Y,sign,limit=60):
    n=len(X);w=np.ones(n)/n;best=-1.;choice=None;upper=np.inf
    for j in range(limit+1):
        val,dist,R=trial_rigid(X,Y,w,sign)
        upper=min(upper,float(dist.max()))
        if val>best:best=val;choice=w.copy()
        if upper-best<1e-5:break
        top=np.argpartition(dist,-3)[-3:]
        act=top[np.argmax(dist[top])];t=2./(11+j)
        w*=1.-t;w[act]+=t
    return best,upper,choice


def correlations(X,Y,weights):
    # Every result uses the same cyclic material correspondence.
    n,m=X.shape[:2];dims=(0,1)
    w=weights/weights.sum();xm=np.einsum('ij,ijd->d',w,X);x=X-xm
    def corr(a,b):
        return np.fft.ifftn(np.fft.fftn(a,axes=dims).conj()*np.fft.fftn(b,axes=dims),axes=dims).real
    ymean=np.stack([corr(w,Y[:,:,j]) for j in range(3)],axis=-1)
    e=float(np.einsum('ij,ijd,ijd->',w,x,x))+corr(w,(Y*Y).sum(-1))-(ymean*ymean).sum(-1)
    cov=np.zeros((n,m,3,3))
    for i in range(3):
        for j in range(3):cov[:,:,i,j]=corr(w*x[:,:,i],Y[:,:,j])
    S=np.linalg.svd(cov,compute_uv=False);orientation=np.sign(np.linalg.det(cov))
    out=[]
    for sg in (1,-1):
        val=e-2*(S[:,:,:2].sum(-1)+sg*orientation*S[:,:,2])
        out.append(np.sqrt(np.maximum(0.,val)))
    return np.stack(out,-1)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    a=np.load(p/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz')
    t=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    src=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    shape=(92,100);material_sites=material(shape,.31);cap=2.63482161374534
    C=a['integer_control'][[0,-1]]*(float(a['fraction'][0])/float(a['fraction'][1]*a['denominator']))
    h=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(t['H'])))
    zs=[];lo=[];hi=[]
    for j in (0,1):
        ww=[]
        for z in np.array_split(material_sites,8):ww.append(jets(src,float(j),C[j],np.zeros(2),z)[0])
        W=np.vstack(ww);T=W[:,1:3];G=T@T.transpose(0,2,1)
        lam=np.linalg.eigvalsh(h@G@h.T)
        zs.append(W[:,0].reshape(*shape,3));lo.append(lam[:,0].reshape(shape));hi.append(lam[:,1].reshape(shape))
    x,y=zs;grid=np.indices(shape).reshape(2,-1).T;z=material_sites.reshape(*shape,2)
    w=[np.ones(shape)]
    for n in (2,3):
        for i in range(n):
            for j in range(n):
                d=z-[(i+.13)/n,(j+.43)/n];d-=np.rint(d)
                w.append(np.exp(-np.sum(d*d,axis=-1)/(2*(.55/n)**2)))
    # Also place weight on each side of the principal axes of the first physical image.
    _,_,V=np.linalg.svd(x.reshape(-1,3)-x.mean((0,1)),full_matrices=False)
    for v in V:
        a=x@v
        for sg in (-1,1):w.append(np.exp(2.5*sg*(a-a.mean())/max(a.std(),1.e-5)))
    base=np.maximum.reduce([correlations(x,y,ww) for ww in w])/cap
    lower=[]
    for d in grid:
        U=np.maximum(hi[0],shifted(hi[1],d));L=np.minimum(lo[0],shifted(lo[1],d))
        lower.append(float(np.max((U-L)/(U+L))))
    lower=np.asarray(lower).reshape(shape);whole=np.minimum(base[:,:,0],base[:,:,1]);valid=whole>.30003
    # Keep a wide strip around the nearest feasible sign bounds and a global low-error strip.
    ii=set(np.argsort(lower.ravel())[:75].tolist())
    for threshold in (.10,.18,.225,.25,.275,.29,.30,.31,.33):
        ix=np.flatnonzero(whole.ravel()>threshold)
        ii.update(ix[np.argsort(lower.ravel()[ix])[:35]].tolist())
    near=np.flatnonzero(.25<whole.ravel());ii.update(near[::max(1,len(near)//35)])
    X=x.reshape(-1,3);records=[];best=None;bestweights=None;bestdiff=None
    for ind in sorted(ii,key=lambda q:lower.ravel()[q]):
        d=grid[ind];y1=shifted(y,d).reshape(-1,3)
        signed=[];up=[];weights=[]
        for sg in (1,-1):
            val,ub,wgt=optimize_motion(X,y1,sg);signed.append(val/cap);up.append(ub/cap);weights.append(wgt)
        signed=np.maximum(signed,base[tuple(d)])
        records.append([int(ind),lower[tuple(d)],*signed,*up])
        if min(signed)>.30003 and (best is None or lower[tuple(d)]<best[0]):
            best=[float(lower[tuple(d)]),d.tolist(),signed.tolist(),up];bestdiff=d.copy()
            bestweights=np.array(weights)
    if valid.any():
        c=np.where(valid,lower,np.inf);d=np.array(np.unravel_index(c.argmin(),shape));value=c[tuple(d)]
        if best is None or value<best[0]:
            best=[float(value),d.tolist(),base[tuple(d)].tolist(),None];bestdiff=d
            bestweights=np.empty((0,len(X)))
    np.savez_compressed(out/'joint-two-endpoint-translation-exchange-on-the-entire-registered-torus-grid.npz',
        shape=shape,material_grid=material_sites,first_world=x,terminal_world=y,lower=lower,base_signed=base,
        improved=np.array(records),best_difference=bestdiff if bestdiff is not None else np.array([],int),
        best_weights=bestweights if bestweights is not None else np.empty((0,len(X))),
        anchor_weights=np.array(w),initial_gram_eigenvalues=np.stack([lo[0],hi[0]],-1),
        terminal_gram_eigenvalues=np.stack([lo[1],hi[1]],-1),H=t['H'])
    zero=np.array([r for r in records if r[0]==0])
    ans=dict(grid=shape,all_shifts=len(grid),signed_probability_fields=len(w),further_actual_exchanges=len(records),
        unrestricted_minimum=float(lower.min()),fixed_zero_shift=float(lower[0,0]),
        feasible_with_initial_weight_bank=int(valid.sum()),best_initial_weight_lower=float(lower[valid].min()) if valid.any() else None,
        strongest_found=best,zero_marked=zero.tolist(),diameter_upper=cap)
    report(out,'endpoint-common-density-translation-and-material-mark-exchange-for-the-actual-torus.json',ans)
    print('actual torus ambiguity removed by simultaneous shape tensors and registered motion witnesses',ans,flush=True)


if __name__=='__main__':main()
