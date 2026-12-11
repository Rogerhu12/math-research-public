"""Screen actual C2 polar spheres with two explicit Pöschl--Teller zero modes."""
import json
import os
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar


def profile(s,d,scale):
    root=np.sqrt(s)
    end=max(20/root,40.)
    y=np.unique(np.r_[np.linspace(0,4,140*scale+1),np.linspace(4,10,48*scale+1),
                      np.linspace(10,end,80*scale+1)])
    def rhs(y,z):
        v,lH,u,lG,I,lW,IH=z
        t=np.tanh(root*y)
        p=t/root
        ds=d*(1-t*t)
        q=.5*(1-t*t)-p*p
        return [ds-v*v,v,-q+.75*ds-u*u,u,np.exp(-2*lG),-2*p+2*u-v,np.exp(-2*lH)]
    sol=solve_ivp(rhs,(0,end),[0,0,0,0,0,0,0],method='DOP853',rtol=8e-13,atol=2e-14,
                  dense_output=True)
    if not sol.success:raise RuntimeError(sol.message)
    v,lH,u,lG,I,lW,IH=sol.sol(y)
    p=np.tanh(root*y)/root
    ds=d*(1-s*p*p)
    q=.5*(1-s*p*p)-p*p
    r=np.exp(lH-lG);w=np.exp(lW);h=w*r*r*np.exp(-2*lH)
    invH2=np.exp(-2*lH)
    return y,tuple(z[:,None] for z in (u,I,p,q,r,w,h,v,ds,invH2,IH))


def shifted(data,fa,fb):
    # For positive convex H and G after y_end the integral tails have
    # upper bounds 1/(H H') and 1/(G G'). Freeze the resulting numbers.
    u,I,p,q,r,w,h,t,ds,invH2,IH=(z[:,0] for z in data)
    InvG2=r*r*invH2
    if not (t[-1]>0 and u[-1]>0 and q[-1]<0):
        raise ValueError('nonconvex end of a potential tail')
    a=round(fa/(IH[-1]+invH2[-1]/t[-1]),7)
    b=round(fb/(I[-1]+InvG2[-1]/u[-1]),7)
    if abs(a)*(IH[-1]+invH2[-1]/t[-1])>=1 or abs(b)*(I[-1]+InvG2[-1]/u[-1])>=1:
        raise ValueError('positive monotone ratio has failed')
    def both(z,sg):
        return np.r_[sg*z[:0:-1],z]
    I,IH,u,t,p=[both(z,-1) for z in (I,IH,u,t,p)]
    q,r,w,h,ds,invH2,InvG2=[both(z,1) for z in (q,r,w,h,ds,invH2,InvG2)]
    Mt=1+a*IH
    Mg=1+b*I
    return (a,b),tuple(z[:,None] for z in
        (u+b*InvG2/Mg,I/Mg,p,q,r*Mt/Mg,w*Mg*Mg/Mt,h/Mt,
         t+a*invH2/Mt,ds,invH2/(Mt*Mt)))


