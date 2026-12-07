"""Initial and intermediate complete shoulders for the two exact positive polar caps.

Each end is a physical unit-speed curve with its prescribed first and second
derivatives. A common shooting direction is fitted for the middle. A quintic
position correction makes both joins C2 even at nonzero shooting residual.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull, cKDTree
import positive as hard

OUT = Path(os.environ.get('RESULTS_DIR','whole-turns'))
OUT.mkdir(exist_ok=True)
GL, GW = np.polynomial.legendre.leggauss(12)
GL, GW = (GL+1)/2, GW/2


def unit(x):
    return x/np.maximum(1e-15,np.linalg.norm(x,axis=-1,keepdims=True))


def dot(x,y):
    return np.sum(x*y,axis=-1)


def smooth(t):
    return t**3*(10-15*t+6*t*t)


def smooth_d(t):
    return 30*t*t*(1-t)**2


def smooth_dd(t):
    return 60*t*(1-t)*(1-2*t)


class Turn:
    def __init__(self,W,D,rturn,width=.12):
        self.P,self.T,self.K = W[:,0],W[:,1],W[:,3]
        c=np.clip(dot(self.T,D),-1,1)
        self.angle=np.arccos(c)
        U=D-c[:,None]*self.T
        if np.min(np.linalg.norm(U,axis=-1))<1e-7:
            raise ValueError('degenerate target great-circle plane')
        self.U=unit(U)
        self.B=np.cross(self.T,self.U)
        self.L=np.maximum(.12,rturn*self.angle/(1-width)+.020)
        self.width=width
        self.j=self.L*dot(self.K,self.U)
        self.g=(self.angle-width*self.j/2)/(1-width)
        self.k=self.L*dot(self.K,self.B)

    def tangent(self,x,derivative=False):
        w=self.width
        h=np.clip(x/w,0,1)
        l=np.clip((x-1+w)/w,0,1)
        integral=lambda z:z**3*(1-z/2)
        e=w*(h-integral(h))
        f=w*integral(l)
        theta=self.g*x+(self.j-self.g)*e-self.g*f
        bump=self.k*x*np.maximum(0,1-x/w)**3
        C,S=np.cos(theta)[...,None],np.sin(theta)[...,None]
        raw=C*self.T+S*self.U+bump[...,None]*self.B
        v=unit(raw)
        if not derivative:
            return v
        slope=self.g+(self.j-self.g)*(1-h*h*(3-2*h))-self.g*l*l*(3-2*l)
        db=self.k*np.maximum(0,1-x/w)**2*(1-4*x/w)
        dv=slope[...,None]*(-S*self.T+C*self.U)+db[...,None]*self.B
        dv=(dv-dot(v,dv)[...,None]*v)/np.linalg.norm(raw,axis=-1,keepdims=True)
        return v,dv/self.L[...,None]

    def eval(self,x):
        accum=np.zeros(x.shape+(3,))
        for low,high in [(0,self.width),(self.width,1-self.width),(1-self.width,1)]:
            dx=np.clip(x-low,0,high-low)
            for s,w in zip(GL,GW):
                accum+=self.tangent(low+dx*s)*(w*dx)[...,None]
        return self.P+accum*self.L[...,None]


def spectral(z,order):
    freq=np.fft.rfftfreq(z.shape[1])*z.shape[1]
    k=(1j*freq)**order
    if order%2==1 and z.shape[1]%2==0:
        k[-1]=0
    return np.fft.irfft(np.fft.rfft(z,axis=1)*k[None,:,None],n=z.shape[1],axis=1)


def material(z,angle,rturn,phase,lam0=16,psi=np.pi/2,hzero=-1.908):
    ang=np.array(angle)
    q=np.full(ang.shape,hard.Q)
    lam=lam0**(2*phase**3-1)
    h=hzero-.30*phase
    top,nt=hard.polar(q,ang,lam)
    low,nl=hard.polar(q,ang-psi,lam)
    O=np.array([[np.cos(psi),-np.sin(psi),0],[np.sin(psi),np.cos(psi),0],[0,0,-1.]])
    low=low@O.T
    low[:,0,2]+=2*h
    nl=nl@O.T
    D=unit(low[:,0]-top[:,0])
    one=np.ones(len(ang))
    for _ in range(52):
        a,b=Turn(top,D,rturn),Turn(low,-D,rturn)
        D=unit(.60*D+.40*unit(b.eval(one)-a.eval(one)))
    a,b=Turn(top,D,rturn),Turn(low,-D,rturn)
    start,finish=a.eval(one),b.eval(one)
    md=finish-start
    m=np.linalg.norm(md,axis=-1)
    correction=md-D*m[:,None]
    length=a.L+m+b.L
    L0=3.75
    x=np.array(z)[:,None]
    s=L0*x+(length-L0)*smooth(x)
    speed=1+(length/L0-1)*smooth_d(x)
    accel=(length-L0)/L0**2*smooth_dd(x)
    if np.min(speed)<=0 or np.min(m)<=.04:
        raise ValueError('nonpositive material speed or middle length')
    sa=np.clip(s/a.L,0,1)
    sb=np.clip((length-s)/b.L,0,1)
    v=np.clip((s-a.L)/m,0,1)
    pa=a.eval(sa)
    tpa,dpa=a.tangent(sa,True)
    pb=b.eval(sb)
    tpb,dpb=b.tangent(sb,True)
    pm=start+v[...,None]*m[:,None]*D+smooth(v)[...,None]*correction
    tm=D+(smooth_d(v)/m)[...,None]*correction
    km=(smooth_dd(v)/m**2)[...,None]*correction
    choose=lambda aa,bb,cc:np.where((s<=a.L)[...,None],aa,np.where((s>=a.L+m)[...,None],cc,bb))
    X=choose(pa,pm,pb)
    V=choose(tpa,tm,-tpb)
    K=choose(dpa,km,dpb)
    Fs=V*speed[...,None]
    Fss=K*speed[...,None]**2+V*accel[...,None]
    W=np.stack([X,Fs,spectral(X,1),Fss,spectral(Fs,1),spectral(X,2)],axis=2)
    target=low.copy()
    target[:,1]*=-1
    target[:,4]*=-1
    audit=float(max(np.abs(W[0]-top).max(),np.abs(W[-1]-target).max()))
    W[0]=top
    W[-1]=target
    return W,dict(L0=L0,minimum_speed=float(speed.min()),length=length,middle=m,
               correction=np.linalg.norm(correction,axis=-1),pre_endpoint_audit=audit,
               O=O,h=h,lam=lam)


def value(W,angle,geom,full=False):
    T,U=W[:,:,1],W[:,:,2]
    cross=np.cross(T,U)
    den=np.linalg.norm(cross,axis=-1)
    N=unit(cross)
    E,F,G=dot(T,T),dot(T,U),dot(U,U)
    b,c,d=(dot(N,W[:,:,i]) for i in (3,4,5))
    h=(G*b-2*F*c+E*d)/(2*den**2)
    gauss=(b*d-c*c)/den**2
    kap=np.abs(h)+np.sqrt(np.maximum(0,h*h-gauss))
    Y=W[:,:,0].reshape(-1,3)
    n=N.reshape(-1,3)
    q,u=np.meshgrid(np.linspace(0,hard.Q,21),angle,indexing='ij')
    X,HN=hard.polar(q,u,geom['lam'])
    core=X[:,:,0].reshape(-1,3)
    ncore=HN.reshape(-1,3)
    under=core@geom['O'].T
    under[:,2]+=2*geom['h']
    P=np.vstack([Y,core,under])
    n=np.vstack([n,ncore,ncore@geom['O'].T])
    r=hard.R
    inn=P-r*n
    def diam(points):
        ids=ConvexHull(points).vertices
        pts=points[ids]
        return max(np.linalg.norm(pts[i:i+32,None]-pts[None],axis=-1).max() for i in range(0,len(pts),32))
    subs=np.arange(0,len(P),3)
    trees=[cKDTree(x) for x in (P,inn,P+r*n)]
    ordinary=[trees[0].query(x[subs],workers=1)[0].min()-r for x in [inn,P+r*n]]
    mixed=trees[1].query((P+r*n)[subs],workers=1)[0].min()-2*r
    gram=np.stack([E,F,G],-1)
    return dict(kappa=float(kap.max()),worst_index=np.unravel_index(kap.argmax(),kap.shape),
            k90=float(np.quantile(kap,.9)),metric_min_area=float(den.min()),D=float(diam(P)),
            insideD=float(diam(inn)+2*r),ordinary=list(map(float,ordinary)),opposite=float(mixed),
            real_min_length=float(geom['length'].min()),real_max_length=float(geom['length'].max()),
            middle_min=float(geom['middle'].min()),middle_correction_max=float(geom['correction'].max()),
            mean_radius_metric_angle_change=np.max(np.abs(gram-gram.mean(1,keepdims=True)),axis=(0,1)).tolist(),
            pre_endpoint_audit=geom['pre_endpoint_audit'],minimum_material_speed=geom['minimum_speed']),N


if __name__=='__main__':
    phase=float(os.environ['PHASE'])
    rt=float(os.environ['TURN_RADIUS'])
    rec=[]
    for na,nr in [(128,97),(256,193)]:
        theta=np.arange(na)*2*np.pi/na
        u=np.linspace(0,1,nr)
        W,geom=material(u,theta,rt,phase)
        row,N=value(W,theta,geom)
        row['worst_index']=list(map(int,row['worst_index']))
        rec.append(row)
        if na==256:
            np.savez_compressed(OUT/'actual-whole-positive-shoulder.npz',radial=u,theta=theta,W=W,N=N,**geom)
        print('WHOLE_SHOULDER',phase,rt,na,json.dumps(row),flush=True)
    (OUT/'geometry.json').write_text(json.dumps(rec,indent=2))
