"""Construct one continuous, piecewise quartic physical family for the full-time Hodge existence test."""
from pathlib import Path
import itertools,json
import numpy as np
import geometry as E
from affine_prior import D
from newton_shapes import eval_period
from harmonic_world import grid

def euclidean(a):return np.sqrt(np.sum(a*a,axis=-1))

def main():
    o=Path('world');o.mkdir(exist_ok=True)
    data=np.load(Path('previous')/'quadratic-harmonic-world-and-log-density-charts.npz')
    times=data['times'];X=data['world'];n,m=X.shape[1:3]
    X.astype('<f8').tofile(o/'canonical-period-world-knots.bin')
    shape=(87,97);z=grid(*shape,.0).reshape(-1,2);bas=E.Basis(z,n,m,1)
    target=None;A0=None;last=None;pred=[];slabs=[];worst=0.
    for j in range(len(times)-1):
        a=bas.jets(X[j])[:,1:3];b=bas.jets(X[j+1])[:,1:3]
        vals=[];jac=[];proxies=[]
        for k in range(5):
            alpha=k/4;T=(1-alpha)*a+alpha*b
            if k==0 and last is not None:
                vals.append(last[0]);jac.append(last[1]);proxies.append(last[2]);continue
            L=np.eye(3)
            for it in range(7):
                H,J,U=eval_period(T,L,shape);v=H[0,:2]
                if target is None:target=v.copy();A0=U.density.mean()
                if np.max(abs(target-v))<1e-13:break
                step=np.linalg.lstsq(J,target-v,rcond=1e-13)[0]
                L=(np.eye(3)+np.einsum('a,aij->ij',step,D))@L
            L*=np.sqrt(A0/U.density.mean())
            if j==0 and k==0:L=np.eye(3)
            jac.append(J);vals.append(L);proxies.append(H)
            eps=float(max(abs(target-v)));worst=max(worst,eps)
            pred.append([j,k,eps,float(np.linalg.norm(L-np.eye(3))),float(np.linalg.svd(J,compute_uv=False)[-1])])
        last=[vals[-1],jac[-1],proxies[-1]]
        choices=list(itertools.combinations(range(5),2));best=max(choices,key=lambda ij:min(abs(np.linalg.det(J[:,ij])) for J in jac))
        P=np.mean(proxies,axis=0)
        slabs.append([j,*best,P[0,0],P[0,1],P[1,1],*np.array(vals).ravel()])
        if j%12==0:print('whole new quartic physical slab',j,times[j],times[j+1],best,worst,flush=True)
    np.savetxt(o/'canonical-period-world-slabs.txt',slabs,fmt='%.17g')
    np.savez_compressed(o/'physical-quartic-predictor-and-intrinsic-period-data.npz',times=times,
                       predictors=np.array(slabs),newton_stats=np.array(pred),target=target,shift=data['shift'])
    print('complete actual piecewise quartic modulus target',len(slabs),n,m,shape,target,A0,worst,
          'maximum affine nodal move',max(r[3] for r in pred),'minimum measured singular',min(r[4] for r in pred),flush=True)
if __name__=='__main__':main()
