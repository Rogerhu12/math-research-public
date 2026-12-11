"""Screen explicit Jacobi rotational spheres and both macro isometric poses."""
import json
import os
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.polynomial import polyval, polyder


def jacobi_data(n, k, refinement):
    chi = 4*k/(3+k*k)
    mu = 2*(3-k*k)/(3+k*k)
    g = 4*n*(n+1)/(8*n+4+mu-3*chi)
    p = chi*g
    nu = n-g
    pars = dict(g=str(g), p=str(p), chi=str(chi), mu=str(mu), n=n,
                n1_complement=str(g*g-nu*nu))
    g, p, mu, nu = map(float, (g,p,mu,nu))
    rg = np.sqrt(g)
    co = np.zeros(n+1)
    co[0] = 1.
    for j in range(0,n,2):
        co[j+2] = -co[j]*(n-j)*(n+j+1-2*g)/((j+1)*(j+2))
    der = polyder(co)
    end = max(25., 17/(rg*(1-p/g)))
    y = np.unique(np.r_[np.linspace(0,5,110*refinement+1),
                        np.linspace(5,12,45*refinement+1),
                        np.linspace(12,end,60*refinement+1)])
    def evaluate(x):
        v=x/rg
        t=np.tanh(v)
        lc=np.logaddexp(v,-v)-np.log(2)
        P=polyval(t,co)
        if np.any(P<=0):
            raise ValueError('explicit positive regular Jacobi solution lost')
        return t,lc,P
    def ifun(x,I):
        t,lc,P=evaluate(x)
        return np.exp(-2*g*lc)/(P*P)
    sol=solve_ivp(ifun,[0,end],[0],method='DOP853',dense_output=True,
                  rtol=6e-13,atol=2e-14)
    if not sol.success:
        raise RuntimeError(sol.message)
    I=sol.sol(y)[0]
    t,lc,P=evaluate(y)
    sech2=np.exp(-2*lc)
    u=(g*t+sech2*polyval(t,der)/P)/rg
    T=p*t/rg
    D=(p*p-p*(p-1)*sech2)/g
    S=mu*rg*t/2
    Q=mu*sech2/4-S*S
    r=np.exp(-(g-p)*lc)/P
    h=np.exp(-(mu*g+p)*lc)
    w=np.exp((2*g-p-mu*g)*lc)*P*P
    invH2=np.exp(-2*p*lc)
    return pars,y,tuple(z[:,None] for z in (u,I,S,Q,r,w,h,T,D,invH2))


