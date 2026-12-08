"""Global weak Codazzi tests with the sharp pointwise convex hull of admissible shapes.

A strict negative continuous support integral would exclude this branch. Values
here are independently quadrature-tested and the exact maximizing test is stored
for later interval verification should a separation be observed.
"""
from pathlib import Path
import json,time
from fractions import Fraction
import numpy as np
from scipy import linalg
from scipy.spatial import cKDTree
import r940_enforce_one_elliptic_sign_on_all_five_torus_shapes_and_eliminate_the_gauss_and_focal_equations_before_periodic_reconstruction as previous
co=previous.co;CAP=previous.CAP

def loads(metric,p,modes):
    A,B,C,s,u,K=co.cartan(metric,p);rows=[]
    for i,j in modes:
        z=2*np.pi*(i*p[:,0]+j*p[:,1]);v=np.cos(z);d=-np.sin(z)
        for f,g in ((v,d),(-d,v)) if i or j else ((v,d),):
            fs=2*np.pi*i*g;fu=2*np.pi*j*g
            for f1,f2,s1,s2,u1,u2 in [(f,0,fs,0,fu,0),(0,f,0,fs,0,fu)]:
                a=(s1-s*f2)/A;c=(u2+u*f1-(B/A)*(s2+s*f1))/C
                twice=(s2+s*f1)/A+(u1-u*f2-(B/A)*(s1-s*f2))/C
                rows.append(np.stack([a+c,a-c,twice],axis=1))
    E=np.asarray(rows);area=A*C;weights=area/area.sum()
    return K,np.sqrt(weights),E

def project(z,K,sg):
    h,p,q=z.T;g=K>0;a=(CAP**2+K)/(2*CAP);b=(CAP**2-K)/(2*CAP)
    if min(min(a),min(b))<0:raise ArithmeticError('empty focal domain')
    rr=np.hypot(p,q);r0=np.minimum(rr,b);h0=sg*h
    H=np.where(g,sg*np.clip(h0,np.sqrt(np.maximum(0,K)),a),np.clip(h,-a,a))
    r=r0.copy()
    ix=np.flatnonzero(g&(h0<a)&(h0<np.sqrt(np.maximum(0,K+r0*r0))))
    if len(ix):
        k=K[ix];v=h0[ix];lo=np.sqrt(np.maximum(0,np.maximum(v,0)**2-k));hi=r0[ix]
        for _ in range(26):
            m=(lo+hi)/2;d=2*m-rr[ix]-v*m/np.sqrt(k+m*m)
            lo=np.where(d<=0,m,lo);hi=np.where(d>0,m,hi)
        r[ix]=(lo+hi)/2
        H[ix]=sg[ix]*np.sqrt(k+r[ix]*r[ix])
    zf=r/np.maximum(1.e-30,rr)
    return np.stack([H,p*zf,q*zf],axis=1)

def support(v,K,sg):
    m,p,q=v.T;d=np.hypot(p,q);a=(CAP**2+K)/(2*CAP);b=(CAP**2-K)/(2*CAP)
    w=sg*m;z=np.where(K>0,w*a,abs(m)*a)+d*b
    ix=(K>0)&(w<0)&(d*a<(-w)*b)
    z[ix]=-np.sqrt(K[ix]*np.maximum(0,w[ix]**2-d[ix]**2))
    return z

def assemble(metric,p,source_p,source_sign,modes):
    K,f,E=loads(metric,p,modes);ix=cKDTree(source_p,boxsize=1.).query(p)[1];sg=source_sign[ix]
    B=(E*f[None,:,None]).reshape(len(E),-1)
    H=B@B.T;v,U=np.linalg.eigh(H);sel=v>v[-1]*1.e-12
    n=U[:,sel].T/np.sqrt(v[sel,None]);D=np.ascontiguousarray(n@B)
    if np.max(abs(D@D.T-np.eye(len(D))))>1e-7:raise ArithmeticError('normalization')
    return K,f,E,sg,n,D

def judge(c,E,w,K,sg):
    V=np.einsum('i,ipj->pj',c,E);den=np.sqrt(np.sum((V*V)*(w*w)[:,None]))
    return float((w*w)@support(V,K,sg)/max(1e-30,den))

def main():
    st=time.monotonic();metric=co.target.Metric();area=json.loads(next(Path('area-narrow').rglob('tight-true-area-normalizer-of-the-same-prescribed-torus-metric.json')).read_text());a,b=map(Fraction,area['scale']);metric.c=float((a+b)/2);run=np.load(next(Path('constrained-cartan').rglob('gauss-exact-elliptic-branches-and-their-physical-world-increments.npz')))
    sd=co.System(metric,49,35);kk=sd.K>0;src=sd.p[kk];sign=run['phase_shared_sign'][kk]
    modes=[(i,j) for i in range(0,7) for j in range(-4,5) if i>0 or j>=0]
    p=co.grid(67,47);K,w,E,sg,n,D=assemble(metric,p,src,sign,modes)
    shape=previous.old.up(run['shape'][0],49,35,67,47);h,v,q=previous.unpack(shape)
    # Cofactors have opposite deviatoric entries from S; their allowed disks are rotational.
    x=project(np.stack([h,-v,-q],axis=1),K,sg)*w[:,None];y=x.copy();candidates=[];hist=[];best=10.;potential=None
    for it in range(401):
        m=D@x.ravel();cost=np.linalg.norm(m);c=-m@n
        val=judge(c,E,w,K,sg)
        if val<best:best=val;potential=c.copy()
        if it in (0,10,30,80,160,260,400):hist.append([it,float(cost),val,best])
        if cost<1.e-11:break
        z=y.ravel()-D.T@(D@y.ravel());xx=project(z.reshape(-1,3)/w[:,None],K,sg)*w[:,None]
        t=it/(it+3)
        y=xx+t*(xx-x);x=xx
    checks=[]
    for N,M,ds,dt in [(93,61,.271,.413),(127,83,.367,.193),(157,101,.173,.511)]:
        pt=(co.grid(N,M)+np.array([ds/N,dt/M]))%1
        k,wt,e=loads(metric,pt,modes);ins=cKDTree(src,boxsize=1.).query(pt)[1]
        checks.append([N,M,judge(potential,e,wt,k,sign[ins])])
    zr=x/w[:,None];eff=zr[:,0]**2-zr[:,1]**2-zr[:,2]**2-K
    out=dict(weak_test_components=len(E),independent_rank=len(D),source_nodal_signs=int(np.sum(sign>0)),training_best_support=best,independent_support=checks,
        weak_projection_history=hist,convex_candidate_moment=float(np.linalg.norm(D@x.ravel())),strong_Gauss_rms=float(np.sqrt((w*w)@(eff*eff))),
        strong_Gauss_max=float(abs(eff).max()),num_native_nodes=len(K),seconds=time.monotonic()-st)
    np.savez_compressed('global-fourier-codazzi-test-field-and-admissible-relaxed-curvature-fibers.npz',mode=modes,coeff=potential,coordinates=zr,points=p,branch=sg)
    Path('full-periodic-codazzi-support-and-sample-convex-shape-feasibility.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
