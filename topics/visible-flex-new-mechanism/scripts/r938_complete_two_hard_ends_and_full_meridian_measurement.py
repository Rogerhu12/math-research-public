"""Spatial circle--straight--circle seed, smooth hard-end closure, and fixed-material six-trace probes."""
import json
from math import pi
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares
from r936_geometric_turn_and_registered_Enneper_shoulder import L,EPS,T,RM,SCALE,C0,D0


DELTA=1/8192
H=DELTA**2
OUT=Path('hard-end-results')
KX,KW=leggauss(16)
GX,GW=leggauss(12)


def germ(s,phi,right):
    s=np.asarray(s,float)
    base=RM if right else T
    scale=SCALE if right else 1.
    a=base+base**3/3+(s-L)/scale if right else base+base**3/3+1/200+s
    r=2*np.sinh(np.arcsinh(1.5*a)/3)
    cp,sp=np.cos(phi),np.sin(phi);c3,s3=np.cos(3*phi),np.sin(3*phi);c2=np.cos(2*phi)
    P=np.stack((r*cp-r**3*c3/3,r*sp+r**3*s3/3,r*r*c2),axis=-1)
    V=np.stack((cp-r*r*c3,sp+r*r*s3,2*r*c2),axis=-1)/(1+r*r)[...,None]
    if right:
        rot=np.array([[C0,0.,D0],[0.,1.,0.],[-D0,0.,C0]])
        P=(P@rot.T)*scale+np.array([0.,0.,.16]);V=V@rot.T
    return P,V


class Curve:
    def __init__(self,phi,pars):
        self.phi=phi;x,angle,self.r=pars
        self.v=np.array([x,np.cos(angle),np.sin(angle)])/np.hypot(1,x)
        self.A,self.t0=germ(DELTA,phi,False);self.B,self.t1=germ(L-DELTA,phi,True)
        c0=self.t0@self.v;c1=self.t1@self.v
        self.u0=np.arccos(np.clip(c0,-1,1));self.u1=np.arccos(np.clip(c1,-1,1))
        self.n0=(self.v-c0*self.t0)/np.sin(self.u0)
        self.n1=(self.t1-c1*self.v)/np.sin(self.u1)
        self.e0=DELTA+self.r*self.u0;self.e1=L-DELTA-self.r*self.u1
        self.edges=np.array([DELTA,self.e0,self.e1,L-DELTA])
        if self.e1<=self.e0:raise ValueError('overlapping turns')
        self.C=self.A+self.r*(np.sin(self.u0)*self.t0+(1-np.cos(self.u0))*self.n0)
        self.D=self.C+(self.e1-self.e0)*self.v
        self.miss=self.D+self.r*(np.sin(self.u1)*self.v+(1-np.cos(self.u1))*self.n1)-self.B
        self.grid=np.unique(np.r_[0.,DELTA/3,2*DELTA/3,L-2*DELTA/3,L-DELTA/3,L,
                                  self.edges-H,self.edges,self.edges+H])
        self.density=None

    def raw(self,at,tangent):
        a=np.asarray(at,float);s=a.reshape(-1);out=np.empty((len(s),3))
        steps=(s<DELTA,(s>=DELTA)&(s<self.e0),(s>=self.e0)&(s<self.e1),
               (s>=self.e1)&(s<L-DELTA),s>=L-DELTA)
        for k,use in enumerate(steps):
            if not np.any(use):continue
            z=s[use]
            if k in (0,4):
                p,t=germ(z,self.phi,k==4)
                out[use]=t if tangent else p+(self.miss if k==4 else 0.)
            elif k==2:
                out[use]=self.v if tangent else self.C+(z-self.e0)[:,None]*self.v
            else:
                l,p0,t0,n0=(DELTA,self.A,self.t0,self.n0) if k==1 else (self.e1,self.D,self.v,self.n1)
                w=(z-l)[:,None]/self.r
                if tangent:out[use]=np.cos(w)*t0+np.sin(w)*n0
                else:out[use]=p0+self.r*(np.sin(w)*t0+2*np.sin(w/2)**2*n0)
        return out.reshape(a.shape+(3,))

    def tangent(self,at):
        a=np.asarray(at,float);s=a.reshape(-1);raw=self.raw(s,True)
        # Split the convolution wherever the supporting kernel crosses an actual joined tangent.
        cuts=np.sort(np.clip((self.edges[None,:]-s[:,None])/H,-1.,1.),axis=1)
        cuts=np.column_stack((-np.ones(len(s)),cuts,np.ones(len(s))))
        m=(cuts[:,1:]+cuts[:,:-1])/2;h=np.diff(cuts,axis=1)/2
        z=m[...,None]+h[...,None]*KX
        weight=h[...,None]*KW*(1-z*z)**10
        filtered=np.einsum('ijk,ijkd->id',weight,self.raw(s[:,None,None]+H*z,True))/weight.sum((1,2))[:,None]
        t=np.clip((np.minimum(s,L-s)-DELTA/3)/(DELTA/3),0,1)
        # C7 transition. Its support lies strictly inside the two genuine hard germs.
        from scipy.special import betainc
        chi=betainc(9,9,t)
        temp=raw+chi[:,None]*(filtered-raw)
        return (temp/np.linalg.norm(temp,axis=1)[:,None]).reshape(a.shape+(3,))

    def corrections(self,a,b):
        a=np.asarray(a);b=np.asarray(b);m=(a+b)/2;h=(b-a)/2
        s=m[:,None]+h[:,None]*GX
        value=self.tangent(s)-self.raw(s,True)
        return h[:,None]*np.einsum('j,ijd->id',GW,value)

    def position(self,at):
        if self.density is None:
            self.density=np.vstack((np.zeros(3),np.cumsum(self.corrections(self.grid[:-1],self.grid[1:]),axis=0)))
        s=np.asarray(at,float);a=s.reshape(-1)
        j=np.clip(np.searchsorted(self.grid,a,side='right')-1,0,len(self.grid)-2)
        corr=self.density[j]+self.corrections(self.grid[j],a)
        return (self.raw(a,False)+corr).reshape(s.shape+(3,))

    def residual(self):
        return self.position(np.array([L]))[0]-germ(L,self.phi,True)[0]


