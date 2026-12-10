"""True annular Darboux input with two co-resonant angular modes.

One amplitude aligns a candidate flat orbit with the radial zero of a''.
The prescribed control word is evaluated even when that alignment is ineligible.
The reported residuals and geometric quantities are floating diagnostics.
"""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import lstsq
from numpy.polynomial import Chebyshev, Polynomial

tau=2
m=3
s=(27+18*np.sqrt(30))/10
omega=np.sqrt(s)
alpha=3.7-s
L=np.pi/omega
R=np.exp(L)
rstar=np.exp(np.arctan2(2*tau*omega,-alpha)/omega)
C=2*np.pi/L

def profile(n,k):
    lam=n*n-1
    B=tau*(alpha+1+2*lam)/(2*omega)
    h=B/(tau+k)
    coeff={0:1.}
    for j in range(tau+k-1,tau-1,-1):
        nxt={}
        for n0,c in coeff.items():
            for sign in (-1,1):
                shift=-sign*(1j*n0+h+B/j)/(2j)-(2*j+1)/2
                nxt[n0+sign]=nxt.get(n0+sign,0)+c*shift
        coeff=nxt
    normal=sum(coeff.values()).real
    power=np.array([1+omega*(h-(alpha+1)/(2*omega)+1j*n0) for n0 in coeff])
    c=np.array(list(coeff.values()))/normal
    def evaluate(r,k=0):
        r=np.array(r,dtype=float)
        factor=np.ones(power.shape,dtype=complex)
        for j in range(k):factor*=power-j
        return np.real(np.sum(c*factor*np.exp(np.log(r[...,None])*(power-k)),axis=-1))
    return evaluate

F1=profile(m,1)
F2=profile(2*m,4)
def word_terms(r,fun,n):
    v=fun(r);d=fun(r,1)
    return d-n*n*v/r,(d-v/r)/r
def a_raw(r):
    return r**alpha*np.sin(omega*np.log(r))**(2*tau)
anorm=quad(a_raw,1,R,epsabs=1e-14,epsrel=1e-13)[0]
def afield(r):
    x=omega*np.log(r);sn=np.sin(x);cs=np.cos(x)
    aa=a_raw(r)/anorm
    ab=r**(alpha-1)*sn**(2*tau-1)*(alpha*sn+2*tau*omega*cs)/anorm
    return aa,ab

def data(r,q,b,scale):
    sh=r.shape
    fr=np.zeros(sh);fq=np.zeros(sh);hrr=np.zeros(sh);hrt=np.zeros(sh);htt=np.zeros(sh);f=np.zeros(sh)
    for n,fun,amp in ((m,F1,scale),(2*m,F2,scale*b)):
        co=np.cos(n*q);si=np.sin(n*q);v=amp*fun(r);d=amp*fun(r,1)
        f+=v*co;fr+=d*co;fq-=n*v/r*si
        hrr+=amp*fun(r,2)*co;hrt-=n*(d-v/r)/r*si;htt+=(d-n*n*v/r)/r*co
    return f,fr,fq,hrr,hrt,htt

def harmonic_slack(b):
    tot=0
    for n,fun,amp in ((m,F1,1.),(2*m,F2,b)):
        ends=amp*np.array([fun(1),fun(R)])
        u,v=np.linalg.solve([[1,1],[R**n,R**(-n)]],ends)
        def energy(r):
            f=amp*fun(r)-u*r**n-v*r**(-n)
            d=amp*fun(r,1)-n*u*r**(n-1)+n*v*r**(-n-1)
            return np.pi*(r*d*d+n*n*f*f/r)
        tot+=quad(energy,1,R,epsabs=2e-11,epsrel=2e-12)[0]
    return tot

def flat_nodes(b,N):
    # cos(mq)=+/-1 or cos(mq)=-P/(4bQ); detect real sign brackets only.
    rr=np.linspace(1+1e-7,R-1e-7,N)
    def poly(r,kind):
        u,p=word_terms(r,F1,m);v,q=word_terms(r,F2,2*m)
        if kind=='plus':return u+b*v
        if kind=='minus':return -u+b*v
        return -4*u*p*q+2*v*p*p-16*b*b*v*q*q
    out=[]
    for kind in ('plus','minus','interior'):
        y=poly(rr,kind)
        for j in np.flatnonzero(y[1:]*y[:-1]<0):
            root=brentq(lambda r:poly(r,kind),rr[j],rr[j+1],xtol=2e-14)
            u,p=word_terms(root,F1,m);v,q=word_terms(root,F2,2*m)
            if kind=='interior' and (abs(q)<1e-14 or abs(p/(4*b*q))>=1):continue
            xx=1. if kind=='plus' else -1. if kind=='minus' else -p/(4*b*q)
            ap,app=afield(root)
            out.append(dict(r=float(root),kind=kind,cosmq=float(xx),det_Ha=float(ap*app/root)))
    return out

