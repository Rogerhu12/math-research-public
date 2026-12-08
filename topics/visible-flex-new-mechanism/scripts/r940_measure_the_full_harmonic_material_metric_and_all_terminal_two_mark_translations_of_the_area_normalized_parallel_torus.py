"""Re-register the actual physical parallel torus and remeasure its two displacements.

The reference and all moving charts integrate the two marked period solves.
The true coefficients are quantized before the spatial and temporal orientation
test. At the endpoint all lattice separations and all translations are allowed
when locating the most favorable two-mark displacement; density-selected
translations are checked separately with the full pointwise material Gram.
"""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.sparse.linalg import splu
from scipy.spatial.distance import pdist
from flint import ctx
import r940_balance_both_signed_normal_radii_of_the_repaired_torus_by_true_parallel_surfaces_at_one_common_area as parent
import r940_prove_the_complete_compact_world_field_has_an_embedded_regular_constant_parallel_torus_on_every_time_interval as fixed
base=parent.base
NX,NY=42,24
Q=2**24

def grid(nx,ny,offset=(0.,0.)):
    return np.stack(np.meshgrid((np.arange(nx)+offset[0])/nx,(np.arange(ny)+offset[1])/ny,indexing='ij'),axis=-1).reshape(-1,2)

def basis(p):
    X,Y,V=base.primitives(p%1,NX,NY)
    return X,Y,V

def integrated_chart(T,L):
    X,Y,V=L;J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    G=T@T.swapaxes(1,2);C=J[:,None,None]*np.linalg.inv(G)
    A=X.T@(X.multiply(C[:,0,0,None])+Y.multiply(C[:,0,1,None]))+Y.T@(X.multiply(C[:,0,1,None])+Y.multiply(C[:,1,1,None]))
    c=np.zeros((NX*NY,2));rhs=X.T@C[:,0]+Y.T@C[:,1]
    c[1:]=splu(A[1:,1:].tocsc()).solve(-rhs[1:]);c-=c.mean(0)
    D=np.stack([X@c+[1,0],Y@c+[0,1]],axis=1)
    H=np.einsum('pab,pai,pbj->ij',C,D,D,optimize=True)/len(T)
    return c,H,float(np.linalg.det(D).min())

def exact_orientation(c):
    # Convert exact dyadic spline controls to Bernstein nets on each whole
    # spatial knot rectangle. The common factor of their denominators is 120^2.
    from math import comb
    M=np.array([[sum((-1)**j*comb(6,j)*(3-i-j)**(5-k)*(4-i-j)**k for j in range(4-i)) for i in range(-2,4)] for k in range(6)],dtype=np.int64)
    if not np.all(M.sum(1)==120) or M.min()<0:raise ArithmeticError('cardinal-to-Bernstein')
    c=c.reshape(-1,NX,NY,2)
    if np.max(abs(c))>2**26:raise ArithmeticError('exact Bernstein integer range')
    n=np.zeros((*c.shape[:3],6,6,2),dtype=np.int64)
    for i in range(6):
        for j in range(6):
            sh=np.roll(c,(2-i,2-j),axis=(1,2))
            n+=sh[:,:,:,None,None,:]*(M[:,i,None]*M[None,:,j])[None,None,None,:,:,None]
    den=Q*14400
    der=[]
    for axis,sz in ((3,NX),(4,NY)):
        v=5*sz*np.diff(n,axis=axis);v[...,axis-3]+=den
        der.append((np.min(v,axis=(3,4)),np.max(v,axis=(3,4))))
    a=np.stack((der[0][0],der[1][0]),axis=-2);b=np.stack((der[0][1],der[1][1]),axis=-2)
    lo=np.minimum(a[1:],a[:-1]).astype(object);hi=np.maximum(b[1:],b[:-1]).astype(object)
    def products(i,j,k,l):
        v=[z[...,i,j]*w[...,k,l] for z in (lo,hi) for w in (lo,hi)]
        return np.minimum.reduce(v),np.maximum.reduce(v)
    low=products(0,0,1,1)[0]-products(0,1,1,0)[1]
    return int(low.min()),den**2

def invert(c,z):
    p=z.copy()
    for it in range(22):
        X,Y,V=basis(p);du=V@c
        J=np.stack([X@c+[1,0],Y@c+[0,1]],axis=1)
        err=p+du-z;res=float(np.max(abs(err)))
        if res<2e-11:return p%1,np.linalg.inv(J),res
        dp=np.linalg.solve(J.swapaxes(1,2),err[:,:,None])[:,:,0]
        p-=dp*np.minimum(1.,.12/(np.max(abs(dp),axis=1)+1.e-20))[:,None]
    raise ArithmeticError(('harmonic inverse',res))