def weighted_marks(r,A,B,z,e):
    # One full four-point orbit and two poles whose conditional mean is z_i.
    # Actual pole heights extend beyond the two truncated endpoint samples.
    r,A,B,z=[x[:,0] for x in (r,A,B,z)]
    Z=np.maximum(0,(z[-1]-z)*(z-z[0]))
    EB=(e*B)**2
    w=np.divide(Z,Z+EB,out=np.zeros_like(Z),where=Z+EB>0)
    single=w*(np.minimum((e*A)**2,r*r)+EB)
    best=float(np.max(single))
    # Two full four-point ring orbits. Convex combinations give bona fide
    # lower bounds even when the optimal orthogonal pose is improper.
    idx=np.unique(np.r_[np.arange(0,len(r),max(1,len(r)//37)),len(r)//2,len(r)-1])
    for t in (.2,.35,.5,.65,.8):
        def mean(v):
            return t*v[idx,None]+(1-t)*v[None,idx]
        vars_z=t*(1-t)*(z[idx,None]-z[None,idx])**2
        sq=np.minimum(e*e*mean(A*A),mean(r*r))+np.minimum(mean(EB),vars_z)
        best=max(best,float(np.max(sq)))
    return 2*np.sqrt(best)

def geometry(data,amp,L,nq,roll=False):
    u,I,p,q,r,w,h,t,ds,invH2=data
    a=amp
    ang=np.linspace(0,np.pi,nq)
    C,S=np.cos(ang)[None],np.sin(ang)[None]
    u1=-q+.75*ds-u*u
    t1=ds-t*t
    v=-u-2*p
    k0=(u+p/2-.75*t)/L
    k1=(u-t)*v/L
    k2=( (t-2*p)*(u-t)*v+(u1-t1)*v+(u-t)*(-u1-4*(q+p*p)) )/L
    h2=-3*q-.75*ds+2*u*u+4*u*p
    X=r*(1+a*h*C)
    Y=-a*r*h*S/2
    Z=L*I+a*(r*r*w)*k0*C
    # Endpoints C=+/-1 give the azimuthal supremum of |F| at each y.
    Xedge=X[:,[0,-1]]
    Zedge=Z[:,[0,-1]]
    def radius2(center):
        return float(np.max(Xedge**2+(Zedge-center)**2))
    result=minimize_scalar(radius2,method='bounded',bounds=(float(Zedge.min()),float(Zedge.max())),
                           options={'xatol':2e-9})
    zcenter=float(result.x)
    D=2*np.sqrt(radius2(zcenter))
    mark=weighted_marks(r,r*h,(r*r*w)*k0,L*I,a)
    ux=t-u+a*h*v*C;uy=-a*h*v*S/2;uz=L*invH2+a*w*k1*C
    vx=-1.5*a*h*S;vy=1.;vz=-2*a*w*k0*S
    cx=vy*uz-vz*uy
    cy=vz*ux-vx*uz
    cz=vx*uy-vy*ux
    area=np.sqrt((r*cx)**2+(r*cy)**2+cz**2)
    nx,ny,nz=cx/area,cy/area,cz/area
    e=ux**2+uy**2+(r*uz)**2
    f=ux*vx+uy*vy+r*r*uz*vz
    g=vx**2+1+(r*vz)**2
    b11=nx*(q+ds/4+2*u*(u-t)+a*h*h2*C)-ny*a*h*h2*S/2+nz*(-2*L*u*invH2+a*w*k2*C)
    b12=-nx*1.5*a*h*v*S+ny*(t-u)-2*nz*a*w*k1*S
    b22=nx*(-1-3*a*h*C)-ny*1.5*a*h*S-4*nz*a*w*k0*C
    H=(b11*g-2*b12*f+b22*e)/(2*area**2)
    K=(b11*b22-b12*b12)/area**2
    cv=abs(H)+np.sqrt(np.maximum(0,H**2-K))
    mx=float(np.max(cv));idx=np.unravel_index(np.argmax(cv),cv.shape)
    row=dict(e=a,Lambda=L,Dsample=float(D),zcenter=zcenter,mark=float(mark),mark_ratio=float(mark/D),
             max_curvature=mx,focal_ratio=float(1/(mx*D)),
             maximum_index=[int(i) for i in idx],pole_abs_max=float(np.max(cv[-1])),
             waist_abs_max=float(np.max(cv[len(r)//2])))
    if not roll:return row
    nh=r*r*(nx*nx+ny*ny)
    nz2=nz*nz
    B=r*(X*nx+Y*ny)
    A=(Z-zcenter)*nz
    def feasible(rad):
        left=B-rad*nh;coef=A-rad*nz2
        if np.any((coef==0)&(left<=0)):return None
        pos=coef>0;neg=coef<0
        lo=max(0.,np.max(-left[pos]/coef[pos],initial=0))
        hi=np.min(-left[neg]/coef[neg],initial=np.inf)
        if not lo<hi:return None
        return lo+1 if np.isinf(hi) else (.5*hi if lo==0 else np.sqrt(lo*hi))
    lower,upper=0.,max(1,float(D))
    eta=feasible(0.)
    if eta is not None:
        for i in range(24):
            mid=.5*(lower+upper)
            v=feasible(mid)
            if v is None:upper=mid
            else:lower,eta=mid,float(v)
    row.update(weighted_support_ratio=float(lower/D),eta=eta,
               sampled_tube_ratio=float(min(1/mx,lower)/D))
    return row


def main():
    # Each (m,s) defines an exactly resonant 2/m input before shifting.
    n=96
    m,ns,ds=(int(x) for x in os.environ['SHIFT_WORD'].split('-'))
    frac=Fraction(ns,ds)
    d=(2*frac*n*(n+1)+2*m*(2*n+1)-m*m)/(Fraction(m*m,2)-2)
    if not 0<d<1:
        raise ValueError('word has no convex H')
    y,data=profile(float(frac),float(d),1)
    allrows=[]
    for fa in (0.,.16,.32,.50,.66,.80):
        for fb in (-.36,-.24,-.12,0.,.12,.24,.36):
            if fa==0 and fb<0:continue
            (a,b),dat=shifted(data,fa,fb)
            for lam in (.49,.53,.57,.59,.61,.63,.65,.67,.71):
                row=geometry(dat,.332,lam,29)
                row.update(fa=fa,fb=fb,a=a,b=b)
                row['qscore']=min(row['mark_ratio']*5,row['focal_ratio']*10)
                allrows.append(row)
    ranking=sorted(allrows,key=lambda w:-w['qscore'])
    y2,dat2=profile(float(frac),float(d),3)
    fine=[]
    tested=set()
    for base in ranking[:8]:
        for fstep,bstep,lstep in ((0,0,0),(-.055,0,0),(.055,0,0),(0,-.045,0),
                                  (0,.045,0),(0,0,-.007),(0,0,.007)):
            key=tuple(round(v,6) for v in (base['fa']+fstep,base['fb']+bstep,base['Lambda']+lstep))
            if key in tested:continue
            tested.add(key)
            fa,fb,lam=key
            (a,b),dat=shifted(dat2,fa,fb)
            row=geometry(dat,.332,lam,93,True)
            row.update(fa=fa,fb=fb,a=a,b=b)
            row['qscore']=min(row['mark_ratio']*5,row['sampled_tube_ratio']*10)
            fine.append(row)
    best=max(fine,key=lambda w:w['qscore'])
    z=dict(n=n,m=m,s_num=frac.numerator,s_den=frac.denominator,
           d_num=d.numerator,d_den=d.denominator,coarse=len(allrows),fine=len(fine),best=best)
    print('SHIFT_BODY',json.dumps(z,allow_nan=False),flush=True)
    Path('shift_geometry.json').write_text(json.dumps(dict(summary=z,coarse=allrows,fine=fine),allow_nan=False)+'\n')
if __name__=='__main__':main()
