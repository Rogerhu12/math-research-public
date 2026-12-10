"""Analytically eliminate cone length at a real turn to a vertical mirrored waist.

Start from the previously returned two true cap controls in the preceding
native artifact. All angular transfer here uses world horizontal/vertical
components and remains regular where the meridian becomes vertical.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.optimize import brentq
from hermite25_right_bridge import AA,A,ORDER,M,radius_ode
from hermite_nojump_finite_pole import XB,shoot
from alternating_physical_tail import step


OUT=Path("waist_transfer_native")
OUT.mkdir(exist_ok=True)
DS=.025
GAMMA=.015
JOIN=.024


def solve(fun,span,init,**kwargs):
    sol=solve_ivp(fun,span,init,method="DOP853",rtol=8e-11,atol=3e-13,**kwargs)
    if not sol.success:raise RuntimeError(sol.message)
    return sol


def ints(v,x):
    return cumulative_simpson(v,x=x,initial=0.)


def linear_ramp(x,d):
    # Unit integral speed with maximally allowed plateau, H^2 at both joins.
    # quintic select and the integral of that select are both explicit.
    u=np.minimum(x,1.-x)/d
    u=np.clip(u,0.,1.)
    up=u**3*(10.-15*u+6*u*u)
    integ=u**4*(2.5-3*u+u*u)
    b=np.minimum(x,1.-x)
    H=(d*integ+np.maximum(b-d,0.))/(1.-d)
    return np.where(x<=.5,H,1.-H),up/(1.-d)


class Model:
    def __init__(self,source,height,width,ease):
        self.height=height;self.width=width;self.ease=ease
        self.rho,self.q=source
        rr=solve(radius_ode,(XB,1.4),[1.,self.q],dense_output=True,max_step=.035)
        self.raw=rr.sol
        self.cap=shoot(self.rho,self.q,DS,GAMMA,151)
        self.cache={}

    def turn(self,w,basis_only=True,n=301):
        theta0=np.arctan(w)
        change=np.pi/2-theta0
        def field(t,z):
            H,dH=linear_ramp(t,self.ease)
            angle=theta0+change*H
            p=np.cos(angle);c=np.sin(angle)
            r=z[0];a=z[2:6].reshape(2,2);f=z[6:10].reshape(2,2)
            da=-((M[:,None]-1)*p*a+M[:,None]*c*f)/r
            df=-p*da/c
            return self.width*np.r_[p,c,da.ravel(),df.ravel()]
        initial=np.r_[1.,0.,np.tile([1.,0.],2),np.tile([0.,1.],2)]
        sol=solve(field,(0.,1.),initial,dense_output=True,max_step=.035)
        if basis_only:return sol.y[6:10,-1].reshape(2,2)
        t=np.linspace(0.,1.,n);fieldz=sol.sol(t)
        H,dH=linear_ramp(t,self.ease)
        theta=theta0+change*H
        return t,fieldz,theta,change*dH/self.width

    def boundary(self,T):
        if T in self.cache:return self.cache[T]
        raw,rx=self.raw(T)
        b=1/raw
        wb=self.height*b*self.rho
        w=wb*np.exp(-2*AA*(T-XB))*rx/self.q
        e=np.exp(AA*T-2.5*T*T);cc=np.exp(AA*T-T*T)
        fs=np.array([cc,T*e])
        fy=np.array([cc*(AA-2*T),e*(1+T*(AA-5*T))])/(rx*b)
        def rhs(y,z):
            X,q=z[:2]
            kap=(X*X-A)/(q*q)*(1-step(np.clip(y/JOIN,0.,1.))[0])
            return np.r_[1/q,(2*AA*q+X*X-A-q*q)/q,kap,
                         z[5:7],kap*M*z[3:5]+(1-kap)*z[5:7],
                         np.exp(y+z[2])]
        start=np.r_[T,rx/raw,np.log(w),fs,fy,0.]
        join=solve(rhs,(0.,JOIN),start,dense_output=True,max_step=JOIN/12)
        z=join.y[:,-1]
        rh=np.exp(JOIN);wc=np.exp(z[2]);fh=z[3:5];df=z[5:7]/rh
        ah=wc*(rh*df-M*fh)/(M-1.)
        row=self.turn(wc)
        c0=ah*row[:,0]+fh*row[:,1]
        c1=df*(row[:,1]-wc*row[:,0])
        det=c0[0]*c1[1]-c0[1]*c1[0]
        out=(det,c0,c1,b,wb,wc,join)
        self.cache[T]=out
        return out

    def closed(self,T):
        det,c0,c1,b,wb,wc,join=self.boundary(T)
        if min(abs(c1))<1e-8:return None
        length=float(-(c0@c1)/(c1@c1))
        if length<=0 or length>18:return None
        # Reconstruct real coordinates, both regular polar fields and all
        # reference curvatures with the same radius and slope throughout.
        yy,v,kap,fc,kc,ymin=self.cap
        rc=b*np.exp(yy);w=wb*v;pole=w[0]/rc[0]
        pp=np.linspace(0.,rc[0],131)[:-1]
        rr=np.r_[pp,rc]
        ww=np.r_[pole*pp,w]
        cm=np.r_[pole/(1+(pole*pp)**2)**1.5,w*kap/(rc*(1+w*w)**1.5)]
        # The parabolic reference curvature denominator in the polar part is
        # evaluated directly even at the exact pole.
        cc=ww/np.hypot(1.,ww)
        p=1/np.hypot(1.,ww)
        z=ints(ww,rr)
        modefc=np.column_stack([(fc[:,0]/rc[0]**ORDER)[:,None]*pp**ORDER[:,None],fc])
        dvd=np.column_stack([(fc[:,0]/rc[0]**ORDER*ORDER)[:,None]*
                             pp**(ORDER[:,None]-1),kc*fc/rc])
        modea=ww*(rr*dvd-M[:,None]*modefc)/(M[:,None]-1)
        x=np.linspace(XB,T,331)
        raw,rx=self.raw(x);cr=b*raw
        cw=wb*np.exp(-2*AA*(x-XB))*rx/self.q
        cg=(x*x-A)*raw/(b*rx*rx)
        Znext=z[-1]+ints(cw,cr)
        e=np.exp(AA*x-2.5*x*x);cf=np.array([np.exp(AA*x-x*x),x*e])
        cp=np.array([cf[0]*(AA-2*x),e*(1+x*(AA-5*x))])/(b*rx)
        ac=cw*(cr*cp-M[:,None]*cf)/(M[:,None]-1)
        y=np.linspace(0.,JOIN,61);J=join.sol(y);jr=np.exp(y);jw=np.exp(J[2])
        jk=(J[0]**2-A)/J[1]**2*(1-step(y/JOIN)[0])
        jcm=jw*jk/(jr*(1+jw*jw)**1.5)
        jz=Znext[-1]+J[-1]
        ja=jw*(J[5:7]-M[:,None]*J[3:5])/(M[:,None]-1)
        df=J[5:7,-1]/jr[-1]
        v=np.linspace(0.,length,161);co_r=jr[-1]+v;co_z=jz[-1]+wc*v
        co_f=J[3:5,-1,None]+df[:,None]*v
        co_a=ja[:,-1,None]-wc*df[:,None]*v
        t,world,th,k0=self.turn(wc,False,401)
        scale=co_r[-1]
        tr=scale*world[0];tz=co_z[-1]+scale*world[1]
        ia=np.stack([co_a[:,-1],co_f[:,-1]],axis=1)
        ta=np.einsum("jkt,jk->jt",world[2:6].reshape(2,2,-1),ia)
        tf=np.einsum("jkt,jk->jt",world[6:10].reshape(2,2,-1),ia)
        def cat(arrs):
            return np.concatenate([arrs[0]]+[v[...,1:] for v in arrs[1:]],axis=-1)
        R=cat([rr,cr,jr,co_r,tr]);Z=cat([z,Znext,jz,co_z,tz])
        P=cat([p,1/np.hypot(1,cw),1/np.hypot(1,jw),np.full(len(v),1/np.hypot(1,wc)),np.cos(th)])
        C=cat([cc,cw/np.hypot(1,cw),jw/np.hypot(1,jw),np.full(len(v),wc/np.hypot(1,wc)),np.sin(th)])
        kmer=cat([cm,cw*cg/(1+cw*cw)**1.5,jcm,np.zeros(len(v)),k0/scale])
        klat=np.divide(C,R,out=np.full_like(C,pole),where=R>0)
        fa=cat([modea,ac,ja,co_a,ta]);ff=cat([modefc,cf,J[3:5],co_f,tf])
        maxC=float(max(max(abs(kmer)),max(abs(klat))))
        out=[]
        for h in (0.,.12,.28):
            H=Z[-1]+h*R[-1]
            D=float(2*max(np.hypot(R,H-Z)))
            sup=float(min(R*C+(H-Z)*P))
            out.append(dict(cylinder=h,D0cloud=D,C=maxC,CD=maxC*D,
                            support=sup,supportOverD=sup/D,
                            radialMax=float(R.max()),halfDepth=float(H)))
        info=dict(T=T,cone=length,waistZeros=tf[:,-1].tolist(),waistHoriz=ta[:,-1].tolist(),
                  capCutSlopeError=(kc[:,-1]-np.array([AA-2*XB,AA-5*XB+1/XB])/self.q).tolist(),
                  maxAbsFirstWorldRadial=np.max(abs(fa),axis=1).tolist(),
                  maxAbsFirstWorldHeight=np.max(abs(ff),axis=1).tolist(),closures=out)
        return info,(R,Z,P,C,kmer,klat,fa,ff)


def main():
    original=json.loads(Path("polar_parent/all.json").read_text())
    word=next(r for r in original if r["width"]==DS and r["plateau"]==GAMMA)
    basis=word["fitted"]
    rows=[]
    samples=np.linspace(.34,1.03,32)
    for height in (.45,.85,1.4):
        for width in (.10,.35,.65,.95,1.25):
            for ease in (.06,.15):
                mod=Model(basis,height,width,ease)
                vals=[mod.boundary(T)[0] for T in samples]
                row=dict(height=height,width=width,ease=ease,source=basis,
                         candidateSigns=np.sign(vals).tolist(),roots=[])
                for i in range(len(samples)-1):
                    if vals[i]*vals[i+1]>0:continue
                    T=brentq(lambda t:mod.boundary(t)[0],samples[i],samples[i+1],
                             xtol=3e-13,rtol=2e-13)
                    result=mod.closed(T)
                    if result is None:continue
                    obj,arr=result
                    row['roots'].append(obj)
                    np.savez_compressed(OUT/f'sphere_{height}_{width}_{ease}_{i}.npz',
                                     R=arr[0],Z=arr[1],P=arr[2],C=arr[3],
                                     kmer=arr[4],klat=arr[5],a=arr[6],f=arr[7])
                rows.append(row)
                (OUT/'records.json').write_text(json.dumps(rows,allow_nan=False))
                print('MIRROR_WAIST '+json.dumps(dict(height=height,width=width,ease=ease,
                      roots=[dict(T=w['T'],d=w['cone'],zero=w['waistZeros'],
                             CD=[v['CD'] for v in w['closures']],
                             sup=[v['supportOverD'] for v in w['closures']]) for w in row['roots']]),
                      allow_nan=False),flush=True)
    print('ALL_MIRROR_WAIST '+str(len(rows)),flush=True)


if __name__=="__main__":
    main()
