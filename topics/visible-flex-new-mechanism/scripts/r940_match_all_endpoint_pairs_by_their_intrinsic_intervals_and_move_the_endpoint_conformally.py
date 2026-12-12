"""Sweep all admissible pairs and then change the physical terminal sphere by a special conformal map."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

import r940_recover_the_actual_material_shear_on_both_complete_marked_spherical_disks as disks
old=disks.old


def frame(model,t,n):
    batches=np.array_split(n,(len(n)+499)//500)
    parts=[disks.physical(model,t,a) for a in batches]
    X=np.concatenate([a[0] for a in parts]);J=np.concatenate([a[1] for a in parts])
    E=old.lat.loop.core.frames(n)
    orient=np.sign(np.einsum('ni,ni->n',np.cross(E[:,:,0],E[:,:,1]),n))
    N=np.cross(J[:,:,0],J[:,:,1])
    A=np.linalg.norm(N,axis=1)
    # The old latitude clock's tabulated derivative can vanish at its exact chart poles.
    # Differentiate its same complete position in an oriented Cartesian tangent plane there.
    bad=(~np.isfinite(A)) | (A<1e-7) | (orient==0)
    if bad.any():
        ray=n[bad]
        axis=np.eye(3)[np.argmin(abs(ray),axis=1)]
        e=np.cross(axis,ray);e/=np.linalg.norm(e,axis=1)[:,None]
        v=np.cross(ray,e)
        jets=[]
        for h in (6e-5,3e-5):
            cols=[]
            for tang in (e,v):
                plus=disks.physical(model,t,np.cos(h)*ray+np.sin(h)*tang)[0]
                minus=disks.physical(model,t,np.cos(h)*ray-np.sin(h)*tang)[0]
                cols.append((plus-minus)/(2*h))
            jets.append(np.stack(cols,axis=2))
        discrepancy=np.max(abs(jets[1]-jets[0]))
        if discrepancy>1e-4:
            raise ValueError(('Cartesian polar position derivative did not resolve',t,discrepancy))
        J[bad]=jets[1]
        N[bad]=np.cross(J[bad,:,0],J[bad,:,1]);A[bad]=np.linalg.norm(N[bad],axis=1)
        orient[bad]=1
        print('ACTUAL CARTESIAN POLAR DIFFERENTIAL',t,np.sum(bad),discrepancy,np.min(A[bad]),flush=True)
    if not np.all(A>1e-7):
        raise ValueError(('singular physical area',t,float(np.min(A))))
    return X,J,N*(orient/A)[:,None],A


def physical_sample(model,t,n,w):
    X,J,N,A=frame(model,t,n)
    E=old.lat.loop.core.frames(n); dif=[]
    h=3e-5
    for it in range(2):
        v=E[:,:,it]
        np1=frame(model,t,np.cos(h)*n+np.sin(h)*v)[2]
        nm1=frame(model,t,np.cos(h)*n-np.sin(h)*v)[2]
        dif.append((np1-nm1)/(2*h))
    S=J.transpose(0,2,1)@np.stack(dif,axis=2)
    G=J.transpose(0,2,1)@J;wh=np.linalg.inv(np.linalg.cholesky(G))
    k=np.linalg.eigvalsh(wh@(.5*(S+S.transpose(0,2,1)))@wh.transpose(0,2,1))
    return X,N,w*A,k


def transform(x,n,b):
    q=b@b;d=1+2*x@b+q*np.sum(x*x,axis=1)
    if np.min(d)<.02:raise ValueError('pole close to physical samples')
    pos=(x+np.sum(x*x,axis=1)[:,None]*b)/d[:,None]
    # dF=d^{-1}O, with O orthogonal, so the normal is transformed by O.
    dp=2*(b[None,:]+q*x)
    v=n+2*b*np.sum(x*n,axis=1)[:,None]-pos*np.sum(dp*n,axis=1)[:,None]
    assert np.max(abs(np.linalg.norm(v,axis=1)-1))<1e-8
    return pos,v,d,np.sum(dp*n,axis=1)/d


def geo(sample,b):
    X,N,A,k=sample
    Y,n,d,loss=transform(X,N,b)
    scale=np.sqrt(A.sum()/(A/d**2).sum())
    L=scale/d
    nk=(k-loss[:,None])/L[:,None]
    area=A*L**2
    return dict(s=scale,A=area.sum(),M=area@nk.mean(axis=1),focus=.70997645*abs(nk).max(),
                star=np.min(np.sum((scale*Y)*n,axis=1))-.70997645,
                P=area@np.maximum(0.,nk.prod(axis=1)))


def moments_root(sample,b,normal,goal):
    c=b.copy()
    for _ in range(9):
        v=geo(sample,c)['M']-goal
        if abs(v)<2e-10:return c
        h=2e-6
        v1=geo(sample,c+h*normal)['M']
        v2=geo(sample,c-h*normal)['M']
        d=(v1-v2)/(2*h)
        if abs(d)<1e-9:return None
        c-=np.clip(v/d,-.016,.016)*normal
        if np.linalg.norm(c)>.092:return None
    return c if abs(geo(sample,c)['M']-goal)<2e-8 else None


def data(x,n,r):
    # Euclidean chord, tangent-end lower bound and a whole-surface shortcut upper bound.
    V=x[None,:,:]-x[:,None,:]
    c=np.linalg.norm(V,axis=2)
    z=np.abs(np.einsum('ijc,ic->ij',V,n))/np.maximum(1e-14,c)
    a=np.arcsin(np.clip(z,0.,1.));z=c+np.where(c>=r*(a+a.T),r*(a+a.T-np.sin(a)-np.sin(a.T)),0.)
    pairs=cKDTree(x).query_pairs(1.89*r,output_type='ndarray')
    i,j=pairs.T;w=2*r*np.arcsin(np.clip(c[i,j]/(2*r),0,1))
    g=csr_matrix((np.r_[w,w],(np.r_[i,j],np.r_[j,i])),shape=c.shape)
    D=dijkstra(g,directed=False)
    if not np.isfinite(D).all():raise ValueError('whole-surface graph disconnected')
    a,b=np.triu_indices(len(x),1)
    return np.stack([c[a,b],z[a,b],D[a,b]],axis=1),np.column_stack([a,b])


@njit
def sweep(A,B,IA,IB,rank,orderU,K,allow):
    # Enumerate the exact extrema of the terminal chord over all intersecting intervals.
    m=len(B);mini=np.full(m+1,-1,np.int64);maxi=np.full(m+1,-1,np.int64)
    amin=-1;bmin=-1;amax=-1;bmax=-1;positive=-1e50;negative=-1e50;k=0
    for ix in IA:
        while k<m and B[IB[k],1]<=K*(A[ix,2]+allow)+allow:
            j=IB[k];a=rank[j]+1
            while a<=m:
                if mini[a]<0 or B[j,0]<B[mini[a],0]:mini[a]=j
                if maxi[a]<0 or B[j,0]>B[maxi[a],0]:maxi[a]=j
                a+=a&(-a)
            k+=1
        target=max(0.,(A[ix,1]-allow)/K-allow)
        lo=0;hi=m
        while lo<hi:
            k0=(lo+hi)//2
            if B[orderU[k0],2]>=target:lo=k0+1
            else:hi=k0
        a=lo
        while a:
            j=mini[a]
            if j>=0 and A[ix,0]-B[j,0]>positive:
                positive=A[ix,0]-B[j,0];amin=ix;bmin=j
            j=maxi[a]
            if j>=0 and B[j,0]-A[ix,0]>negative:
                negative=B[j,0]-A[ix,0];amax=ix;bmax=j
            a-=a&(-a)
    return positive,amin,bmin,negative,amax,bmax


def choose(A,B,I,J,allow=0.):
    ub=np.argsort(-B[:,2],kind='stable')
    ranks=np.empty(len(B),int);ranks[ub]=np.arange(len(B))
    v= sweep(A,B,np.argsort(A[:,2]),np.argsort(B[:,1]),ranks,ub,
             np.sqrt((1+1e-6)/(1-1e-6)),allow)
    ans=[]
    for c,i,j in [v[:3],v[3:]]:
        if i<0 or j<0:raise ValueError('no compatible interval')
        ans.append([c/2,*I[i],*J[j],*A[i],*B[j]])
    return np.array(ans)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=old.Actual(root,cfg)
    n,w=old.lat.loop.joint.quad(cfg['measure_order'])
    samples=[physical_sample(model,t,n,w) for t in [0.,1.]]
    zero=np.zeros(3);goal=geo(samples[1],zero)['M']
    grad=np.array([(geo(samples[1],1e-5*v)['M']-geo(samples[1],-1e-5*v)['M'])/2e-5 for v in np.eye(3)])
    regular=np.linalg.norm(grad)>1e-8
    g=grad/np.linalg.norm(grad) if regular else np.array([0.,0.,1.])
    E=old.lat.loop.core.frames(g[None,:])[0]
    marks=np.load(next(root.rglob('sparse-directed-two-step-marked-physical-witnesses.npz')))['material']
    marks=old.lat.unit(marks)
    def sites(level):
        s=old.lat.loop.joint.sphere(level)[0]
        return np.vstack([marks,s[cKDTree(marks).query(s)[0]>1e-7]])
    coarse=sites(cfg['search_level']); x0,_,n0,_=frame(model,0.,coarse);x1,_,n1,_=frame(model,1.,coarse)
    A,I=data(x0,n0,cfg['conditional_radius'])
    rng=np.random.default_rng(395)
    aa=rng.choice(len(A),size=81,replace=False); bb=rng.choice(len(A),size=92,replace=False)
    test=choose(A[aa],A[bb],I[aa],I[bb])
    kk=np.sqrt((1+1e-6)/(1-1e-6))
    ok=(A[aa,1,None]<=kk*A[bb,2][None,:]) & (A[bb,1][None,:]<=kk*A[aa,2,None])
    diff=A[aa,0,None]-A[bb,0][None,:]
    assert abs(test[0,0]-.5*np.max(diff[ok]))<1e-11
    assert abs(test[1,0]+.5*np.min(diff[ok]))<1e-11
    print('TWO-WINDOW SWEEP VERIFIED AGAINST DIRECT ENUMERATION',test[:,0],flush=True)
    recorded=[]; allpairs=[]; keep=None
    params=[zero]
    for mag in cfg['amplitude']:
        for a in 2*np.pi*np.arange(cfg['azimuths'])/cfg['azimuths']:
            vec=E[:,0]*np.cos(a)+E[:,1]*np.sin(a)
            if regular:
                val=moments_root(samples[1],mag*vec,g,goal)
            else:
                axis=lambda v:mag*(np.cos(v)*vec+np.sin(v)*g)
                grid=np.linspace(-np.pi/2,np.pi/2,13)
                gap=[geo(samples[1],axis(v))['M']-goal for v in grid]
                val=None
                for i in range(len(grid)-1):
                    if gap[i]*gap[i+1]<0:
                        val=axis(brentq(lambda z:geo(samples[1],axis(z))['M']-goal,grid[i],grid[i+1]))
                        break
            if val is not None:params.append(val)
    if len(params)==1:
        print('NO NONZERO TWO-INTEGRAL ROOT IN THIS SEARCH; TESTING AREA-NORMALIZED PHYSICAL CHANGES',flush=True)
        params.extend(cfg['amplitude'][0]*v for v in np.vstack([np.eye(3),-np.eye(3)]))
    for b in params:
        ge=geo(samples[1],b);Y,N,d,_=transform(x1,n1,b)
        direct=np.linalg.norm(Y[1:]-Y[:-1],axis=1)
        chord=np.linalg.norm(x1[1:]-x1[:-1],axis=1)/np.sqrt(d[1:]*d[:-1])
        assert np.max(abs(chord-direct))<1e-10
        B,J=data(ge['s']*Y,N,cfg['conditional_radius'])
        v=choose(A,B,I,J)
        q=max(v[:,0]);score=q-3*max(0.,ge['focus']-.9995)-2*max(0.,-ge['star'])-2*abs(ge['M']-goal)
        if keep is None or score>keep[0]:keep=(score,b.copy())
        recorded.append([*b,ge['s'],ge['M']-goal,ge['P'],ge['focus'],ge['star'],*v[:,0],score]);allpairs.append(v)
        print('EXHAUSTIVE COMPATIBLE NEW PHYSICAL PAIRS',recorded[-1],v[:,1:5],flush=True)
    np.savez_compressed(out/'exhaustive-newly-matched-physical-sphere-chords.npz',coarse=recorded,pairs=allpairs,
                        selected_b=keep[1],directions=coarse)
    fine=sites(cfg['verify_level']);x0,_,n0,_=frame(model,0.,fine);x1,_,n1,_=frame(model,1.,fine)
    Af,If=data(x0,n0,cfg['conditional_radius']);audit=[]
    for b in [zero,keep[1]]:
        ge=geo(samples[1],b);Y,N,d,_=transform(x1,n1,b)
        Bf,Jf=data(ge['s']*Y,N,cfg['conditional_radius'])
        for tol in cfg['cover_slack']:
            pair=choose(Af,Bf,If,Jf,tol)
            audit.append([*b,tol,*pair.ravel()])
            print('INDEPENDENT ALL-PAIRS AND EXACT INTERVAL-SWEEP EXTREMA',len(Af),tol,pair,flush=True)
        np.savez_compressed(out/'exhaustive-newly-matched-physical-sphere-chords.npz',coarse=recorded,pairs=allpairs,
                            selected_b=keep[1],directions=coarse,fine=fine,audit=audit)
    # One continuous ambient path uses b(t)=t*b1 and a positive numerical area normalization.
    for t in np.linspace(0,1,9):
        sample=physical_sample(model,float(t),n,w)
        q=geo(sample,t*keep[1])
        print('COMPLETE CHANGED AMBIENT CONFORMAL SPHERE SECTION',t,q,flush=True)

if __name__=='__main__':main()