def solve(phi,label):
    start=np.array([0.,1.24 if np.sin(phi)>0 else pi-1.24,.136])
    def residual(z):return Curve(phi,z).residual()
    fit=least_squares(residual,start,bounds=([-.45,-pi,.12001],[.45,pi,.22]),xtol=5.e-14,ftol=5.e-14,gtol=5.e-14)
    curve=Curve(phi,fit.x);err=curve.residual()
    if not fit.success or np.max(np.abs(err))>2.e-11 or not .12<curve.r<.2:
        raise ValueError('spatial hard-end displacement did not close '+str((phi,err.tolist())))
    return curve,dict(label=label,phi=float(phi),x=fit.x.tolist(),radius=float(curve.r),straight=curve.e1-curve.e0,
                      displacement_debit=err.tolist(),iterations=fit.nfev)


def radius_target(s):
    from math import comb
    r=2*np.sinh(np.arcsinh(1.5*(T+T**3/3+1/200))/3)
    def jets(z,k):return k*z*(1+z*z),(1+3*z*z)/(1+z*z),4*z/(k*(1+z*z)**3)
    a,u,aa=jets(r,1.);b,v,bb=jets(RM,SCALE);x=s/L
    c=[a,a+L*u/5,a+2*L*u/5+L**2*aa/20,b-2*L*v/5+L**2*bb/20,b-L*v/5,b]
    D=sum(comb(5,j)*c[j]*(1-x)**(5-j)*x**j for j in range(6))
    for right in (False,True):
        d=L-s if right else s
        # MatchedLaw uses exact true on the nearest EPS, then smooth5 weighting back to the quintic.
        m=d<=2*EPS
        base=RM+RM**3/3+(s[m]-L)/SCALE if right else T+T**3/3+1/200+s[m]
        z=2*np.sinh(np.arcsinh(1.5*base)/3);actual=(SCALE if right else 1.)*z*(1+z*z)
        t=np.clip((d[m]-EPS)/EPS,0,1);w=t**3*(10-15*t+6*t*t)
        D[m]=(1-w)*actual+w*D[m]
    return D


def main():
    OUT.mkdir(exist_ok=True)
    if not json.loads((OUT/'exact-brackets.json').read_text())['passed']:raise ValueError('unresolved exact endpoint bracket')
    results=[]
    for base in (pi/2,-pi/2):
        for width in (0.,.017):
            p=base+width;h=.0001
            curves=[];reports=[]
            for j in (-2,-1,0,1,2):
                c,r=solve(p+j*h,j);curves.append(c);reports.append(r)
            c=curves[2]
            s=np.unique(np.r_[np.linspace(0.,L,99),DELTA/4,L-DELTA/4,c.edges-H,c.edges,c.edges+H])
            P=np.array([v.position(s) for v in curves]);T0=c.tangent(s)
            U=(P[0]-8*P[1]+8*P[3]-P[4])/(12*h)
            D=radius_target(s);dn=U/D[:,None]
            cross=np.cross(T0,dn);ar=np.linalg.norm(cross,axis=1)
            E=np.sum(T0*T0,axis=1)-1;F=np.sum(T0*dn,axis=1);G=np.sum(dn*dn,axis=1)-1
            # Long-double ratios suppress cancellation only in diagnostics; no numerical observation is a continuous proof.
            actual=P[2].astype(np.longdouble);tangent=T0.astype(np.longdouble)
            same=-np.inf;pair=None
            for i in range(len(s)):
                delta=actual-actual[i];rr=np.sum(delta*delta,axis=1)
                use=np.abs(s-s[i])>1.e-5
                if np.any(rr[use]<=0):raise ValueError('different hard-end arclength samples coincide')
                perp=delta-(delta@tangent[i])[:,None]*tangent[i]
                v=np.zeros(len(s));v[use]=np.array(.24*np.linalg.norm(perp[use],axis=1)/rr[use],float)
                j=int(np.argmax(v))
                if v[j]>same:same=float(v[j]);pair=[int(i),j]
            report=dict(base=base,offset=width,solutions=reports,s=s.tolist(),smoothing_width=H,hard_collar=DELTA/3,
                        positions=actual.astype(float).tolist(),unit_tangent=T0.tolist(),angular_jet=U.tolist(),
                        fixed_g_radius=D.tolist(),three_gram=np.column_stack((E,F,G)).tolist(),min_area=float(min(ar)),
                        same_meridian_minimum_tested_parameter_separation=.00001,
                        sampled_unit_normal_projection_ratio=same,ordered_indices=pair,whole_shell=False,
                        exact_transverse_normal_prescription_applied=False)
            results.append(report)
            (OUT/'physical-bvp.json').write_text(json.dumps(results,allow_nan=False)+'\n')
    print(json.dumps([dict(offset=r['offset'],base=r['base'],max_gram=float(np.max(np.abs(r['three_gram']))),
                           ordered_ratio=r['sampled_unit_normal_projection_ratio']) for r in results]))


if __name__=='__main__':main()
