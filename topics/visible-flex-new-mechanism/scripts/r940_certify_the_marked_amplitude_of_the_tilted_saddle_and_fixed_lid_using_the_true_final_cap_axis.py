"""Quotient marked amplitudes under all rigid maps for four genuinely tilted initial saddle disks."""
import json,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
import directed as ar

ALPHA=[.08,-.08,.17,-.17]
U=np.tile(np.arange(16)*np.pi/8,3);P=np.repeat(.8352*np.array([.40,.75,1.]),16)
Z=np.array([0.,0.,1.])
def norm(v):return np.sqrt(np.sum(v*v,axis=-1))
def cap(p,u):
    return np.stack([p*np.cos(u)-p**3*np.cos(3*u)/3,p*np.sin(u)+p**3*np.sin(3*u)/3,p*p*np.cos(2*u)],axis=-1)
def data(a):
    Q=Rotation.from_rotvec([a,0,0]).as_matrix();Y=Rotation.from_rotvec(-np.pi/2*Z).as_matrix()
    X=cap(P,U)@Q.T+2.0048*Z
    T=cap(P,U+np.pi/2)@Q.T@Y.T+2.0048*Z
    return X,T,Y@Q@Z
def metric(w,V,X,T,g=.47010):
    V=np.atleast_2d(V);w=np.array(w)
    h=norm(w[:2]-V[:,:2]);z=w[2]-V[:,2]
    f=(T@w)[:,None]-X@V.T
    hi=f.max(axis=0);lo=f.min(axis=0)
    for B,S in ((.9416,0),(.9426+g,-g),(.9426,-2*g-.0004)):
        hi=np.maximum(hi,z*S+h*B);lo=np.minimum(lo,z*S-h*B)
    return (hi-lo)/2
def vec(ang):
    co=np.cos(ang[...,0]);si=np.sin(ang[...,0]);p=ang[...,1]
    return np.stack([si*np.cos(p),si*np.sin(p),co],axis=-1)
def fit(a):
    X,T,w0=data(a)
    q,p=np.meshgrid(np.linspace(0,np.pi,70),np.arange(100)*2*np.pi/100,indexing='ij')
    ang=np.stack([q.ravel(),p.ravel()],axis=-1);V=vec(ang)
    choices=[]
    for h in np.linspace(-.5,1.5,17):
        for bb in (-.025,0.,.025):
            w=(1-h)*Z+h*w0+np.array([0,bb,0])
            w/=norm(w)
            vals=metric(w,V,X,T);idx=np.argpartition(vals,10)[:10]
            best=float(vals.min())
            for j in idx[:4]:
                fun=lambda v:float(metric(w,vec(np.array(v)),X,T)[0])
                result=minimize(fun,ang[j],method='Nelder-Mead',options=dict(xatol=2e-12,fatol=2e-13,maxiter=280))
                best=min(best,float(result.fun))
            choices.append((best,w.tolist()))
    choices.sort(reverse=True)
    return choices[:5]
def ardot(v,w):return sum(a*b for a,b in zip(v,w))
def pointdata(a,ww):
    alp=ar.rat(str(a));sa=alp.sin();ca=alp.cos()
    def rot(n):return [n[0],ca*n[1]-sa*n[2],sa*n[1]+ca*n[2]]
    W=[ar.rat(str(x)) for x in ww];n=ar.root(ardot(W,W));W=[x/n for x in W]
    X=[];T=[]
    for p in (ar.q*ar.rat('.40'),ar.q*ar.rat('.75'),ar.q):
        for j in range(16):
            u=j*ar.pi/8
            x=rot(ar.cap(p,u,0)[0]);x[2]+=ar.H;X.append(x)
            t=rot(ar.cap(p,u+ar.pi/2,0)[0]);T.append([t[1],-t[0],t[2]+ar.H])
    return W,X,[ardot(W,t) for t in T]
def cell(face,i,j,d):
    e=ar.arb(1<<d)
    a=(2*ar.arb(i)/e-1).union(2*ar.arb(i+1)/e-1)
    b=(2*ar.arb(j)/e-1).union(2*ar.arb(j+1)/e-1)
    den=ar.root(1+a*a+b*b)
    # Because Arb products may forget that an interval is multiplied by itself, the squared norm
    # is at least one analytically. Intersect before dividing to keep the wide charts finite.
    den=den.max(1)
    v=[a,b]
    v.insert(face//2,ar.arb(-1 if face%2 else 1))
    return [x/den for x in v]
def bounds(W,V,X,T):
    f=[y-ardot(v,V) for y,v in zip(T,X)]
    h=ar.root((W[0]-V[0])**2+(W[1]-V[1])**2);z=W[2]-V[2]
    hi=[v.lower() for v in f];lo=[v.upper() for v in f]
    for B,S in ((ar.a,0),(ar.ell+ar.g,-ar.g),(ar.ell,-2*ar.g-ar.side)):
        hi.append((z*S+h*B).lower());lo.append((z*S-h*B).upper())
    return (max(hi)-min(lo))/2
def cover(a,w,target):
    W,X,T=pointdata(a,w);work=[(f,0,0,0) for f in range(6)];area=Fraction(0);vis=0;worst=2.
    remaining=[]
    while work:
        f,i,j,d=work.pop();vis+=1
        V=cell(f,i,j,d)
        z=bounds(W,V,X,T)
        if z>target:
            area+=Fraction(1,4**d);worst=min(worst,float(z.lower())-1e-12)
        elif d<17 and vis<195000:
            work.extend((f,2*i+s,2*j+t,d+1) for s in (0,1) for t in (0,1))
        else:remaining.append([f,i,j,d])
    assert area+sum((Fraction(1,4**d) for f,i,j,d in remaining),Fraction())==6
    return dict(checked=vis,area=str(area),unresolved=remaining,least_passing_lower=worst)
def main(out,index):
    out.mkdir(exist_ok=True,parents=True);a=ALPHA[index];choices=fit(a)
    print('ACTUAL_TILTED_CAP_AXIS_PROJECTION',a,choices,flush=True)
    best,w=choices[0]
    # Near equality the entire hard set has the independent cap-reflection alignment upper bound 2q².
    for precision in (1.5e-4,):
        threshold=np.floor((best-precision)*1e5)/1e5
        ans=cover(a,w,ar.rat(str(threshold)))
        ans.update(tilt=a,threshold=threshold,axis=w,numerical_candidates=choices)
        (out/'proof.json').write_text(json.dumps(ans,separators=(',',':')))
        print('DIRECTED_FULL_O3_TILTED_HARD_MARKS',a,threshold,ans['area'],len(ans['unresolved']),ans['checked'],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]))