class Scene:
    def __init__(self):
        self.m=parent.ActualWorld()
        self.params=fixed.parameters()
        p=grid(193,95,(.313,.707));F=parent.fundamental(self.m.six(Fraction(0),p))
        self.area=F['area']+self.params['offset'][0]*F['slope']
        self.gauge=F['sign']
    def physical(self,t,p):
        F=parent.fundamental(self.m.six(t,p),self.gauge)
        d=float(np.interp(float(t),self.params['time'],self.params['offset']))
        return F['X']+d*F['N'],F['T']+d*F['Nt']
    def sample(self,t,p):
        X,T=self.physical(t,p);A=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
        return np.sqrt(self.area/A)

def endpoint_all_translations(X0,X1):
    # For a fixed lattice separation k, optimizing the two endpoints and the
    # translation is equivalent to taking the chord extrema independently.
    nx,ny=X0.shape[:2];best=(-np.inf,None);values=[]
    for a in range(nx):
        for b in range(ny):
            ds=[np.linalg.norm(X-np.roll(X,(-a,-b),axis=(0,1)),axis=-1) for X in (X0,X1)]
            for sg in (1.,-1.):
                lo=np.unravel_index(np.argmin(sg*ds[0]),ds[0].shape)
                hi=np.unravel_index(np.argmax(sg*ds[1]),ds[1].shape)
                diff=sg*(ds[1][hi]-ds[0][lo])/2
                if diff>best[0]:best=(float(diff),dict(pair_origin=list(map(int,lo)),delta=[a,b],translation=((np.asarray(hi)-lo)%[nx,ny]).tolist(),sign=sg))
    return best

def uniform_procrustes(X,Y):
    """The same distributed material weights for every tested translation."""
    a=X-X.mean(axis=(0,1));b=Y-Y.mean(axis=(0,1))
    n=a.shape[0]*a.shape[1]
    K=np.empty((*X.shape[:2],3,3))
    for i in range(3):
        for j in range(3):
            K[:,:,i,j]=np.fft.ifft2(np.conj(np.fft.fft2(a[:,:,i]))*np.fft.fft2(b[:,:,j])).real/n
    const=np.mean(np.sum(a*a,axis=-1))+np.mean(np.sum(b*b,axis=-1))
    return np.sqrt(np.maximum(0.,const-2*np.linalg.svd(K,compute_uv=False).sum(-1)))

def marked_procrustes(X,Y):
    n=len(X);w=np.full(n,1/n)
    def solve(w):
        u=w@X;v=w@Y;x=X-u;y=Y-v
        L,a,R=np.linalg.svd((x*w[:,None]).T@y)
        residual=np.sum((x@(L@R)-y)**2,axis=1)
        return float(w@residual),residual
    score,ds=solve(w)
    for k in range(70):
        j=int(ds.argmax());unit=np.zeros(n);unit[j]=1
        best=score
        for alpha in (.24,.12,.06,.03,.015,.0075,.00375):
            v=(1-alpha)*w+alpha*unit;c,r=solve(v)
            if c>best+1e-12:
                saved,dd=v,r;best=c
        if best==score:break
        w,ds,score=saved,dd,best
    # The integer array is a reproducible fixed material measure for the
    # selected endpoint. Recompute both centroids and all three singular values.
    denom=2**24;wi=np.floor(w*denom).astype(np.int64)
    order=np.argsort(w*denom-wi)[::-1];wi[order[:denom-int(wi.sum())]]+=1
    exact,unused=solve(wi/denom)
    return float(np.sqrt(exact)),wi

