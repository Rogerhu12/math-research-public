"""Exact rational equatorial enclosures and a sampled Cauchy evolution in physical angle.
Run without arguments for the axes. --target DIRECTORY/fixed-target.json evolves the two seeds.
"""
import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np


def bessel_interval(k, q):
    term = q**k / math.factorial(k)
    total = term
    for j in range(1, 17):
        term *= -q*q / (j*(k+j))
        total += term
    following = total - term*q*q / (17*(k+17))
    return min(total, following), max(total, following)


def axes_harmonic():
    q = F(6,25)
    intervals = []
    for side in (0,1):
        lower, upper = bessel_interval(0, q)
        for k in range(1, 17):
            lo, hi = bessel_interval(k,q)
            factor = (-1)**(side*k)*(F(1,2*k+1) + F((-1)**k,1-2*k))
            lower += min(factor*lo, factor*hi)
            upper += max(factor*lo, factor*hi)
        tail = 2*q**17/math.factorial(17)/(1-q/18)
        intervals.append((lower-tail, upper+tail))
    return intervals


def axes_positive():
    # Polynomial for exp(i eta) with eta = phi - u; frequencies are 2*j.
    m=8
    coefficients={j:F(math.comb(2*m,m-j),4*j*math.comb(2*m,m)) for j in range(1,m+1)}
    coefficients.update({-j:-v for j,v in list(coefficients.items())})
    h=sum(abs(v) for v in coefficients.values())
    term={0:F(1)}
    total=term.copy()
    order=19
    for step in range(1,order+1):
        product={}
        for i,v in term.items():
            for j,w in coefficients.items():
                product[i+j]=product.get(i+j,0)+v*w
        term={i:v/step for i,v in product.items()}
        for i,v in term.items():
            total[i]=total.get(i,0)+v
    # The antiperiodic primitive is minus half its integral over a half-circle.
    error=F(11,7)*h**(order+1)/math.factorial(order+1)
    a=sum(v/(2*j+1) for j,v in total.items())
    b=sum(v*(1 if j%2==0 else -1)/(2*j+1) for j,v in total.items())
    return (a-error,a+error),(b-error,b+error)


def outward(x):
    scale = 10**13
    return [int(x[0]*scale) / scale, math.ceil(x[1]*scale)/scale]


def initial(kind, u):
    if kind == 'harmonic':
        modes = np.array([24/25])
    elif kind.startswith('fejer'):
        n=int(kind[5:])
        j=np.arange(1,n+1)
        modes=(1-j/(n+1))*5*np.sin(j*np.pi/5)/(np.pi*j)
    else:
        m = 8
        modes = np.array([math.comb(2*m,m-j)/math.comb(2*m,m) for j in range(1,m+1)])
    j = np.arange(1, len(modes)+1)
    phi = u + (modes/(2*j)) @ np.sin(2*j[:,None]*u)
    kappa = 1 + modes @ np.cos(2*j[:,None]*u)
    T = np.array([-np.sin(phi),np.cos(phi),np.zeros_like(u)])
    Nu = np.array([np.cos(phi),np.sin(phi),np.zeros_like(u)])
    k = np.fft.fftfreq(len(u),1/len(u))
    inv = np.zeros_like(k, dtype=complex)
    np.divide(1,1j*k,where=k!=0,out=inv)
    X = np.fft.ifft(np.fft.fft(T,axis=1)*inv,axis=1).real
    Ez = np.zeros_like(T)
    Ez[2] = 1.
    return kappa, np.vstack((np.zeros_like(u),-kappa,X,Ez,T,Nu))


def profile(meta, scale):
    arcs = []
    angle = 0.
    arclength = 0.
    for target, cap in zip((meta['frozen_peak'],-math.atan2(1,meta['physical_cut']['backgroundSlope'])),meta['turn_caps']):
        slope = np.sign(target-angle)
        cap *= scale
        dt = abs(target-angle)/(.9*cap)
        for length,curv,acc in ((.1*dt,0,slope*cap/(.1*dt)),(.8*dt,slope*cap,0),(.1*dt,slope*cap,-slope*cap/(.1*dt))):
            arcs.append((arclength,arclength+length,angle,curv,acc))
            angle += curv*length+acc*length*length/2
            arclength += length
    return arcs


