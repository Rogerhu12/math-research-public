"""Full Cartesian polar-disk BVP on the fixed R1594 metric and the moving R1624 inner rim.

The moving hard Cauchy data include the complete material C2 jet in every
angle.  Folding the outer half-planes leaves this particular boundary fixed.
Interior modes are true Cartesian polynomials times an outer triple zero.
Finite station values are diagnostics of a globally defined smooth surface.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, least_squares
from scipy.special import eval_jacobi

OUT = Path("glancing_polar_disk_native")
OUT.mkdir(exist_ok=True)
A = 1.25
P = 1 / np.hypot(1., .6 / 2.0134)
D = .6 / 2.0134
ALPHA = .94
WIDTH = .07 * (np.pi / 2 - ALPHA)
CBOUND = 10 / 11.74

def plus(x):
    return np.maximum(x, 0.)

def support_source(phi):
    v = np.arccos(np.clip(abs(np.cos(phi)), 0., 1.))
    t = np.clip((v - ALPHA) / WIDTH, 0., 1.)
    return t**3 * (10 - 15*t + 6*t*t)

A0 = quad(lambda x: support_source(x)*np.sin(x), 0., np.pi/2,
          points=[ALPHA, ALPHA+WIDTH], epsabs=2e-14)[0]
SUP = solve_ivp(lambda x,v:[v[1], support_source(x)-v[0]], (0., 2*np.pi),
                (A0, 0.), method="DOP853", rtol=2e-13, atol=2e-14,
                max_step=.008, dense_output=True)
assert SUP.success
edges = [0., ALPHA, ALPHA+WIDTH, np.pi/2]
g,wg = np.polynomial.legendre.leggauss(100)
phi = np.concatenate([(a+b+(b-a)*g)/2 for a,b in zip(edges, edges[1:])])
weight = np.concatenate([(b-a)*wg/2 for a,b in zip(edges,edges[1:])])
W0, WP0 = SUP.sol(phi)

def length(d,c):
    v = d+c*W0
    return 4*np.sum(weight*np.sqrt(1+v*v+(c*WP0)**2)/(1+v*v))

CAMP = brentq(lambda c:length(0.,c)-2*np.pi*P, 1., 1.04, xtol=4e-15)

def cone(state, qs):
    if state == 0.:
        c,d=0.,D
    elif state == 1.:
        c,d=CAMP,0.
    else:
        c=state*CAMP
        d=brentq(lambda t:length(t,c)-2*np.pi*P,0.,(1-state)*CAMP*A0,xtol=1e-14)
    def rhs(q, y):
        w,wp=SUP.sol(float(y[0]))
        w=d+c*w;wp=c*wp
        return [P*(1+w*w)/np.sqrt(1+w*w+wp*wp)]
    sol=solve_ivp(rhs,(0.,2*np.pi),[0.],method="DOP853",rtol=3e-13,atol=8e-14,
                  max_step=.032,dense_output=True)
    assert sol.success
    ph=sol.sol(qs)[0]
    v,vd=SUP.sol(ph);v=d+c*v;vd=c*vd
    cs=np.cos(ph);si=np.sin(ph)
    er=np.stack([cs,si,0*cs],axis=1)
    ep=np.stack([-si,cs,0*cs],axis=1)
    ez=np.array([0.,0.,1.])
    V=np.sqrt(1+v*v)
    u=(er+v[:,None]*ez)/V[:,None]
    du=(ep+vd[:,None]*ez)/V[:,None]-u*(v*vd/(1+v*v))[:,None]
    t=du/np.linalg.norm(du,axis=1)[:,None]
    n=np.cross(u,t)
    k=(d+c*support_source(ph))*((1+v*v)/(1+v*v+vd*vd))**1.5
    # The constant in the initial cone's vertical position cancels in the difference.
    m0=np.stack([np.cos(qs),np.sin(qs),0*cs+D],axis=1)
    m1=np.stack([-np.sin(qs),np.cos(qs),0*cs],axis=1)
    m2=np.stack([-np.cos(qs),-np.sin(qs),0*cs],axis=1)
    dat=np.stack([u/P-m0,t-m1,P*(-u+k[:,None]*n)-m2],axis=1)
    if state==0.: dat[:]=0.  # exact rotational input
    return dat, dict(c=float(c),d=float(d),clockClosure=float(sol.y[0,-1]-2*np.pi))

def ramp(x):
    e=.09
    if x<e:
        u=x/e
        return e*u**4*(2.5-3*u+u*u)/(1-e),u**3*(10-15*u+6*u*u)/(1-e)
    if x>1-e:
        h,j=ramp(1-x)
        return 1-h,j
    return (x-e/2)/(1-e),1/(1-e)

def metric(r):
    v0=.6*r/np.hypot(1.,.6*r)
    k0=.6/(1+(.6*r)**2)**1.5
    if r<=.75:return np.sqrt(1-v0*v0),v0,k0
    h,hp=ramp((r-.75)/.5)
    v1=D*P
    v=(1-h)*v0+h*v1
    return np.sqrt(1-v*v),v,(1-h)*k0+2*hp*(v1-v0)

def smooth(r):
    a,b=.19,1.12
    t=np.clip((r-a)/(b-a),0.,1.)
    c=t**3*(10-15*t+6*t*t)
    cp=30*t*t*(1-t)**2/(b-a)
    cpp=60*t*(1-t)*(1-2*t)/(b-a)**2
    return c,cp,cpp

def disk_poly(j,k,r):
    y=r/A;x=2*y*y-1;z=1-y*y
    J=eval_jacobi(k,3,j,x)
    Jx=(k+4+j)/2*eval_jacobi(k-1,4,j+1,x) if k else 0.
    Jxx=(k+4+j)*(k+5+j)/4*eval_jacobi(k-2,5,j+2,x) if k>=2 else 0.
    h=z**3*J
    hy=-6*y*z*z*J+4*y*z**3*Jx
    hyy=(-6*z*z+24*y*y*z)*J+(4*z**3-48*y*y*z*z)*Jx+16*y*y*z**3*Jxx
    return y**j*h,(y**j*hy+(j*y**(j-1)*h if j else 0.))/A,(
        y**j*hyy+(2*j*y**(j-1)*hy if j else 0.)
        +(j*(j-1)*y**(j-2)*h if j>=2 else 0.))/A**2

class Grid:
    def __init__(self, nr,nq,kmax,jmax,check=False):
        # Every physical profile break is present on every grid; the independent
        # audit also shifts the angular grid and the interior radial stations.
        seg=[0.,.19,.75,.795,1.12,1.205,A]
        rs=[]
        for a,b in zip(seg,seg[1:]):
            n=max(3,int(np.ceil(nr*(b-a)/A)))
            rs.extend(a+(b-a)*(np.arange(n)+(.37 if check else .5))/n)
        rs=np.unique(np.r_[.0001,rs,seg[1:]])
        qs=(np.arange(nq)+(.413 if check else 0.))*2*np.pi/nq
        rr,qq=np.meshgrid(rs,qs,indexing="ij")
        r,q=rr.ravel(),qq.ravel();self.r=r;self.q=q;self.rs=rs;self.qs=qs
        p,v,kr=np.array([metric(x) for x in rs]).T
        Z=[quad(lambda t:metric(t)[1]/metric(t)[0],0.,x,points=[s for s in seg[1:-1] if s<x],
                epsabs=2e-13,epsrel=2e-13)[0] for x in rs]
        lev=lambda x:np.repeat(x,nq)
        self.p=lev(p);self.ax=np.zeros((len(r),6,3))
        cq,sq=np.cos(q),np.sin(q)
        er=np.stack((cq,sq,0*cq),axis=1);et=np.stack((-sq,cq,0*cq),axis=1)
        self.ax[:,0]=r[:,None]*er;self.ax[:,0,2]=lev(Z)
        self.ax[:,1]=er;self.ax[:,1,2]=lev(v/p)
        self.ax[:,2]=et;self.ax[:,3,2]=lev(kr/p**3)
        self.ax[:,5,2]=lev(v/p/rs)
        self.c,self.cp,self.cpp=smooth(r)
        self.columns=[];self.dims=[];self.tags=[]
        for dim in range(3):
            for j in range(0 if dim==2 else 1,jmax+1,2):
                a=np.sin(j*q) if dim==1 else np.cos(j*q)
                ap=j*(np.cos(j*q) if dim==1 else -np.sin(j*q))
                for k in range(kmax):
                    f,fr,frr=disk_poly(j,k,r)
                    # Six fields in the Cartesian Hessian of the horizontal polar chart.
                    b=np.stack((f*a,fr*a,f*ap/r,frr*a,(fr/r-f/r**2)*ap,
                                (fr/r-j*j*f/r**2)*a),axis=1)
                    self.columns.append(b);self.dims.append(dim);self.tags.append([dim,j,k])
        c,cp,cpp=self.c,self.cp,self.cpp
        self.columns.append(np.stack((c,cp,0*c,cpp,0*c,cp/r),axis=1))
        self.dims.append(2);self.tags.append([2,-1,-1])
        self.B=np.stack(self.columns,axis=2);self.columns=None
        self.dims=np.array(self.dims);self.didx=[np.flatnonzero(self.dims==d) for d in range(3)]
        self.parts=[np.ascontiguousarray(self.B[:,:,ix]) for ix in self.didx]
        self.B=None

    def state(self,u):
        dat,info=cone(u,self.qs)
        b,d,e=np.tile(dat,(len(self.rs),1,1)).transpose(1,0,2)
        c,cp,cpp=[x[:,None] for x in (self.c,self.cp,self.cpp)]
        r=self.r[:,None]
        self.hard=self.ax+np.stack((r*c*b,(c+r*cp)*b,c*d,(2*cp+r*cpp)*b,cp*d,
                                    (c*(b+e)/r+cp*b)),axis=1)
        return info

    def fields(self,coef):
        f=self.hard.copy()
        for d,ix in enumerate(self.didx):
            f[:,:,d]+=self.parts[d]@coef[ix]
        x=f[:,1];y=f[:,2];xp=self.p[:,None]*x
        g00=np.sum(xp*xp,axis=1);g01=np.sum(xp*y,axis=1);g11=np.sum(y*y,axis=1)
        gram=np.stack((g00-1,np.sqrt(2)*g01,g11-1),axis=1)
        cross=np.cross(x,y);area=np.maximum(np.linalg.norm(cross,axis=1),1e-12)
        n=cross/area[:,None]
        m=np.stack((g00/self.p**2,g01/self.p,g11),axis=1)
        b=np.einsum("nki,ni->nk",f[:,3:],n)
        E,F,G=m.T
        det=np.maximum(E*G-F*F,1e-20)
        H=(b[:,0]*G+b[:,2]*E-2*b[:,1]*F)/(2*det)
        K=(b[:,0]*b[:,2]-b[:,1]**2)/det
        dd=np.sqrt(np.maximum(0.,H*H-K))
        cur=np.stack((H-dd,H+dd),axis=1)
        return f,gram,cur,n,area,m,b

    def objective(self,coef,jac,weight):
        f,gram,cur,n,area,m,b=self.fields(coef)
        band=CBOUND-.008
        penalty=np.sign(cur)*plus(abs(cur)-band)*weight
        if not jac:return np.r_[gram.ravel(),penalty.ravel(),.00012*coef]
        npt=len(self.r);nc=len(coef)
        J=np.zeros((npt,3,nc));CJ=np.zeros((npt,2,nc))
        # Generalized eigenvalue derivative with the true moving normal and metric.
        E,F,G=m.T;det=np.maximum(E*G-F*F,1e-20)
        for lo in range(2):
            k=cur[:,lo]; mask=abs(k)>band
            v1=np.stack((b[:,1]-k*F,k*E-b[:,0]),axis=1)
            v2=np.stack((k*G-b[:,2],b[:,1]-k*F),axis=1)
            u=np.where((np.sum(v1*v1,axis=1)>np.sum(v2*v2,axis=1))[:,None],v1,v2)
            bad=np.linalg.norm(u,axis=1)<1e-11
            u[bad]=[1.,0.] if lo==0 else [0.,1.]
            h,j=u.T
            scale=np.sqrt(np.maximum(E*h*h+2*F*h*j+G*j*j,1e-20));h=h/scale;j=j/scale
            acc=f[:,3]*h[:,None]**2+2*f[:,4]*(h*j)[:,None]+f[:,5]*j[:,None]**2
            s0=np.sum(f[:,1]*acc,axis=1);s1=np.sum(f[:,2]*acc,axis=1)
            v0=(G*s0-F*s1)/det;v1=(-F*s0+E*s1)/det
            for dim,ix in enumerate(self.didx):
                L=self.parts[dim].transpose(1,0,2);p=self.p
                J[:,0,ix]=(2*p*p*f[:,1,dim])[:,None]*L[1]
                J[:,1,ix]=(np.sqrt(2)*p)[:,None]*(f[:,1,dim,None]*L[2]+f[:,2,dim,None]*L[1])
                J[:,2,ix]=2*f[:,2,dim,None]*L[2]
                vel=h*f[:,1,dim]+j*f[:,2,dim]
                row=n[:,dim,None]*(h[:,None]**2*L[3]+(2*h*j)[:,None]*L[4]+j[:,None]**2*L[5]
                                    -v0[:,None]*L[1]-v1[:,None]*L[2])
                row-=(2*k*vel)[:,None]*(h[:,None]*L[1]+j[:,None]*L[2])
                CJ[:,lo,ix]=weight*mask[:,None]*row
        return np.vstack((J.reshape(-1,nc),CJ.reshape(-1,nc),.00012*np.eye(nc)))

    def audit(self,coef):
        f,g,k,n,area,m,b=self.fields(coef);x=f[:,0]
        gg=np.max(abs(g/np.array([1.,np.sqrt(2),1.])),axis=1)
        kk=np.max(abs(k),axis=1);i=np.argmax(gg);j=np.argmax(kk)
        return dict(stations=len(x),G=float(gg[i]),rms=float(np.sqrt(np.mean(g*g))),
                    actualC=float(kk[j]),GramLocus=[float(self.r[i]),float(self.q[i])],
                    curvLocus=[float(self.r[j]),float(self.q[j])],minArea=float(min(self.p*area)),
                    minVerticalNormal=float(min(n[:,2])),innerZ=float(np.mean(x[:len(self.qs),2])),
                    components=np.max(abs(g),axis=0).tolist(),maxRimG=float(max(gg[self.r==A])))

def run(name):
    k,j,nr,nq,budget,weight={
        "gram":(5,7,25,44,17,.025),
        "balanced":(7,9,33,48,23,.15),
        "thick":(8,11,40,64,29,.50)
    }[name]
    g=Grid(nr,nq,k,j); fine=Grid(2*nr+9,2*nq+8,k,j,True)
    coef=np.zeros(len(g.tags))
    receipt=[]
    for u in (0.,.25,.5,.75,1.):
        info=g.state(u); fine.state(u)
        raw=fine.audit(coef)
        if u:
            fit=least_squares(lambda c:g.objective(c,False,weight),coef,
                              jac=lambda c:g.objective(c,True,weight),method="trf",x_scale="jac",
                              max_nfev=budget,ftol=5e-13,xtol=5e-13,gtol=5e-13)
            coef=fit.x
            status=dict(calls=fit.nfev,jac=fit.njev,cost=float(fit.cost),stop=int(fit.status))
        else:status=dict(calls=0,jac=0,stop="analytic initial field")
        row=dict(case=name,shape=u,root=info,solver=status,controls=len(coef),raw=raw,
                 fit=g.audit(coef),independent=fine.audit(coef))
        receipt.append(row)
        print("GLANCING-POLAR-WORLD",json.dumps(row),flush=True)
        np.savez_compressed(OUT/("%s-%d.npz"%(name,round(100*u))),coef=coef,
                            tags=np.array(g.tags),u=u,parameters=(P,A,CAMP,CBOUND,ALPHA,WIDTH))
        (OUT/(name+".json")).write_text(json.dumps(receipt,indent=2))

if __name__=="__main__":run(sys.argv[1])