def main():
    start=time.monotonic();ctx.prec=120;scene=Scene()
    p=grid(147,79,(.377,.691));L=basis(p);kn=np.linspace(0,1,25)
    allc=[];H=[];scale=[]
    for j,t in enumerate(kn):
        X,T=scene.physical(Fraction(j,24),p);c,e,md=integrated_chart(T,L);allc.append(c);H.append(e)
        scale.append(np.sqrt(scene.area/np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()))
    C=np.rint(Q*np.asarray(allc)).astype(np.int64);orient=[]
    for atten in (64,63,62,60,56,48,40,32,16):
        cf=(C*atten+32)//64;lo,den=exact_orientation(cf);orient.append([atten,str(lo),str(den)])
        if lo>0:break
    if lo<=0:raise ArithmeticError('global positive chart unavailable')
    nc,mc=64,40;z=grid(nc,mc);spect=[];Z=[];G=[];logs=[]
    for j in range(49):
        t=Fraction(j,48);k=min(j//2,23);w=float(24*t-k)
        c=((1-w)*cf[k]+w*cf[k+1])/Q
        x,inv,er=invert(c,z);X,T=scene.physical(t,x)
        sc=scene.sample(t,p)
        X*=sc;T=sc*(inv@T);grams=T@T.swapaxes(1,2)
        G.append(grams.reshape(nc,mc,2,2))
        if j in (0,48):Z.append(X.reshape(nc,mc,3))
        ld=.5*np.log(np.linalg.det(grams)).reshape(nc,mc)
        spect.append(ld)
        logs.append(er)
    density=np.array(spect)
    best=endpoint_all_translations(*Z)
    ref=density[0];Rf=np.fft.fft2(ref);ener=[]
    for ld in density:
        # For np.roll(ld, -b), positive b is the argument translation in F_t.
        corr=np.fft.ifft2(np.conj(Rf)*np.fft.fft2(ld)).real/ref.size
        ener.append(np.maximum(0.,np.mean(ld**2)+np.mean(ref**2)-2*corr))
    ener=np.array(ener);selected=best[1]['translation'];first=Z[0].reshape(-1,3);d0=pdist(first)
    rms_all=uniform_procrustes(*Z)
    trial_beta=np.unique(np.vstack((np.column_stack(np.unravel_index(np.argsort(ener[-1].ravel())[:12],ref.shape)),np.column_stack(np.unravel_index(np.argsort(-rms_all.ravel())[:4],ref.shape)),selected,[0,0])),axis=0)
    terminal=[];weights=[]
    for a,b in trial_beta:
        p1=np.roll(Z[1],(-a,-b),axis=(0,1)).reshape(-1,3)
        weighted,wi=marked_procrustes(first,p1);weights.append(wi)
        pair=float(np.max(abs(pdist(p1)-d0))/2)
        terminal.append(dict(beta=[int(a),int(b)],density_rms=float(np.sqrt(ener[-1,a,b])),
                             macro=max(pair,weighted),pair=pair,weighted=weighted,uniform=float(rms_all[a,b])))
    D=9.4835+2*scene.params['offset'][0];elig=[r for r in terminal if r['macro']>.3*D+.001]
    if elig:choice=min(elig,key=lambda r:r['density_rms'])['beta']
    else:choice=selected
    # Penalize variation of each lifted shift and keep both ends. Dynamic
    # programming on genuine grid shifts uses only adjacent cyclic steps.
    cost=np.full(ref.shape,np.inf);cost[0,0]=0;prev=[]
    for j in range(1,49):
        opts=[(i,k) for i in range(-3,4) for k in range(-2,3)]
        v=np.stack([np.roll(cost,(i,k),axis=(0,1))+.002*((i/nc)**2+(k/mc)**2) for i,k in opts])
        ix=np.argmin(v,axis=0);prev.append(np.array(opts,dtype=int)[ix]);cost=ener[j]+v.min(0)
    if not np.isfinite(cost[tuple(choice)]):raise ValueError('no continuous translation path on lattice')
    path=[np.array(choice)]
    for prevstep in prev[::-1]:
        b=path[-1];path.append((b-prevstep[tuple(b)])%[nc,mc])
    path=np.array(path[::-1]);st=np.diff(path,axis=0);st=(st+[nc//2,mc//2])%[nc,mc]-[nc//2,mc//2]
    lift=np.vstack(([0,0],np.cumsum(st,axis=0)))/[nc,mc]
    W=np.array([np.roll(g,tuple(-b),axis=(0,1)) for g,b in zip(G,path)])
    L0=np.linalg.inv(np.linalg.cholesky(W[0]));ev=np.linalg.eigvalsh(L0[None]@W@L0.swapaxes(-1,-2)[None])
    result=dict(orientation=orient,relative=float(abs(ev-1).max()),log=float(abs(np.log(ev)).max()),rms=float(np.sqrt(np.mean(np.log(ev)**2))),
                endpoint_all_two_marks=best,selected_shift=choice,selected_macro=next(q['macro'] for q in terminal if q['beta']==choice),
                required=float(.3*D),selected_density_rms=float(np.sqrt(ener[-1,choice[0],choice[1]])),
                max_inverse_residual=max(logs),seconds=time.monotonic()-start)
    np.savez_compressed('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz',
                        coefficients=cf,chart_time=kn,Q=Q,origins=lift,registered_grams=W,H=np.array(H),log_density=density,endpoint_beta=trial_beta,material_weights_2p24=weights)
    Path('parallel-torus-positive-material-harmonic-registration-and-all-chord-differences.json').write_text(json.dumps(dict(summary=result,endpoint_tests=terminal)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