def evolve(kind, meta, scale, order, target, step, export=None):
    points=4*order
    u=np.arange(points)*2*np.pi/points
    modes=np.arange(points//2+1)
    cutoff=modes<=order
    _, U=initial(kind,u)
    def derivative(f):
        return np.fft.irfft(np.fft.rfft(f,axis=-1)*(1j*modes*cutoff),axis=-1)
    def project(f):
        return np.fft.irfft(np.fft.rfft(f,axis=-1)*cutoff,axis=-1)
    def rhs(s,r,V):
        x=s-start
        ang=angle+curv*x+acc*x*x/2
        rp=np.sin(ang)
        rpp=np.cos(ang)*(curv+acc*x)
        M,N=V[:2]
        L=(M*M-r*rpp)/N
        A,T,nu=V[5:8],V[8:11],V[11:14]
        Lu,Mu=derivative(np.stack((L,M)))
        deriv=np.vstack((Lu-rp*M/r, Mu+r*rp*L+rp*N/r,A,L*nu,M/r*nu,-L*A-M/r*T))
        return rp, project(deriv)
    def audit(s,r,V):
        x=s-start
        ang=angle+curv*x+acc*x*x/2
        rpp=np.cos(ang)*(curv+acc*x)
        M,N=V[:2]
        L=(M*M-r*rpp)/N
        X,A,T,nu=V[2:5],V[5:8],V[8:11],V[11:14]
        B=derivative(X)/r
        dot=lambda a,b: np.sum(a*b,axis=0)
        aa,ab,bb=dot(A,A),dot(A,B),dot(B,B)
        sigma=abs((aa+bb)*.5-1)+np.hypot((aa-bb)*.5,ab)
        en=np.cross(B.T,A.T).T/np.sqrt(aa*bb-ab*ab)
        Lh=dot(project(L*nu),en); Mh=dot(derivative(A),en)/r; Nh=dot(derivative(B),en)/r
        det=aa*bb-ab*ab
        tr=(bb*Lh+aa*Nh-2*ab*Mh)/det
        prod=(Lh*Nh-Mh*Mh)/det
        K=abs(tr/2)+np.sqrt(np.maximum(0,tr*tr/4-prod))
        return {'ell':float(s),'max_principal':float(K.max()),'gram':float(sigma.max()),'min_abs_N':float(np.min(abs(N))),
                'max_radius':float(np.max(np.linalg.norm(X,axis=0))), 'min_support':float(np.min(dot(X,en)))}
    arcs=profile(meta,scale)
    r=1.
    rows=[]
    for start,end,angle,curv,acc in arcs:
        if target<=start:break
        stop=min(end,target)
        for b in sorted({z for z in (0.,.0025,.005,.01,.02,.03,.05,.08,.1,.125,.15,.2,.25,.275,.3,.325,.35,.375,.4,.425,.45,.475,stop) if start-1e-14<=z<=stop}):
            s=rows[-1]['ell'] if rows else 0.
            n=math.ceil((b-s)/step)
            ds=(b-s)/n if n>0 else 0.
            for i in range(n):
                t=s+i*ds
                dr1,k1=rhs(t,r,U)
                dr2,k2=rhs(t+ds/2,r+ds*dr1/2,U+ds*k1/2)
                dr3,k3=rhs(t+ds/2,r+ds*dr2/2,U+ds*k2/2)
                dr4,k4=rhs(t+ds,r+ds*dr3,U+ds*k3)
                U+=ds/6*(k1+2*k2+2*k3+k4)
                r+=ds/6*(dr1+2*dr2+2*dr3+dr4)
                if not np.isfinite(U).all() or np.max(abs(U))>1e6: return rows+[{'breakdown_before':b}]
            rows.append(audit(b,r,U))
    if export is not None:
        s=rows[-1]['ell']
        start,end,angle,curv,acc=next(part for part in arcs if part[0]<=s<=part[1])
        h=s-start
        ang=angle+curv*h+acc*h*h/2
        rp=np.sin(ang)
        rpp=np.cos(ang)*(curv+acc*h)
        M,N=U[:2]
        L=(M*M-r*rpp)/N
        X,A,T,nu=U[2:5],U[5:8],U[8:11],U[11:14]
        X_u=derivative(X)
        X_uu=derivative(X_u)
        X_su=derivative(A)
        X_ss=project(L*nu)
        np.savez_compressed(export,ell=s,u=u,r=r,rp=rp,rpp=rpp,M=M,N=N,L=L,
                          X=X,A=A,T=T,nu=nu,X_u=X_u,X_uu=X_uu,X_su=X_su,X_ss=X_ss,
                          degree=order,step=step,scale=scale,peak=meta['frozen_peak'],
                          turn_caps_unscaled=meta['turn_caps'],background_slope=meta['physical_cut']['backgroundSlope'])
    return rows


if __name__ == '__main__':
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument('--target',type=Path)
    parser.add_argument('--seed',choices=['harmonic','positive','fejer32','fejer64'],default='positive')
    parser.add_argument('--scale',type=float,default=1.)
    parser.add_argument('--degree',type=int,default=96)
    parser.add_argument('--peak',type=float)
    parser.add_argument('--second-cap',type=float)
    parser.add_argument('--export',type=Path)
    parser.add_argument('--stop',type=float,default=.1)
    parser.add_argument('--step',type=float,default=.0001)
    args=parser.parse_args()
    a,b=axes_harmonic()
    print(json.dumps({'harmonic_a':outward(a),'harmonic_b':outward(b),'harmonic_gap':outward((a[0]-b[1],a[1]-b[0]))}))
    pa,pb=axes_positive()
    print(json.dumps({'positive_a':outward(pa),'positive_b':outward(pb),'positive_gap':outward((pa[0]-pb[1],pa[1]-pb[0]))}))
    if args.target:
        meta=json.loads(args.target.read_text())
        if args.peak is not None: meta['frozen_peak']=args.peak
        if args.second_cap is not None: meta['turn_caps'][1]=args.second_cap
        result=evolve(args.seed,meta,args.scale,args.degree,args.stop,args.step,args.export)
        print(json.dumps(result,indent=1))
