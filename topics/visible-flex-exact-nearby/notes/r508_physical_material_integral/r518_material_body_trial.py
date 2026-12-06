"""Choose a full material body comparison on the verified physical clock.

The binary64 coefficients define a trial.  Sampled residuals from this file
guide the radial partition; the continuous residual is an independent check.
"""
import argparse
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from r508_material_scalar import Scalar,root_table
from r518_pointwise_root_body import root_only,trace_coefficients,projected

SHIFT=.43
START=.00002

class Reference:
    def __init__(self,folder,N):
        self.z=Scalar(folder/'meta.json',folder/'jets.bin')
        self.roots=json.loads((folder/'roots.json').read_text())
        self.clock=[json.loads(x) for x in (folder/'metric.ndjson').read_text().splitlines()]
        self.ends=np.array([r['r'] for r in self.clock])
        self.N=N
        y=2*np.pi*np.arange(N)/N
        n=np.arange(self.z.jets.shape[1])[:,None]
        self.angle=np.angle((np.exp(1j*y)+SHIFT)/(1+SHIFT*np.exp(1j*y)))
        self.jac=3*(1+SHIFT**2+2*SHIFT*np.cos(y))/(1-SHIFT**2)
        j2=-6*SHIFT*np.sin(y)*self.jac/(1-SHIFT**2)
        co=np.cos(n*y);si=np.sin(n*y)
        self.angular=np.array([co,-n*si*self.jac,-n*n*co*self.jac**2-n*si*j2])
        self.times=np.array([np.mean(a['root']) for a in self.roots])
        self.middle=np.mean(self.times)
        self.limits=np.unique(np.r_[self.ends,self.z.times,5.05,6.])
        self.wb=6.-5.05

    @lru_cache(maxsize=8)
    def panel(self,i):
        v,p,h,a=self.z.data(i)
        return v.c,p.c,self.z.times[i+1]-self.z.times[i],np.stack([x.c for x in a])
    @lru_cache(maxsize=8)
    def metric(self,i):
        r=self.clock[i]
        return .5*(r['l']+r['r']),.5*(r['r']-r['l']),[np.array(r[k]).mean(axis=1) for k in ('u','k','kp','lw')]
    def fields(self,tau):
        z=self.z
        i=max(0,min(len(z.times)-2,np.searchsorted(z.times,tau,side='right')-1))
        V0,P0,h,acc=self.panel(i);d=tau-z.times[i];x=d/h
        n=np.arange(6);pw=x**n
        q=pw@acc
        p=P0+d*((pw/(n+1))@acc)
        v=V0+d*P0+d*d*((pw/((n+1)*(n+2)))@acc)
        if tau>5.05:
            xx=min(1.,(tau-5.05)/self.wb)
            for c,a in zip((z.ca.c,z.cb.c),((0,0,0,1,-3,3,-1),(0,0,0,-1,5,-9,7,-2))):
                j=np.arange(len(a));a=np.array(a);pwr=xx**j
                fi=self.wb*xx*(pwr@(a/(j+1)))
                v=v+c*(self.wb**2*xx**2*(pwr@(a/((j+1)*(j+2))))+max(0.,tau-6.)*fi)
                p=p+c*fi;q=q+c*(pwr@a)
        mi=max(0,min(len(self.clock)-1,np.searchsorted(self.ends,tau)))
        mid,rad,cc=self.metric(mi);xx=(tau-mid)/rad
        u,k,kp,lw=(np.polynomial.polynomial.polyval(xx,a) for a in cc)
        w=np.exp(lw); w2=w*w
        v0,va,vaa=self.angular.transpose(0,2,1)@v;p0,pa=self.angular[:2].transpose(0,2,1)@p;q0=q@self.angular[0]
        W=2*v0-(p0*p0+va*va)/w2
        C=(vaa+u*p0)/w2-1;M=(pa-u*va)/w2;S=(q0-u*p0)/w2-1
        det=S*C-M*M;F=det-k*W/w2;U=p0*det/(C*W)
        return w,u,k,kp,W,C,M,S,F,2*U-u,-2*(p0*M+va*C)/W,p0

