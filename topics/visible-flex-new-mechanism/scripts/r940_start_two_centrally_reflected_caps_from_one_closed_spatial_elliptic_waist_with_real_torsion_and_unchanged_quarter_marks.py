"""Full closed spatial waist with nonzero Frenet torsion, no artificial product cylinder."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson

from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse

def f_derivatives(u,power):
    # sin^3 u cos^p u, with p even. Use its exact finite Fourier representation.
    n=3+power;coeff={0:1.}
    for a in [1/(2j)]*3+[.5]*power:
        plus=a;minus=-a if np.iscomplexobj(a) else a
        nxt={}
        for k,v in coeff.items():
            nxt[k+1]=nxt.get(k+1,0)+v*plus;nxt[k-1]=nxt.get(k-1,0)+v*minus
        coeff=nxt
    return [sum((v*(1j*k)**j*np.exp(1j*k*u)).real for k,v in coeff.items()) for j in range(4)]

def waist(E,amp,power,n):
    old=np.linspace(0.,2*np.pi,16385);raw=f_derivatives(old,power)[1]
    arc=cumulative_simpson(np.hypot(E.R,amp*raw),x=old,initial=0.)
    R=arc[-1]/(2*np.pi);theta=2*np.pi*np.arange(n)/n
    u=np.interp(R*theta,arc,old)
    X,T,N,rho=E.waist(u);ey=np.zeros_like(X);ey[:,1]=1.
    phi,dp,_=E.arcinv(u);v=np.hypot(E.a*np.sin(phi),E.b*np.cos(phi))
    ru=3*v*(E.a**2-E.b**2)*np.sin(phi)*np.cos(phi)*dp/(E.a*E.b)
    f,fu,fuu,fuuu=f_derivatives(u,power);ku=-ru/rho**2
    x=X+amp*f[:,None]*ey;dx=E.R*T+amp*fu[:,None]*ey
    d2=E.R**2*N/rho[:,None]+amp*fuu[:,None]*ey
    d3=E.R**2*ku[:,None]*N-E.R**3*T/rho[:,None]**2+amp*fuuu[:,None]*ey
    D=np.linalg.norm(dx,axis=1);tan=dx/D[:,None]
    norm=d2-tan*np.sum(d2*tan,axis=1)[:,None];ll=np.linalg.norm(norm,axis=1)
    no=norm/ll[:,None];vv=-np.cross(tan,no);cross=np.cross(dx,d2)
    k=ll/D**2;tors=np.sum(cross*d3,axis=1)/np.sum(cross*cross,axis=1)
    m=tors
    a=np.c_[k,m,tan,vv,no,x];h=n//2
    reflected=np.c_[k[h:],-m[h:],-tan[h:],vv[h:],-no[h:],-x[h:]]
    inverse=np.max(abs(a[:h]-reflected))
    macro=np.linalg.norm(x[0])-np.linalg.norm(x[n//4])
    return R,a,float(macro),float(inverse)

def transport(R,w,hold,depth,n,dt):
    state=np.r_[R,0.,w.ravel()];wave=np.arange(n//2+1)
    wave=np.where(wave<=n//3,1j*wave,0.);c=1/.966;L=5.7;xf=.57
    def diff(f):
        return np.fft.irfft(np.fft.rfft(f,axis=0)*wave[:,None],n=n,axis=0)
    def values(l,y):
        C,v=y[:2];a=y[2:].reshape(n,14);k,m=a[:,:2].T
        lo=np.max(-c*k-c*m**2/np.maximum(c+k,.002))
        hi=np.min(c*k-c*m**2/np.maximum(c-k,.002))
        t=np.clip((l-hold)/.23,0.,1.);f=t**3*(10-15*t+6*t*t)
        rem=max(.45,L-l);acc=6*(xf-C-v*rem)/rem**2-2*(-1-v)/rem
        desired= -depth*max(0.,-lo)*(1-f)-acc/max(.1,C)*f
        K=np.clip(desired,lo,hi) if hi>=lo else (lo+hi)/2
        nn=(K+m*m)/np.maximum(.0002,k)
        return C,v,a,k,m,nn,K,lo,hi
    def rhs(l,y):
        C,v,a,k,m,nn,K,lo,hi=values(l,y);d=diff(np.c_[m,nn])/C
        t,b,no=a[:,2:5],a[:,5:8],a[:,8:11]
        return np.r_[v,-C*K,np.c_[d[:,0]+v/C*(nn-k),d[:,1]-2*v/C*m,
            m[:,None]*no,nn[:,None]*no,-m[:,None]*t-nn[:,None]*b,b].ravel()]
    l=0.;history=[];store=[];reason='requested_free_length'
    while l<L:
        C,v,a,k,m,nn,K,lo,hi=values(l,state)
        f=.95*np.max((abs(k+nn)+np.hypot(k-nn,2*m))/2)
        D=2*np.linalg.norm(a[:,11:14],axis=1).max()
        if not history or l-history[-1][0]>.04:
            history.append([l,C,v,K,f,D,k.min(),k.max(),abs(m).max(),lo,hi,abs(diff(a[:,11:14])-C*a[:,2:5]).max()])
            store.append(a.copy())
        if lo>=hi or f>1.002 or D>3.05/.3 or k.min()<=.003 or abs(v)>1.04 or C<.25:
            reason=('empty_curvature' if lo>=hi else 'focal' if f>1.002 else 'point_diameter'
                    if D>3.05/.3 else 'small_angular_curvature' if k.min()<=.003 else 'polar_radius_or_slope')
            break
        h=min(dt,L-l);a1=rhs(l,state);b1=rhs(l+h/2,state+h*a1/2)
        c1=rhs(l+h/2,state+h*b1/2);d1=rhs(l+h,state+h*c1);state+=h*(a1+2*b1+2*c1+d1)/6;l+=h
    C,v,a,k,m,nn,K,lo,hi=values(l,state)
    return dict(reached=l,C=C,Cprime=v,reason=reason,minimum_k=k.min(),maximum_m=abs(m).max(),
                angular_X_residual=abs(diff(a[:,11:14])-C*a[:,2:5]).max()),np.array(history),np.array(store)

def main():
    shape=np.load(sys.argv[1])['shape'];E=Ellipse(shape);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    records=[]
    for n in (128,256):
        specs=[(d,p,h) for d,p in [(0.,4),(.6,4),(1.3,4),(2.,4),(1.3,8),(2.,8),(2.8,8)] for h in (.25,.70,1.1)]
        if n==256:
            best_by_amp=[max([r for r in records if r['lift']==d],key=lambda r:r['reached']) for d in (0.,.6,1.3,2.,2.8)]
            specs=[(r['lift'],r['power'],r['negative_duration']) for r in best_by_amp]
        furthest=-1.
        for amp,power,hold in specs:
            R,w,macro,inv=waist(E,amp,power,n);rr,hh,st=transport(R,w,hold,.65,n,.0035 if n==128 else .0018)
            rr.update(angular=n,lift=amp,power=power,negative_duration=hold,waist_radius=R,
                      initial_two_mark_bound=macro,antipodal_frame_error=inv,
                      initial_max_torsion=np.max(abs(w[:,1])),initial_strong_end_m=float(w[0,1]))
            records.append(rr)
            print('TRUE_SPATIAL_ANTIPODAL_WAIST_AND_CAP',json.dumps(rr),flush=True)
            if rr['reached']>furthest and amp>0:
                furthest=rr['reached'];np.savez_compressed(out/('deepest-nonplanar-half-cap-%s.npz'%n),history=hh,frame=st,original_waist=w)
    (out/'actual-spatial-waists.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
