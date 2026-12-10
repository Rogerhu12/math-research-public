"""Low-p spherical-material spindles on wider fixed receivers, dimensions r_b=1.
All mounted positions, principal curvatures and 17 material marks are recomputed.
Widths here are finite angular/spatial diagnostics used only to select true words.
"""
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc
from numpy.polynomial.legendre import leggauss
nodes,ws=leggauss(28)
grid=np.arange(8)*np.pi/4;ring=np.column_stack([np.cos(grid),np.sin(grid),0*grid])

@lru_cache(maxsize=360)
def disk(e,b,sc,n,m):
    l,q=np.meshgrid(np.linspace(0,e,n),np.arange(m)*2*np.pi/m,indexing='ij')
    l=l.ravel();q=q.ravel();d=1/np.sin(e);c0=np.sin(sc);z0=np.cos(sc)
    x=np.cos(l)*c0+np.sin(l)*np.cos(q)*z0;y=np.sin(l)*np.sin(q)
    z=np.cos(l)*z0-np.sin(l)*np.cos(q)*c0;s=np.arccos(np.clip(z,-1,1));ss=np.hypot(x,y)
    ph=np.arctan2(y,x)/b;v=np.sqrt(1-b*b*z*z);v0=np.sqrt(1-b*b*z0*z0)
    h=(s-sc)*(np.sqrt(1-(b*np.cos(sc+(s-sc)[:,None]*(nodes+1)/2))**2)@(ws/2))
    a=d*b*(ss*np.cos(ph)-c0);w=d*h
    P=np.column_stack([b*z0*a+v0*w,d*b*ss*np.sin(ph),v0*a-b*z0*w])
    a=v*np.cos(ph);w=-b*z
    N=np.column_stack([b*z0*a+v0*w,v*np.sin(ph),v0*a-b*z0*w])
    smin=min(sc-e,np.pi-sc-e)
    radius=d*b*np.sin(smin)/np.sqrt(1-(b*np.cos(smin))**2)
    return P,N,P.reshape(n,m,3)[-1,::m//8],radius

@lru_cache(maxsize=12)
def directions(k):
    q=2*np.pi*np.arange(k)/k
    t=np.linspace(0,np.pi,k//2+1)
    return np.r_[tuple(np.column_stack([np.sin(u)*np.cos(q),np.sin(u)*np.sin(q),np.cos(u)+0*q]) for u in t)]
def tilt(t):
    c=np.cos(t);s=np.sin(t)
    return np.array([[c,0,-s],[0,1,0],[s,0,c]])

def price(w,k=8):
    R,bs,bl,H,dx,ang,off,psi,aw,bt=w[3:];e,b,sc=w[:3]
    P,N,M,rho=disk(e,b,sc,{8:6,16:11,32:20,48:30}[k],{8:16,16:32,32:64,48:96}[k])
    O=tilt(ang);P=P@O.T+[dx,0,H];N=N@O.T
    M=M@O.T+[dx,0,H];wr=R+bs*(1+np.pi/40);zr=wr-R
    bot=-bl*(1+np.pi/20);tip=[off*np.cos(psi),off*np.sin(psi),bot]
    m0=np.r_[M,wr*ring,[tip]];W=np.r_[np.full(8,aw/8),np.full(8,(1-aw)*(1-bt)/8),(1-aw)*bt]
    m0-=W@m0;best=0.;arg=0
    for a in [2,3,4]:
        ph=-np.pi*a/4;co=np.cos(ph);si=np.sin(ph)
        rot=np.array([[co,-si,0],[si,co,0],[0,0,1]])
        m1=np.r_[np.roll(M,-a,axis=0)@rot.T,wr*ring,[tip]];m1-=W@m1
        v=W@(np.sum(m0*m0+m1*m1,axis=1))-2*np.linalg.svd((m0*W[:,None]).T@m1,compute_uv=False).sum()
        val=np.sqrt(max(v,0.))
        if val>best:best=val;arg=a
    gap=P[:,2].min()-zr
    rad=min(rho,bs*1.05,R+bs,bl*1.10-2*off)
    D=min(5*best,10*rad,5*gap);dlo=max(2.5*R,2*wr)
    if D<=0 or wr+bot<=0:return dict(w=list(w),slack=-20.,D=D,mark=best,invalid=True)
    # This upper bound on fixed convex support follows from the exact R1525 meridians.
    v=directions(k);h=np.hypot(v[:,0],v[:,1]);z=v[:,2]
    fixed=np.where(z>=0,R*h+bs+bs*np.pi/40*(h+z),(wr-bl)*h+bl+bl*np.pi/20*(-z)+off*h)
    def width(d):
        # grid has a reflected longitude and antipodal latitude
        a=np.maximum(fixed,np.max((P-d*N/10)@v.T,axis=0)+d/10).reshape(k//2+1,k)
        return float(np.max(a+np.roll(a[::-1],k//2,axis=1)))
    # Largest possible diameter allowance when the material and other constraints bind.
    span=width(D);sl=min(D-span,D-dlo)
    return dict(w=list(w),slack=float(sl),D=float(D),width=span,dLower=float(dlo),mark=best,step=arg,
                gap=float(gap),radius=float(rad),upperRadius=float(rho),bottomR=float(wr+bot),p=float(np.cos(e)))

def main():
    D=qmc.Sobol(13,scramble=True,seed=924783).random_base2(15);best=[];valid=0;passcount=0
    es=[1.025,1.11,1.20,1.29,1.355];bs=[.86,.90,.9375,.965,.982];offset=[-.11,-.045,.04,.105]
    for x in D:
        e=es[min(int(x[0]*len(es)),len(es)-1)];b=bs[min(int(x[1]*len(bs)),len(bs)-1)]
        sc=np.pi/2+offset[min(int(x[2]*4),3)]
        w=[e,b,sc,1.02+.49*x[3],.34+.26*x[4],.45+.36*x[5],1.95+1.28*x[6],
           -.36+1.22*x[7],.44+.80*x[8],.005+.052*x[9],2.2*x[10],.45+.47*x[11],.29+.70*x[12]]
        y=price(w);valid+=not y.get('invalid',False);passcount+=y['slack']>0
        if len(best)<36 or y['slack']>best[0]['slack']:
            best=sorted((best+[y]),key=lambda a:a['slack'])[-36:]
    fine=sorted((price(x['w'],16) for x in best),key=lambda a:-a['slack'])
    o=dict(count=len(D),valid=valid,prepass=passcount,fine36Pass=sum(a['slack']>0 for a in fine),fine=fine)
    opt=[]
    for j,c in enumerate(fine[:5]):
        first=c['w'][:3];x=np.array(c['w'][3:])
        f=lambda par:-price(first+list(par),16)['slack']
        z=minimize(f,x,method='SLSQP',bounds=[(1.02,1.55),(.32,.71),(.39,.88),(1.80,3.40),(-.50,1.04),(.26,1.35),(.004,.08),(0,2.7),(.3,.95),(.20,.99)],
                   options={'maxiter':48,'ftol':3e-7,'eps':2e-6})
        w=first+list(z.x);a=price(w,32);a.update(iter=int(z.nit),success=bool(z.success),status=int(z.status));opt.append(a)
    o['adjusted']=opt;o['independent']= [price(a['w'],48) for a in sorted(opt,key=lambda a:-a['slack'])[:2]]
    Path('full_low_p_hard_words.json').write_text(json.dumps(o))
    print('LOW_P_SUMMARY '+json.dumps({k:v for k,v in o.items() if k not in ['fine','adjusted']}),flush=True)
    print('LOW_P_REFINEMENTS '+json.dumps(opt),flush=True)
if __name__=='__main__':main()
