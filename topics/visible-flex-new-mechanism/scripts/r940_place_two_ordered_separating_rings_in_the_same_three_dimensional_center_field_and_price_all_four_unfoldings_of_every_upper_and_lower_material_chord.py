"""Use two ordered crossings, both actual signed circles and their joint solid-support width."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.ndimage import label,generate_binary_structure
from scipy.stats import qmc
import evaluate as old
from field import Hard,directions
from lid import GSPAN

def restore_grid(path,H):
    with np.load(path) as d:axes=[d[n] for n in ('x','y','z')];margin=d['five_gaps'].min(axis=-1)
    pos=tuple(np.abs(a-v).argmin() for a,v in zip(axes,(0,0,-.625)))
    out=[]
    for tol in (.004,.003,.002,.001,0.,-.004,-.02,-.11):
        comp,n=label(margin>tol,structure=generate_binary_structure(3,1))
        group=comp[pos]
        if not group:continue
        ij=np.array(np.nonzero(comp==group)).T
        xyz=np.stack([a[j] for a,j in zip(axes,ij.T)],axis=-1)
        probes=[]
        for point in ([0,0,H-1.15],[3.5,0,2.8],[-3.5,0,2.8],[0,3.5,2.5],[0,-3.5,2.5]):
            j=np.argmin(old.nr(xyz-point))
            probes.append([point,xyz[j].tolist(),float(np.linalg.norm(xyz[j]-point))])
        out.append([tol,len(ij),xyz.min(axis=0).tolist(),xyz.max(axis=0).tolist(),probes])
    return out

def material(X,a,c):
    nu=X.shape[1]
    I=np.unique(np.r_[np.arange(0,len(X),max(1,len(X)//15)),len(X)-1])
    J=np.arange(0,nu,max(1,nu//64));u=2*np.pi*np.arange(96)/96;n=np.c_[np.cos(u),np.sin(u)]
    Q=[]
    for rad,z in ((a,0.),(a+.002,0.),(0.,-2*GSPAN-old.E),(.6*a,-2*GSPAN-old.E),(a,-2*GSPAN-old.E)):
        Q.append(np.c_[rad*n,np.full(len(u),z)])
    # These angles are away from the smoothed joins and give actual stadium support arcs.
    at=np.abs(c*np.sin(u))>old.SM
    for th in (0.,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2):
        # Non-end ramp shifts on the central circular arc are constant in each coordinate.
        w=old.G*np.sin(th);z=-old.G*(1-np.cos(th))
        # These two sets are only auxiliary near-exact samples for the finite path screen.
        xy=(a+.004+w)*n[at]+np.stack([np.zeros(at.sum()),np.where(np.sin(u[at])>0,c,0.)],axis=1)
        for zz in (z,-2*GSPAN-old.E-z):
            Q.append(np.c_[xy,np.full(len(xy),zz)])
    Q=np.unique(np.concatenate(Q),axis=0)
    P=X[I][:,J].reshape(-1,3);maximum=np.zeros((len(P),len(Q)))
    for j in range(0,nu//4+1,max(1,nu//96)):
        t=2*np.pi*j/nu
        Y=X[I][:,(J+j)%nu].reshape(-1,3).copy()
        xx,yy=Y[:,0].copy(),Y[:,1].copy()
        Y[:,0]=np.cos(t)*xx+np.sin(t)*yy;Y[:,1]=-np.sin(t)*xx+np.cos(t)*yy
        for ib in range(0,len(P),64):
            sl=slice(ib,ib+64)
            maximum[sl]=np.maximum(maximum[sl],np.sum((Y[sl,None]-Q[None])**2,axis=-1))
    return P,Q,maximum

def prices(e,P,Q,maxsq,allp):
    p=(P@e)[:,None];q=(Q@e)[None,:]
    perp=np.sum(P*P,axis=1)[:,None]+np.sum(Q*Q,axis=1)[None,:]-2*P@Q.T-(p-q)**2
    T=np.sqrt(np.maximum(0.,maxsq-perp))
    # The unchanged chord already pays labels for which its axial variation exceeds T.
    improve=T>np.abs(q-p)+1e-8
    i,j=np.nonzero(improve)
    t=T[i,j];p=p[i,0];q=q[0,j]
    if not len(t):return np.zeros(len(allp))
    h0=(t-q-p)*.5;b0=(t+q-p)*.5;upper=(t+q+p)*.5
    return np.array([max(0.,np.max(np.where(h<upper,np.minimum(h0,b0-h),0.))) for h in allp])
def cone_upper(w,e,H):
    h,a,gamma=w[:,0],w[:,3],w[:,4]
    c=np.cos(gamma);s=np.sin(gamma)
    d=np.minimum(1.,(1+2*c-a)/(1+c))-1.e-7
    top=h+1-s
    for fraction in (.30,.60,.85,1.):
        depth=d*fraction;hole=np.maximum(0.,a-(2-depth)*c)
        level=h-depth*s
        ok=(depth>0)&(np.minimum(level-(H-depth)*e[2],level-(-2*GSPAN-old.E+depth)*e[2])>hole+1.e-6)
        top=np.maximum(top,np.where(ok,h+1+s+2*depth,-1000.))
    return top
def circle_fields(W,e,f,g,hard):
    angle=np.arange(40)*2*np.pi/40
    U=np.cos(angle)[:,None]*f+np.sin(angle)[:,None]*g
    C=W[:,0,None]*e+W[:,1,None]*f+W[:,2,None]*g
    X=C[:,None,:]+W[:,3,None,None]*U
    c=np.cos(W[:,4]);s=np.sin(W[:,4])
    N=c[:,None,None]*U+s[:,None,None]*e
    signed=[(X+i*N).reshape(-1,3) for i in (-1,0,1)]
    gaps=[]
    for i,j,m in old.pairs:
        Z=signed[i+1]
        gaps.append(np.minimum(hard.near[j+1].query(Z)[0],
                               hard.lower(Z,j)).reshape(len(W),len(U)).min(axis=1)-m)
    D=np.maximum(2+2*np.abs(W[:,3]-c),2+hard.far(signed[0],False).reshape(len(W),len(U)).max(axis=1))
    return np.stack(gaps,axis=1).min(axis=1),D,C
def options(k,num,e,f,g,hard,H,seed):
    # The circle plane price depends on h only. Preserve the geometry across the entire height range.
    low=np.array([.40,-3.25,-.35,1.01,-1.43]);high=np.array([3.80,3.25,5.10,2.00,1.43])
    W=qmc.Sobol(5,scramble=True,seed=seed).random_base2(num)*(high-low)+low
    c=np.cos(W[:,4]);s=np.sin(W[:,4])
    keep=W[:,3]**2>=1.+s*s
    W=W[keep]
    support=cone_upper(W,e,H)
    opposing=max(1.-np.min(hard.points[0]@e),hard.ell*np.linalg.norm(e[:2])+max(0,-e[1]*hard.c)+old.G*(1+e[2]))
    idx=np.flatnonzero(support+opposing<10.03);W=W[idx];support=support[idx]
    GG=[];DD=[];CC=[]
    for ib in range(0,len(W),96):
        v,d,ce=circle_fields(W[ib:ib+96],e,f,g,hard);GG.extend(v);DD.extend(d);CC.extend(ce)
    GG=np.array(GG);DD=np.array(DD);CC=np.array(CC).reshape(-1,3)
    surplus=np.minimum.reduce([GG,10-DD,10-opposing-support])
    # Admit small negative margins to report the controlling single-face deficit if no construction survives.
    accept=[];edges=np.arange(.4,3.91,.25)
    for lo,hi in zip(edges[:-1],edges[1:]):
        cand=np.flatnonzero((W[:,0]>=lo)&(W[:,0]<hi)&(surplus>-.25))
        accept.extend(cand[np.argsort(-surplus[cand])[:55]])
    j=np.array(accept,int)
    return W[j],CC[j],GG[j],DD[j],support[j],surplus[j]
def interact(A,B,e):
    W,X,g1,D1,H1,S1=A;V,Y,g2,D2,H2,S2=B
    if not len(W) or not len(V):return None
    perp=X[:,None,:]-Y[None,:,:]-(W[:,None,0]+V[None,:,0])[...,None]*e
    radius=old.nr(perp);hs=W[:,None,0]+V[None,:,0]
    si=np.sin(W[:,4])[:,None];sj=np.sin(V[:,4])[None,:]
    ci=np.cos(W[:,4])[:,None];cj=np.cos(V[:,4])[None,:]
    B1=W[:,3,None];B2=V[None,:,3];gap=np.minimum(g1[:,None],g2[None,:])
    for i,j,n in old.pairs:
        r1=np.abs(B1+i*ci);r2=np.abs(B2+j*cj)
        dxy=np.maximum(0,np.maximum(np.abs(r1-r2)-radius,radius-r1-r2))
        gap=np.minimum(gap,np.hypot(hs+i*si+j*sj,dxy)-n)
    diam=np.maximum(np.maximum(D1[:,None],D2[None,:]),2+np.hypot(hs-si-sj,radius+B1-ci+B2-cj))
    return np.minimum.reduce([gap,10-diam,10-(H1[:,None]+H2[None,:]),
                              np.broadcast_to(S1[:,None],gap.shape),np.broadcast_to(S2[None,:],gap.shape)]),gap,diam
def run(src,k,cache,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with np.load(src) as data:X,N,L,H,a=old.realdisk(data,k)
    with np.load(next(Path(cache).rglob('received-upper-working-labels.npz'))) as d:
        hard=Hard(d['X'],d['N'],a,(.56,.42)[k],directions())
    routes=restore_grid(next(Path(cache).rglob('center-work-field.npz')),H)
    print('ORIGINAL_FINE_THRESHOLD_COMPONENTS',k,json.dumps([(r[0],r[1],r[2],r[3],r[4][0]) for r in routes]),flush=True)
    P,Q,mm=material(X,a,hard.c);base=np.arange(.4,3.951,.025)
    all_rows=[];coeff={}
    for station,(az,el) in enumerate([(0,0),(30,0),(60,0),(90,0),(120,0),(150,0),(0,18),(45,18),(90,18),(135,18)]):
        e,f,g=old.basis(az,el)
        A=options(k,12,e,f,g,hard,H,47291+k*31+station)
        B=options(k,12,-e,-f,g,hard,H,37021+k*41+station)
        price=prices(e,P,Q,mm,base)
        props=interact(A,B,e)
        coeff[str(station)]=dict(az=az,el=el,hs=base.tolist(),req=price.tolist(),kept=[len(A[0]),len(B[0])])
        if props is None:continue
        geo,gap,diam=props
        # Round down the first height before querying the monotone required second height.
        js=np.maximum(0,np.searchsorted(base,A[0][:,0],side='right')-1)
        money=B[0][None,:,0]-price[js,None]
        score=np.minimum(geo,money)
        order=np.argsort(score.ravel())[::-1][:8]
        idx0,idx1=np.unravel_index(order,score.shape)
        for i,j in zip(idx0,idx1):
            all_rows.append(dict(az=az,el=el,wplus=A[0][i].tolist(),wminus=B[0][j].tolist(),
                                 cplus=A[1][i].tolist(),cminus=B[1][j].tolist(),geom=geo[i,j],signed=gap[i,j],
                                 diam=diam[i,j],directional_diameter=A[4][i]+B[4][j],
                                 path_price=money[i,j],score=score[i,j]))
    all_rows.sort(key=lambda z:-z['score'])
    bundle=dict(routes=routes,thresholds=coeff,pairs=all_rows)
    (out/'two-ordered-circle-prices.json').write_text(json.dumps(bundle))
    np.savez_compressed(out/'true-maximum-future-chords.npz',P=P,Q=Q,maximum_sq=mm)
    print('TWO_SIMPLE_ORDERED_RECEIVERS',k,json.dumps(all_rows[:4]),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4])