def make_trial(ref,side,M,folder,rtol=.0001):
    eps=1-2*side;rt=ref.times[side];cap=root_only(ref.roots[side],side)
    kap0,kap1,kap2,kap3=np.mean(cap['kap'],axis=1)
    a0=1/(32*np.sqrt(kap0));a1=-a0*kap1/(2*kap0)
    w,u,_,_,W,C,Mc,Sc,F,g,ell,p=ref.fields(rt)
    det=Sc*C-Mc*Mc
    m0=eps*(u*Sc/C+p*det/(C*W))
    h0=eps*g+.5*kap1/kap0
    f0=-2*a0/3;f1=2*(m0*f0-a1-4*a0*h0)
    kfreq=np.arange(ref.N//2+1)
    def deriv(v):
        return ref.jac*np.fft.irfft(1j*kfreq*np.fft.rfft(v),n=ref.N)
    f1a=deriv(f1)
    def four(v):return np.fft.rfft(v)[:M+1]/ref.N
    def val(f):return np.fft.irfft(f,n=ref.N)*ref.N
    def dval(f):return val(1j*np.arange(M+1)*f)*ref.jac
    grids=np.arange(ref.N);cs=root_table(ref.N)
    trace=trace_coefficients(ref.z,__import__('r508_material_scalar').Ball(rt))
    G0=projected(cap,trace,ref.z,side,grids,ref.N,cs,0.,(0.,0.))[0].c
    ym=np.sqrt(abs(ref.middle-rt));y0=np.sqrt(START)
    B=four(y0*G0)
    @lru_cache(maxsize=128)
    def terms(y):
        t=y*y;w,u,k,kp,W,C,Mc,Sc,F,g,ell,p=ref.fields(rt+eps*t)
        if t<.00025:
            kap=kap0+t*(kap1+t*(kap2+t*kap3));kt=kap1+t*(2*kap2+3*t*kap3)
            rem=(kap2+t*kap3)/kap0
        else:
            kap=-k/t;kt=(-eps*kp-kap)/t
            rem=((kap-kap0)/kap0-t*kap1/kap0)/(t*t)
        a=1/(32*np.sqrt(kap));h=eps*g+kt/(2*kap);w2=w*w
        m=eps*(u*Sc/C+p*F/(C*W));qi=np.sqrt(W)/(-C*w)
        b=eps*(-Mc/C-y*np.sqrt(kap)*qi)
        P=-w2*(2*k*W/w2+3*F)/(2*C*W*np.sqrt(kap))
        L=np.sqrt(kap)*ell*ell*qi*qi/8
        v=np.sqrt(kap/kap0)
        div2=a0*(((kap-kap0)/(kap0*t))**2*(v+2)/(2*v*(1+v)**2)-.5*rem)
        R=2*(div2+4*(a*h-a0*h0)/t+4*a*h*h-P-t*L-(m-m0)*f0/t-b*f1a-m*f1)
        return 2*y*b,2*y*m,R
    def rhs(y,F):
        b,m,G=terms(y);return four(G-b*dval(F)-m*val(F))
    ys=[y0];fields=[B];slopes=[rhs(y0,B)];cost=0.; signedMass=0.;maxErr=0.; tooFine=0
    def piece(a,b,B,depth):
        nonlocal cost,signedMass,maxErr,tooFine
        hm=b-a;md=(a+b)*.5;A0=rhs(a,B);A1=rhs(md,B+hm/2*A0);A2=rhs(md,B+hm/2*A1)
        A3=rhs(b,B+hm*A2);C=B+hm/6*(A0+2*A1+2*A2+A3);E=rhs(b,C)
        D=C-B;H2=3*D-hm*(2*A0+E);H3=-2*D+hm*(A0+E)
        local=0.;full=0.;mass=-np.inf
        for xx in (.125,.375,.5,.625,.875):
            q=B+xx*(hm*A0+xx*(H2+xx*H3))
            dq=A0+xx*(2*H2+3*xx*H3)/hm
            b1,m1,G=terms(a+xx*hm)
            rr=val(dq)+b1*dval(q)+m1*val(q)-G
            local=max(local,np.max(abs(val(four(rr)))));full=max(full,np.max(abs(rr)))
            mass=max(mass,np.max(-m1))
        if local>rtol and depth<9 and hm>1e-7:
            L=piece(a,md,B,depth+1)
            return piece(md,b,L,depth+1)
        if local>rtol:tooFine+=1
        cost=(cost+hm*full)*np.exp(hm*max(mass,0));signedMass+=hm*mass
        maxErr=max(maxErr,full);ys.append(b);fields.append(C);slopes.append(E);return C
    cuts=np.unique(np.r_[y0,np.sqrt(eps*(ref.limits[(eps*(ref.limits-rt)>START)&(eps*(ref.limits-rt)<ym**2)]-rt)),ym])
    cuts=cuts[np.r_[True,np.diff(cuts)>2e-12]]
    for a,b in zip(cuts[:-1],cuts[1:]):
        B=piece(a,b,B,0)
    w,u,k,kp,W,C,*_=ref.fields(ref.middle)
    Aq=(-w*C/np.sqrt(W))*(val(B)+f0/ym**3+f1/ym)
    np.savez(folder/('body-trial-'+str(side)+'.npz'),y=np.array(ys),b=np.array(fields),by=np.array(slopes),raw=Aq,x=ref.angle)
    return dict(side=side,cells=len(ys)-1,weightedSampledResidual=cost,sampledNegativeMassIntegral=signedMass,
                sampledResidualMax=maxErr,indicatedCells=tooFine)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('input',type=Path);a.add_argument('--angles',type=int,default=256)
    a.add_argument('--modes',type=int,default=64);a.add_argument('--tolerance',type=float,default=.0001)
    p=a.parse_args();ref=Reference(p.input,p.angles)
    reports=[make_trial(ref,s,p.modes,p.input,p.tolerance) for s in (0,1)]
    from ast import literal_eval
    def ints(tag):
        body=(Path(__file__).parents[1]/'2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.py').read_text()
        return np.array(literal_eval(next(l[len(tag)+1:] for l in body.splitlines() if l.startswith(tag+'='))))/1e9
    ar=ints('RE')+1j*ints('IM');ac=ar[0].real+2*np.real(ar[1:]@np.exp(1j*np.outer(np.arange(1,len(ar)),ref.angle)))
    av=sum(np.load(p.input/('body-trial-'+str(i)+'.npz'))['raw'] for i in (0,1))
    print(json.dumps(dict(sides=reports,sampledReferenceError=np.max(abs(av-ac)))),flush=True)