def geometry(data,e,L,nq,rolling):
    u,I,p,q,r,w,h,t,ds,invH2=data
    angle=np.linspace(0,np.pi,nq)
    C,S=np.cos(angle)[None],np.sin(angle)[None]
    u1=-q+.75*ds-u*u
    t1=ds-t*t
    v=-u-2*p
    k0=(u+p/2-.75*t)/L
    k1=(u-t)*v/L
    k2=((t-2*p)*(u-t)*v+(u1-t1)*v+(u-t)*(-u1-4*(q+p*p)))/L
    h2=-3*q-.75*ds+2*u*u+4*u*p
    A=r*h
    B=r*r*w*k0
    X=r+e*A*C
    Y=-e*A*S/2
    Z=L*I+e*B*C
    ends=[0,-1]
    diameter=2*np.sqrt(np.max(X[:,ends]**2+Z[:,ends]**2))
    marks=2*np.sqrt(np.minimum(e*e*A*A,r*r)+np.minimum(e*e*B*B,(L*I)**2))
    ux=t-u+e*h*v*C
    uy=-e*h*v*S/2
    uz=L*invH2+e*w*k1*C
    vx=-1.5*e*h*S
    vz=-2*e*w*k0*S
    cx=uz-vz*uy
    cy=vz*ux-vx*uz
    cz=vx*uy-ux
    area=np.sqrt((r*cx)**2+(r*cy)**2+cz**2)
    nx,ny,nz=cx/area,cy/area,cz/area
    E=ux**2+uy**2+(r*uz)**2
    F=ux*vx+uy+r*r*uz*vz
    G=vx**2+1+(r*vz)**2
    b11=nx*(q+ds/4+2*u*(u-t)+e*h*h2*C)-ny*e*h*h2*S/2+nz*(-2*L*u*invH2+e*w*k2*C)
    b12=-nx*1.5*e*h*v*S+ny*(t-u)-2*nz*e*w*k1*S
    b22=nx*(-1-3*e*h*C)-ny*1.5*e*h*S-4*nz*e*w*k0*C
    H=(b11*G-2*b12*F+b22*E)/(2*area**2)
    K=(b11*b22-b12*b12)/area**2
    curv=abs(H)+np.sqrt(np.maximum(0,H**2-K))
    mx=float(np.max(curv))
    kbad=float(np.max(np.where(H*H[:,::-1]<0,K,0.)))
    idx=np.unravel_index(np.argmax(curv),curv.shape)
    row=dict(e=e,Lambda=L,Dsample=float(diameter),mark=float(np.max(marks)),
             mark_ratio=float(np.max(marks)/diameter),focal_ratio=1/(mx*diameter),
             kappa=mx,index=[int(idx[0]),int(idx[1])],mark_row=int(np.argmax(marks)),
             opposite_elliptic_sample=kbad)
    if not rolling:
        return row
    nh=r*r*(nx*nx+ny*ny)
    nz2=nz*nz
    left=r*(X*nx+Y*ny)
    vert=Z*nz
    def feasible(R):
        b=left-R*nh
        c=vert-R*nz2
        if np.any((c==0)&(b<=0)):
            return None
        pos=c>0
        neg=c<0
        lo=max(1e-8,float(np.max(-b[pos]/c[pos],initial=0.)))
        hi=min(1e8,float(np.min(-b[neg]/c[neg],initial=np.inf)))
        return np.sqrt(lo*hi) if lo<hi else None
    lower,upper=0.,diameter
    eta=feasible(lower)
    if eta is not None:
        for _ in range(24):
            mid=(lower+upper)/2
            a=feasible(mid)
            if a is None:
                upper=mid
            else:
                lower,eta=mid,float(a)
    row.update(weighted_support_ratio=float(lower/diameter),eta=eta,
               tube_ratio=float(min(1/mx,lower)/diameter))
    return row


def main():
    n=int(os.environ['JACOBI_DEGREE'])
    ranking=[]
    for kn in range(1,11):
        k=Fraction(kn,12)
        pars,y,data=jacobi_data(n,k,1)
        for e in (.29,.31,.322,.332):
            for L in np.linspace(.43,.89,24):
                row=geometry(data,e,float(L),37,False)
                row.update(k=str(k),parameters=pars)
                row['merit']=min(5*row['mark_ratio'],10*row['focal_ratio'])
                ranking.append(row)
    ranking.sort(key=lambda x:-x['merit'])
    fine=[]
    cache={}
    for base in ranking[:10]:
        for dk,dL in [(0.,0.),(-.018,0.),(.018,0.),(0.,-.008),(0.,.008)]:
            k=Fraction(base['k'])+Fraction(str(dk))
            if k not in cache:
                cache[k]=jacobi_data(n,k,3)
            pars,y,data=cache[k]
            row=geometry(data,base['e'],base['Lambda']+dL,113,True)
            row.update(k=str(k),parameters=pars,y_curvature=float(y[row['index'][0]]),
                       y_mark=float(y[row['mark_row']]))
            row['merit']=min(5*row['mark_ratio'],10*row['tube_ratio'])
            fine.append(row)
    best=max(fine,key=lambda x:x['merit'])
    out=dict(degree=n,coarse=len(ranking),refined=len(fine),best=best)
    print('JACOBI_SPHERE',json.dumps(out,allow_nan=False),flush=True)
    Path('jacobi_spheres.json').write_text(json.dumps(dict(summary=out,coarse=ranking,
                                                refined=fine),allow_nan=False)+'\n')


if __name__=='__main__':
    main()
