"""Closed Cartesian trial from a true negative-curvature disk to a developable disk.

Outputs are finite quadrature and sampling experiments, not existence certificates.
Each sigma uses a different exact north disk. Refinement/iterations at fixed sigma
can be run with --start. Only sigma=1 is the unscaled R=.60,Y=2.5 donor.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.optimize import brentq, minimize
from copy import copy
from scipy.spatial import ConvexHull, distance
from scipy.spatial.transform import Rotation

R, Y, FLAT = .60, 2.5, .075
END_PHASE=0.
MATCHED=False
P0 = np.array([1/Y, 0., np.arccosh(Y)-np.sqrt(1-Y**-2)])
N0 = np.array([np.sqrt(1-Y**-2), 0., 1/Y])
EA = np.array([-1/Y, 0., np.sqrt(1-Y**-2)])
EB = np.array([0., 1., 0.])
P1 = P0 - .8*N0
H = np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
              [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
GX, GW = np.polynomial.legendre.leggauss(12)
GX, GW = (GX+1)/2, GW/2
SLOTS = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
MARKS = ((.027,.014,.009,.000010),(-.019,.029,.011,.000016),(-.031,-.019,.012,.000024))

def dot(x,y):
    return np.sum(x*y,axis=-1)

def ray(u,der=0):
    return np.cos(u+der*np.pi/2)[:,None]*EA+np.sin(u+der*np.pi/2)[:,None]*EB

def front(s,u,sigma):
    if sigma==0:
        a=ray(u); x=P0+np.broadcast_to(s,u.shape)[:,None]*a
        return np.array([x,a,np.zeros_like(x)]),np.broadcast_to(N0,x.shape)
    ch,sh=np.cosh(sigma*s),np.sinh(sigma*s)
    den=ch-sh*np.cos(u); r=den/Y; rs=(sh-ch*np.cos(u))/Y
    v=Y*sh*np.sin(u)/den; az=r*Y*np.sin(u)/den**2
    c,b,w=np.cos(v),np.sin(v),np.sqrt(1-r*r)
    x=np.column_stack([r*c,r*b,np.arccosh(1/r)-w])
    n=np.column_stack([w*c,w*b,r])
    a=np.column_stack([rs*c-az*b,rs*b+az*c,-w*rs/r])
    l=(1-az**2)*r/w-az**2*w/r
    return np.array([P0+(x-P0)/sigma,a,(sigma*l)[:,None]*n]),n

def front_angles(s,u,sigma):
    base=front(s,u,sigma)[0]; th=np.arange(12)*np.pi/6; eps=.018
    ring=np.array([front(s,u+eps*np.exp(1j*t),sigma)[0] for t in th])
    return [base,*[(math.factorial(d)/eps**d*np.einsum('i,ijuc->juc',
            np.exp(-1j*d*th)/len(th),ring)).real for d in (1,2)]]

def matched_angle(x,rf,z,bend,d):
    out=np.zeros_like(x); scales=(math.cos(1.446636551),math.cos(.772005115))
    for j,sc in enumerate(scales):
        length=rf*(1-sc); t=np.maximum(0,(x-rf*sc)/length)
        for i in range(4):
            k=4+i; coef=z[7+4*j+i]+(bend if j==0 and i==0 else 0.)
            out+=coef*math.factorial(k)/math.factorial(k-d)*t**(k-d)/length**d
    return out

def angle(x,rf,z,bend):
    if MATCHED:
        return matched_angle(x,rf,z,bend,0),matched_angle(x,rf,z,bend,1)

    # Cubic-flat activation in the derivative at the two straight lines.
    t=np.maximum(0,(abs(x)-FLAT)/(rf-FLAT)); side=np.sign(x); w=.12
    b=np.minimum(np.minimum(t,1-t)/w,1.).clip(0,1)
    rate=b**3*(10+b*(-15+6*b)); integral=b**4*(2.5+b*(-3+b))
    phi=np.where(t<w,w*integral,np.where(t>1-w,1-w-w*integral,t-w/2))
    theta=side*bend*phi/(1-w); der=bend*rate/((1-w)*(rf-FLAT))
    coeff=np.where((x>=0)[...,None],z[11:15],z[7:11])
    for j in range(4):
        a,b=j+4,3-j; c=math.comb(7,a); basis=c*t**a*(1-t)**b
        d=c*a*t**(a-1)*(1-t)**b
        if b:
            d-=c*b*t**a*(1-t)**(b-1)
        theta+=coeff[...,j]*basis
        der+=coeff[...,j]*d*side/(rf-FLAT)
    return theta,der

def end_jet(r,u,z,bend):
    u=u+END_PHASE; rf=np.exp(z[3]); q=r*np.sin(u); y=r*np.cos(u); size=abs(q)
    rot=Rotation.from_rotvec(z[4:7]).as_matrix(); h=np.minimum(size,FLAT); w=np.zeros_like(h)
    # Split quadrature at all transitions of the angle polynomial.
    cuts=(np.array([FLAT,rf*math.cos(1.446636551),rf*math.cos(.772005115),rf]) if MATCHED else FLAT+(rf-FLAT)*np.array([0.,.12,.88,1.]))
    for left,right in zip(cuts[:-1],cuts[1:]):
        length=np.maximum(0,np.minimum(size,right)-left)
        theta,_=angle(np.sign(q)[:,None]*(left+length[:,None]*GX),rf,z,bend)
        h+=length*(np.cos(theta)@GW); w+=length*(np.sin(theta)@GW)
    theta,curv=angle(q,rf,z,bend); tangent=np.cos(theta)[:,None]*EB+np.sin(theta)[:,None]*N0
    normal=np.cos(theta)[:,None]*N0-np.sin(theta)[:,None]*EB
    x=z[:3]+(y[:,None]*EA+np.sign(q)[:,None]*(h[:,None]*EB+w[:,None]*N0))@rot.T
    a=(np.sin(u)[:,None]*tangent+np.cos(u)[:,None]*EA)@rot.T
    ss=((np.sin(u)**2*curv)[:,None]*normal)@rot.T
    return np.array([x,-a,ss]),normal@rot.T

def end_angles(u,z,bend):
    rf=np.exp(z[3]); rot=Rotation.from_rotvec(z[4:7]).as_matrix(); ea=EA@rot.T
    base,n=end_jet(rf,u,z,bend); u=u+END_PHASE; q=rf*np.sin(u); y=rf*np.cos(u); su=np.sin(u); cu=np.cos(u)
    th,k=angle(q,rf,z,bend)
    tan=(np.cos(th)[:,None]*EB+np.sin(th)[:,None]*N0)@rot.T
    hr=rf-FLAT; w=.12; t=np.maximum(0,(abs(q)-FLAT)/hr)
    b=np.clip(np.minimum(t,1-t)/w,0,1); left=(t<w)&(abs(q)>FLAT); right=t>1-w
    d1=(left.astype(float)-right.astype(float))*30*b**2*(1-b)**2/w
    d2=(left|right)*60*b*(1-b)*(1-2*b)/w**2
    kp=bend*np.sign(q)*d1/((1-w)*hr**2); kpp=bend*d2/((1-w)*hr**3)
    coeff=np.where((q>=0)[:,None],z[11:15],z[7:11])
    for a in range(4,8):
        b=7-a; pol=np.r_[np.zeros(a),[math.comb(7,a)*math.comb(b,i)*(-1)**i for i in range(b+1)]]
        for d,out in ((2,kp),(3,kpp)):
            out+=coeff[:,a-4]*np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(pol,d))*(np.sign(q)/hr)**d
    if MATCHED:
        kp,kpp=matched_angle(q,rf,z,bend,2),matched_angle(q,rf,z,bend,3)
    def scale(v,a):
        return a[:,None]*v
    tp=scale(n,k*y); np1=scale(tan,-k*y)
    tpp=scale(n,kp*y*y-k*q)-scale(tan,(k*y)**2)
    npp=scale(tan,-kp*y*y+k*q)-scale(n,(k*y)**2)
    f=su**2*k; fp=2*su*cu*k+su**2*kp*y
    fpp=2*(cu**2-su**2)*k+4*su*cu*kp*y+su**2*(kpp*y*y-kp*q)
    dx=scale(tan,y)-q[:,None]*ea
    dxx=scale(tan,-q)+scale(n,k*y*y)-y[:,None]*ea
    da=scale(tan,-cu)-scale(tp,su)+su[:,None]*ea
    daa=scale(tan,su)-scale(tp,2*cu)-scale(tpp,su)+cu[:,None]*ea
    return [base,np.array([dx,da,scale(n,fp)+scale(np1,f)]),
            np.array([dxx,daa,scale(n,fpp)+scale(np1,2*fp)+scale(npp,f)])]

def chord_bound(z,bend):
    rf=np.exp(z[3]); pts=end_jet(rf,np.arange(4)*np.pi/2,z,bend)[0][0]
    return abs(np.linalg.norm(pts[0]-pts[2])-np.linalg.norm(pts[1]-pts[3]))/2

def trig(u,k,d):
    if k<0:
        return (-k)**d*np.sin(-k*u+d*np.pi/2)
    return k**d*np.cos(k*u+d*np.pi/2)

class Bridge:
    def __init__(self,sigma,args,nt,nu,K=None,J=None):
        self.s=sigma; self.a=args; self.witness=[]; self.nt=nt; self.nu=nu
        self.K=args.K if K is None else K; self.J=args.J if J is None else J
        self.L=args.L; self.t=t=np.linspace(0,1,nt); self.u=u=np.arange(nu)*2*np.pi/nu
        sp=BSpline(np.r_[np.zeros(6),np.arange(1,self.J)/self.J,np.ones(6)],np.eye(self.J+5),5)
        bs=[sp(t,d)[:,3:-3]/self.L**d for d in range(3)]
        ang=[np.array([trig(u,k,d) for k in range(-self.K,self.K+1)]) for d in range(3)]
        self.m=(self.J-1)*(2*self.K+1); self.D=[]; self.hm=[]; self.base=[]
        q=front_angles(R,u,sigma)
        for a,b in SLOTS:
            self.D.append(np.einsum('ti,ju->tuij',bs[a],ang[b]).reshape(nt*nu,-1))
            h=np.array([np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(z,a))
                        /self.L**a for z in H]).T*np.array([1,self.L,self.L**2]*2)
            self.hm.append(h); self.base.append(np.einsum('tj,juc->tuc',h[:,:3],q[b]).reshape(-1,3))
        self.base=np.array(self.base)
        if args.source_fans:
            self.add_source_fans()
        rng=np.random.default_rng(518); dirs=rng.normal(size=(60,3))
        self.dirs=np.vstack([np.eye(3),dirs/np.linalg.norm(dirs,axis=1)[:,None]])
        aa,rr=np.meshgrid(np.arange(64)*np.pi/32,np.linspace(R/12,R,12))
        self.front=np.vstack([P0,front(rr.ravel(),aa.ravel(),sigma)[0][0]])
        self.frontpr=self.front@self.dirs.T

    def add_source_fans(self):
        # True forward tractricoid jets on a short collar. Angular changes there
        # start only in 16 compact sectors touching a characteristic direction.
        s=self.t*self.L; cutlo=.045; cuthi=.17; width=cuthi-cutlo
        tt=np.clip((s-cutlo)/width,0,1); outside=(s<=cutlo)|(s>=cuthi)
        chi=[tt**3*(10-15*tt+6*tt**2),30*tt**2*(1-tt)**2/width,
             60*tt*(1-tt)*(1-2*tt)/width**2]
        chi[1][outside]=0; chi[2][outside]=0
        frontjets=[front_angles(R+x,self.u,self.s) if x<cuthi else None for x in s]
        od=self.D; oh=self.hm; ob=self.base; self.D=[]; self.hm=[]; self.base=[]
        rho=self.s*R; ch,sh=np.cosh(rho),np.sinh(rho)
        roots=[]
        for sign in (-1,1):
            def char(u):
                return ch*np.cos(u)-sh-sign*(ch-sh*np.cos(u))**2/Y
            r=brentq(char,0,np.pi); roots.extend([r,-r])
        for a,b in SLOTS:
            D=0; h=0; base=0
            for i in range(a+1):
                slot=SLOTS.index((a-i,b)); comb=math.comb(a,i)
                w=chi[i]; wf=(1-w if i==0 else -w)
                D=D+comb*w[:,None,None]*od[slot].reshape(self.nt,self.nu,-1)
                h=h+comb*w[:,None]*oh[slot]
                tr=np.array([f[b][a-i] if f is not None else np.zeros((self.nu,3)) for f in frontjets])
                base=base+comb*(w[:,None,None]*ob[slot].reshape(self.nt,self.nu,3)+wf[:,None,None]*tr)
            extra=[]
            for root in roots:
                du=(self.u-root+np.pi)%(2*np.pi)-np.pi
                for length,gamma in ((.18,.38),(.38,.57)):
                    tau=s[:,None]/length; v=1-tau; q=tau-(du/gamma)**2
                    on=(v>0)&(q>0); q=np.maximum(q,0); v=np.maximum(v,0)
                    qd=-2*du/gamma**2
                    d={(0,0):q**3*v**3,(1,0):(3*q**2*v**3-3*q**3*v**2)/length,
                       (0,1):3*q**2*v**3*qd,(2,0):(6*q*v**3-18*q**2*v**2+6*q**3*v)/length**2,
                       (1,1):(6*q*v**3-9*q**2*v**2)*qd/length,
                       (0,2):6*q*v**3*qd**2-6*q**2*v**3/gamma**2}
                    extra.append(64*on*d[a,b])
                    odd=d[a,b]*du/gamma
                    if b:
                        odd+=b*d[a,b-1]/gamma
                    extra.append(64*on*odd)
            D=np.concatenate([D,np.stack(extra,axis=-1)],axis=-1)
            self.D.append(D.reshape(self.nt*self.nu,-1)); self.hm.append(h); self.base.append(base.reshape(-1,3))
        self.base=np.array(self.base); self.m=self.D[0].shape[1]

    def endpoint(self,z):
        q=end_angles(self.u,z,self.a.bend)
        return np.array([np.einsum('tj,juc->tuc',self.hm[j][:,3:],q[b]).reshape(-1,3)
                         for j,(a,b) in enumerate(SLOTS)])

    def fields(self,v):
        co=v[:-15].reshape(3,-1)
        return self.base+self.endpoint(v[-15:])+np.array([a@co.T for a in self.D])

    def guess(self):
        t=np.linspace(0,1,2049); w=self.a.flat_buffer
        q=np.clip((t-w)/(1-2*w),0,1); ramp=np.minimum(np.minimum(q/.09,(1-q)/.09),1.)
        rate=.5-.5*np.cos(np.pi*ramp); th=cumulative_trapezoid(rate,t,initial=0); th*=np.pi/th[-1]
        rr=R+self.L*cumulative_trapezoid(np.cos(th),t,initial=0)
        zz=-self.L*cumulative_trapezoid(np.sin(th),t,initial=0)
        z=np.r_[P0+zz[-1]*N0,np.log(self.a.rf),np.zeros(11)]
        z[4:7]=END_PHASE*N0
        target=P0+np.interp(self.t,t,rr)[:,None,None]*ray(self.u)+np.interp(self.t,t,zz)[:,None,None]*N0
        co=np.linalg.lstsq(self.D[0],target.reshape(-1,3)-self.base[0]-self.endpoint(z)[0],rcond=1e-11)[0].T
        return np.r_[co.ravel(),z]

    def forms(self,v):
        X,S,U,SS,SU,UU=self.fields(v); E=dot(S,S); G=dot(U,U); F=dot(S,U)
        N=np.cross(S,U); ar=np.maximum(np.linalg.norm(N,axis=1),1e-12); N/=ar[:,None]
        l,m,n=dot(SS,N),dot(SU,N),dot(UU,N)
        mu=(l*G+n*E-2*m*F)/(2*ar**2); dis=np.sqrt(np.maximum(0,mu*mu-(l*n-m*m)/ar**2))
        k=mu+np.where(mu>=0,dis,-dis)
        return X,S,U,SS,SU,UU,E,G,F,N,ar,l,m,n,k

    def energy(self,v,grad=False):
        X,S,U,SS,SU,UU,E,G,F,N,ar,l,m,n,k=self.forms(v); z=v[-15:]
        def mean(q):
            return np.repeat(q.reshape(self.nt,self.nu,-1).mean(1),self.nu,axis=0).reshape(q.shape)
        e=np.maximum(mean(E),1e-12); g=np.maximum(mean(G),1e-12); den=np.sqrt(e*g); f=F/den
        kw,klim,gw,ww=self.a.kw,self.a.kmax,self.a.gauge,self.a.ww
        kr=kw*np.maximum(abs(k)/klim-1,0.)
        pr=np.vstack([X@self.dirs.T,self.frontpr,z[:3]@self.dirs.T]); ia=pr.argmax(0); ib=pr.argmin(0)
        ii=np.arange(len(ia)); width=pr[ia,ii]-pr[ib,ii]; wr=ww*np.maximum(0,width-self.a.width)
        cb=chord_bound(z,self.a.bend); deficit=max(0,self.a.chord-cb); pw=self.a.pole_weight
        mat_hinge=np.zeros(2)
        if self.witness:
            mat_hinge=self.a.jw*np.maximum(0,self.a.live_joint-weighted_joint(self.s,z,self.a.bend,self.witness))
        if not grad:
            return np.r_[E/e-1+gw*(e-1),G/g-1,f,kr,wr,pw*(z[:3]-P1),self.a.cw*deficit,mat_hinge]
        ep=1e-6; eye=np.eye(15)
        P=np.stack([(self.endpoint(z+ep*b)-self.endpoint(z-ep*b))/(2*ep) for b in eye],axis=-1)
        def lin(j,p):
            return np.column_stack([p[:,c,None]*self.D[j] for c in range(3)]
                                   +[np.einsum('mc,mck->mk',p,P[j])])
        ed=lin(1,2*S); gd=lin(2,2*U); fd=lin(1,U)+lin(2,S); me=mean(ed)/e[:,None]; mg=mean(gd)/g[:,None]
        js=[ed/e[:,None]-(E/e)[:,None]*me+gw*me*e[:,None],
            gd/g[:,None]-(G/g)[:,None]*mg,fd/den[:,None]-.5*f[:,None]*(me+mg)]
        dk=np.zeros_like(ed); active=kr>0
        if active.any():
            a,b,c=l-k*E,m-k*F,n-k*G
            ca=np.where(abs(a)>abs(c),b,c); sa=np.where(abs(a)>abs(c),-a,-b)
            nr=np.sqrt(np.maximum(1e-24,ca*ca*E+2*ca*sa*F+sa*sa*G)); ca/=nr; sa/=nr
            tan=ca[:,None]*S+sa[:,None]*U
            acc=ca[:,None]**2*SS+2*(ca*sa)[:,None]*SU+sa[:,None]**2*UU
            dn=(acc-N*dot(acc,N)[:,None])/ar[:,None]
            raw=lin(1,np.cross(U,dn)-2*(k*ca)[:,None]*tan)+lin(2,np.cross(dn,S)-2*(k*sa)[:,None]*tan)
            raw+=lin(3,N*ca[:,None]**2)+lin(4,N*2*(ca*sa)[:,None])+lin(5,N*sa[:,None]**2)
            dk[active]=(kw/klim*np.sign(k[active]))[:,None]*raw[active]
        dw=np.zeros((len(ia),len(v)))
        for j in np.flatnonzero(wr):
            for i,sg in ((ia[j],1),(ib[j],-1)):
                if i==len(pr)-1:
                    dw[j,-15:-12]+=ww*sg*self.dirs[j]
                if i>=len(X):
                    continue
                for c in range(3):
                    dw[j,c*self.m:(c+1)*self.m]+=ww*sg*self.dirs[j,c]*self.D[0][i]
                dw[j,-15:]+=ww*sg*self.dirs[j]@P[0,i]
        pc=np.zeros((3,len(v))); pc[:,-15:-12]=pw*np.eye(3); dc=np.zeros((1,len(v)))
        if deficit:
            dc[0,-15:]=[-self.a.cw*(chord_bound(z+ep*b,self.a.bend)-chord_bound(z-ep*b,self.a.bend))/(2*ep) for b in eye]
        jm=np.zeros((2,len(v)))
        if np.any(mat_hinge):
            derivative=np.array([(weighted_joint(self.s,z+ep*d,self.a.bend,self.witness)-
                 weighted_joint(self.s,z-ep*d,self.a.bend,self.witness))/(2*ep) for d in eye]).T
            active=mat_hinge>0; jm[active,-15:]=-self.a.jw*derivative[active]
        return np.vstack([*js,dk,dw,pc,dc,jm])

    def rings(self,v):
        z=v[-15:]; rf=np.exp(z[3]); u=self.u; fields=self.fields(v)
        X=fields[0].reshape(self.nt,self.nu,3); normal=np.cross(fields[1],fields[2])
        normal/=np.maximum(1e-16,np.linalg.norm(normal,axis=1))[:,None]; normal=normal.reshape(X.shape)
        rings=[]; normals=[]
        for r in np.linspace(R/12,R,12):
            j,n=front(r,u,self.s); rings.append(j[0]); normals.append(-n)
        rings.extend(list(X[1:])); normals.extend(list(normal[1:]))
        n0=len(rings)
        radii=sorted({float(r) for r in np.r_[np.linspace(rf/16,rf,16)[:-1],[.015,.024,.030,.037,.043,.051,.065]] if 0<r<rf},reverse=True)
        for r in radii:
            j,n=end_jet(r,u,z,self.a.bend); rings.append(j[0]); normals.append(n)
        return rings,normals,n0,radii

    def phase(self,v,phase,prepared):
        rings,normals,n0,radii=prepared; z=v[-15:]; mat=Rotation.from_rotvec(z[4:7]).as_matrix()
        axis=-N0@mat.T; turn=Rotation.from_rotvec(-axis*phase).as_matrix()
        shift=round(phase*self.nu/(2*np.pi)); u=self.u
        if abs(phase-shift*2*np.pi/self.nu)>1e-10:
            raise ValueError('phase requires an integer angular shift')
        xx=[(np.roll(q,-shift,axis=0)-z[:3])@turn.T+z[:3] for q in rings]
        nn=[np.roll(q,-shift,axis=0)@turn.T for q in normals]
        for j,r in enumerate(radii):
            if r>=FLAT:
                continue
            x,y=r*np.cos(u+END_PHASE),r*np.sin(u+END_PHASE); h=np.zeros_like(x); dx=h.copy(); dy=h.copy()
            for a,b,t,amp in MARKS:
                arg=np.maximum(0,1-((x-a)**2+(y-b)**2)/t**2)
                h+=amp*arg**4; dx+=-8*amp*(x-a)*arg**3/t**2; dy+=-8*amp*(y-b)*arg**3/t**2
            xx[n0+j]+=h[:,None]*axis
            n=axis-dx[:,None]*(EA@mat.T)-dy[:,None]*(EB@mat.T)
            nn[n0+j]=-n/np.linalg.norm(n,axis=1)[:,None]
        return np.vstack([(P0-z[:3])@turn.T+z[:3],*xx,z[:3]]),np.vstack([-N0@turn.T,*nn,-axis])

    def report(self,v):
        X,S,U,SS,SU,UU,E,G,F,N,ar,l,m,n,k=self.forms(v)
        e=np.repeat(E.reshape(self.nt,self.nu).mean(1),self.nu); g=np.repeat(G.reshape(self.nt,self.nu).mean(1),self.nu)
        a=E/e-1; b=G/g-1; c=F/np.sqrt(e*g); op=abs((a+b)/2)+np.hypot((a-b)/2,c)
        z=v[-15:]; rf=np.exp(z[3]); end=end_jet(rf,self.u,z,self.a.bend)[0]
        jets=np.array([X,S,SS]); seam=[float(np.max(abs(jets[:,:self.nu]-front(R,self.u,self.s)[0]))),
              float(np.max(abs(jets[:,-self.nu:]-end)))]
        bendk=np.max(abs(angle(np.linspace(-rf,rf,2049),rf,z,self.a.bend)[1]))
        yhi=Y*np.exp(self.s*R); ylo=Y*np.exp(-self.s*R)
        kfront=self.s*max(np.sqrt(yhi*yhi-1),1/np.sqrt(ylo*ylo-1))
        return dict(sigma=self.s,gram=float(op.max()),components=[float(max(abs(j))) for j in (a,b,c)],
            nodes=[self.nt,self.nu],side_peak_k=float(np.max(abs(k))),front_peak_k=float(kfront),
            end_peak_k=float(bendk),min_area=float(min(ar)),seammax=seam,second_pole=z[:3].tolist(),
            flat_radius=FLAT,rf=float(rf),bend_controls=z[7:].tolist(),end_chord_bound=float(chord_bound(z,self.a.bend)))

def anchor_points(sigma,z,bend,both):
    u=np.arange(32)*np.pi/16
    def points(a):
        q=[P0,front(R/2,u+a,sigma)[0][0],front(R,u+a,sigma)[0][0],z[:3]]
        if both:
            q.extend([end_jet(r*np.exp(z[3]),u[::2]+a,z,bend)[0][0] for r in (.52,1.)])
        return np.vstack(q)
    return points(0),points(np.pi/2)

def procrustes(w,x,y,parity):
    a=x-w@x; b=y-w@y; U,s,V=np.linalg.svd(a.T@(w[:,None]*b)); d=np.ones(3)
    d[-1]=parity*np.linalg.det(U@V); rot=(U*d)@V; err=np.sum((a@rot-b)**2,axis=1)
    return -w@err,-err

def finite_material(sigma,z,bend,both=False,weights=False):
    x,y=anchor_points(sigma,z,bend,both); out=[]
    for parity in (1,-1):
        def test(w):
            return procrustes(w,x,y,parity)
        m=len(x); fit=minimize(test,np.full(m,1/m),jac=True,method='SLSQP',bounds=[(0,1)]*m,
            constraints={'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones_like(w)},
            options={'ftol':2e-12,'maxiter':150})
        w=np.maximum(0,fit.x); w/=w.sum()
        out.append(w if weights else float(np.sqrt(max(0,-test(w)[0]))))
    return out

def weighted_joint(sigma,z,bend,weights):
    x,y=anchor_points(sigma,z,bend,True)
    return np.array([np.sqrt(max(0,max(-procrustes(seed[j],x,y,parity)[0] for seed in weights)))
                     for j,parity in enumerate((1,-1))])

def audit_cloud(x,n,reach):
    h=ConvexHull(x).vertices; D=float(distance.pdist(x[h]).max())
    if not reach:
        return D,None
    best=np.inf
    for i in range(0,len(x),32):
        dif=x[None,:,:]-x[i:i+32,None,:]; d=np.einsum('ijk,ijk->ij',dif,dif)
        p=2*abs(np.einsum('ijk,ik->ij',dif,n[i:i+32])); r=np.full_like(p,np.inf)
        np.divide(d,p,out=r,where=(p>1e-14)&(d>1e-15)); best=min(best,float(r.min()))
    return D,best

def write_ply(path,x,nu):
    nr=(len(x)-2)//nu; faces=[]
    for j in range(nu):
        k=(j+1)%nu; faces.append((0,1+j,1+k))
        for i in range(nr-1):
            a=1+i*nu; faces.extend([(a+j,a+nu+j,a+k),(a+k,a+nu+j,a+nu+k)])
        a=1+(nr-1)*nu; faces.append((a+k,a+j,len(x)-1))
    with path.open('w') as f:
        f.write('ply\nformat ascii 1.0\nelement vertex %d\nproperty double x\nproperty double y\nproperty double z\nelement face %d\nproperty list uchar int vertex_indices\nend_header\n'%(len(x),len(faces)))
        np.savetxt(f,x,fmt='%.12g'); np.savetxt(f,faces,fmt='3 %d %d %d')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--out',default='negative-developable')
    p.add_argument('--sigmas',default='0,.04,.1,.22,.4,.65,1'); p.add_argument('--start')
    p.add_argument('--ramp-bend',action='store_true'); p.add_argument('--pose-levels')
    p.add_argument('--predict-pose',action='store_true'); p.add_argument('--ramp-chord',action='store_true'); p.add_argument('--reach-all',action='store_true')
    for key,df in [('K',4),('J',7),('nt',25),('nu',32),('iters',22)]:
        p.add_argument('--'+key,type=int,default=df)
    for key,df in [('L',1.46),('rf',.70),('bend',0.),('chord',0.),('cw',2.5),('kw',.10),('kmax',4.8),
                   ('gauge',.04),('offset',0.),('tilt',0.),('joint',0.),('jw',8.),('ww',1.8),('width',2.10),('pole-weight',.3),('flat-buffer',.09)]:
        p.add_argument('--'+key,type=float,default=df)
    p.add_argument('--matched-lines',action='store_true'); p.add_argument('--source-fans',action='store_true')
    p.add_argument('--end-phase',type=float,default=None)
    a=p.parse_args(); global END_PHASE,MATCHED; MATCHED=a.matched_lines
    END_PHASE=a.end_phase if a.end_phase is not None else (np.pi/2 if MATCHED else 0.)
    lower=FLAT/math.cos(1.446636551)+.005 if MATCHED else FLAT+.02
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    if a.rf<=lower or a.L<=0 or not 0<=a.flat_buffer<.5:
        raise ValueError('invalid trial geometry')
    sigmas=[float(s) for s in a.sigmas.split(',')]; v=None; bend=a.bend; chord=a.chord
    levels=[float(x) for x in a.pose_levels.split(',')] if a.pose_levels else sigmas
    if len(levels)!=len(sigmas) or any(not 0<=x<=1 for x in levels):
        raise ValueError('one pose level in [0,1] is required per sigma')
    old_eta=0.; start_rf=None; base_c=None; base_q=None
    for j,sigma in enumerate(sigmas):
        if not 0<=sigma<=1:
            raise ValueError('sigma outside [0,1]')
        eta=levels[j]; a.bend=bend*eta if a.ramp_bend else bend
        a.chord=chord*eta if a.ramp_chord or a.ramp_bend else chord
        a.live_joint=a.joint*eta
        b=Bridge(sigma,a,a.nt,a.nu)
        if v is None:
            if a.start:
                q=np.load(a.start); ov=q['v']
                if abs(float(q['L'])-a.L)>1e-12:
                    raise ValueError('reuse the saved meridional scale when refining a state')
                oldargs=copy(a); oldargs.source_fans=bool(q['source_fans']) if 'source_fans' in q else False
                oldargs.bend=float(q['bend']) if 'bend' in q else 0.
                beta,matched=END_PHASE,MATCHED
                END_PHASE=float(q['end_phase']) if 'end_phase' in q else 0.
                MATCHED=bool(q['matched_lines']) if 'matched_lines' in q else False
                old=Bridge(sigma,oldargs,a.nt,a.nu,int(q['K']),int(q['J'])); old_x=old.fields(ov)[0]
                z=ov[-15:].copy(); delta_beta=beta-END_PHASE
                z[4:7]=(Rotation.from_rotvec(z[4:7])*Rotation.from_rotvec(delta_beta*N0)).as_rotvec()
                END_PHASE,MATCHED=beta,matched
                tar=old_x-b.base[0]-b.endpoint(z)[0]
                co=np.linalg.lstsq(b.D[0],tar,rcond=1e-11)[0].T; v=np.r_[co.ravel(),z]
            else:
                v=b.guess()
        if start_rf is None:
            start_rf=float(np.exp(v[-12])); base_c=v[-15:-12].copy(); base_q=Rotation.from_rotvec(v[-11:-8])
        if a.predict_pose:
            de=eta-old_eta; v[-15:-12]+=de*a.offset*EA
            v[-12]=np.log(np.clip(np.exp(v[-12])+de*(a.rf-start_rf),lower+.001,1.14))
            v[-11:-8]=(Rotation.from_rotvec(-de*a.tilt*EB)*Rotation.from_rotvec(v[-11:-8])).as_rotvec()
        old_eta=eta
        if a.live_joint>0:
            design=v[-15:].copy(); design[:3]=base_c+eta*a.offset*EA
            design[3]=np.log(start_rf+eta*(a.rf-start_rf))
            design[4:7]=(Rotation.from_rotvec(-eta*a.tilt*EB)*base_q).as_rotvec()
            design[7:]=0
            b.witness=[finite_material(sigma,z,a.bend,True,True) for z in (design,v[-15:])]
        mu=1e-3
        for it in range(a.iters):
            res=b.energy(v); J=b.energy(v,True); h=J.T@J; g=J.T@res; del J
            di=np.maximum(h.diagonal(),1e-8); initial=res@res
            for _ in range(16):
                dv=solve(h+np.diag(mu*di),-g,assume_a='pos'); new=v+dv
                if np.log(lower)<new[-12]<.15 and max(abs(new[-8:]))<3.:
                    rr=b.energy(new)
                    if rr@rr<initial:
                        break
                mu*=4
            else:
                break
            v=new; mu=max(1e-12,mu*.45)
            if np.linalg.norm(dv)<1e-11*(1+np.linalg.norm(v)):
                break
        np.savez_compressed(out/('state_%.5f.npz'%sigma),v=v,K=a.K,J=a.J,L=a.L,sigma=sigma,bend=a.bend,source_fans=a.source_fans,matched_lines=MATCHED,end_phase=END_PHASE)
        nu=16*((2*a.nu+15)//16); fine=Bridge(sigma,a,2*a.nt+1,nu)
        rep=fine.report(v); rep['finite_material_proper_improper']=finite_material(sigma,v[-15:],a.bend)
        rep['joint_material_proper_improper']=finite_material(sigma,v[-15:],a.bend,True)
        rep['finite_material_lower']=max(rep['end_chord_bound'],min(rep['finite_material_proper_improper']),min(rep['joint_material_proper_improper']))
        prepared=fine.rings(v); rep['phase_samples']=[]
        last=j==len(sigmas)-1
        for ph in range(5) if last or a.reach_all else (0,):
            alpha=ph*np.pi/8; xx,nn=fine.phase(v,alpha,prepared)
            D,r=audit_cloud(xx,nn,last or a.reach_all)
            rep['phase_samples'].append(dict(alpha=alpha,sample_D=D,sample_reach_upper=r))
            if last:
                write_ply(out/('phase_%d.ply'%ph),xx,fine.nu)
        rep['pose_level']=eta; rep['requested_joint']=a.live_joint; rep['requested_chord']=a.chord
        rep['end_phase']=END_PHASE; rep['matched_lines']=MATCHED; rep['source_fans']=a.source_fans
        rep['trial_bend']=a.bend; rep['cap_parameter_R']=R; rep['cap_parameter_y0']=Y
        print(json.dumps(rep,allow_nan=False),flush=True)
        with (out/'audit.jsonl').open('a') as f:
            f.write(json.dumps(rep,allow_nan=False)+'\n')
if __name__=='__main__':
    main()