def rd(j,r):
    # Every basis function and its first two derivatives vanish at both rigid collars.
    u=2*(r-1)/(R-1)-1;factor=2/(R-1)
    poly=Chebyshev.basis(j)*Chebyshev([.5,0,-.5])**3
    return poly(u),poly.deriv(1)(u)*factor,poly.deriv(2)(u)*factor**2

def colloc(b,scale,nr,nq,jmax,kmax,fit=None):
    radii=1+(R-1)*(1-np.cos(np.pi*(np.arange(nr)+.5)/nr))/2
    angles=2*np.pi*(np.arange(nq)+.159)/nq
    rr,qq=np.meshgrid(radii,angles,indexing='ij')
    f,fr,fq,l,n,h=data(rr,qq,b,scale);det=l*h-n*n
    G=1+fr*fr+fq*fq;ap,app=afield(rr)
    source=-2*(G*app*ap/rr+det*ap*ap)
    first=h*app+l*ap/rr
    cols=[]
    for j in range(jmax):
        v,d,dd=rd(j,rr)
        for k in range(kmax+1):
            ang=m*k;co=np.cos(ang*qq);si=np.sin(ang*qq)
            cols.append((h*dd*co+l*(d/rr-ang**2*v/rr**2)*co
                        +2*n*ang*(d-v/rr)/rr*si).ravel())
    M=np.array(cols).T;norms=np.linalg.norm(M,axis=0)
    if fit is None:
        normalized=M/np.maximum(norms,1e-20)
        coeff,res,rank,sv=lstsq(normalized,source.ravel(),cond=2e-12,lapack_driver='gelsd')
        fit=coeff/np.maximum(norms,1e-20)
    else:rank=-1
    error=(M@fit).reshape(rr.shape)-source
    shape=G**1.5
    mean=((1+fq*fq)*l-2*fr*fq*n+(1+fr*fr)*h)/(2*shape)
    disc=np.maximum(0.,mean*mean-det/G**2)
    maxcurv=float(np.max(np.abs(mean)+np.sqrt(disc)))
    return fit,dict(nr=nr,nq=nq,j=jmax,k=kmax,rank=int(rank),linear_first=float(np.max(abs(first))),
                   source_sup=float(np.max(abs(source))),error_sup=float(np.max(abs(error))),
                   rms=float(np.sqrt(np.mean(error**2))),curvature=maxcurv,fabs=float(np.max(abs(f))),
                   coef_norm=float(np.linalg.norm(fit)))

def main():
    u,p=word_terms(rstar,F1,m);v,q=word_terms(rstar,F2,2*m)
    b2=p*p/(8*q*q)-u*p/(4*q*v)
    chosen=[('prescribed',.35)]
    if b2>0 and abs(p/(4*np.sqrt(b2)*q))<1:chosen.append(('flat-orbit',np.sqrt(b2)))
    summary=dict(tau=tau,nk=[[3,1],[6,4]],omega=omega,alpha=alpha,R=R,rstar=rstar,
                 radial_normalizer=anorm,align_b2=b2,rows=[])
    for tag,b in chosen:
        # One fixed unit-normalized stroke capacity for this word; no retuning on refined grids.
        slack=harmonic_slack(b);scale=R/np.sqrt(slack/C)
        term=dict(tag=tag,b=b,scale=scale,cap=C,initial_slack=slack*scale**2,
                  height_upper=np.sqrt(slack/C)*scale,diameter_lower=2*R,tests=[])
        for nn in (2048,8192):term[f'flat_{nn}']=flat_nodes(b,nn)
        for nr,nq,j,k in ((32,36,7,4),(48,54,11,6),(64,72,15,8)):
            sol,tr=colloc(b,scale,nr,nq,j,k)
            _,va=colloc(b,scale,2*nr+1,2*nq+1,j,k,sol)
            term['tests'].append(dict(train=tr,held=va))
        print('POLAR',tag,'R',R,'scale',scale,'align_b2',b2,'FLATS',term['flat_8192'],
              'HELD',[(a['held']['error_sup'],a['held']['curvature']) for a in term['tests']],flush=True)
        summary['rows'].append(term)
    Path(os.environ['GLOBAL_RETURN']).write_text(json.dumps(summary,separators=(',',':'),allow_nan=False)+'\n')

if __name__=='__main__':main()
