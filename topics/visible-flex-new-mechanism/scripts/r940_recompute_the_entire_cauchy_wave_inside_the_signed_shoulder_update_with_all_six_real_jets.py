"""Free planar curvature, signed intrinsic curvature profile, full physical shoulder.
Use material angle phi on the entire quarter, not normal angle."""
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse as sp
from scipy.special import betainc
from scipy.sparse.linalg import splu
from pathlib import Path
import sys, json, hashlib, time
from r940_solve_the_424_disk_in_cartesian_positions_with_common_closed_pole_and_positive_density import Layer, outer, samples, pairs, dot, length, mul, out, dens, solve, radial
pi=np.pi
class SavedLayer(Layer):
    def __init__(self,rows,nr,na):
        self.r,self.a=rows
        assert len(self.r)==nr+1 and len(self.a)==na+1
        assert np.all(np.diff(self.r)>0) and np.all(np.diff(self.a)>0)
        self.rad=BSpline(np.r_[[0.]*5,self.r,[1.]*5],np.eye(nr+5)[:,3:-3],5)
        self.ang=[];self.sizes=[]
        for left,right in [(1,-1),(-1,1),(1,1)]:
            z=self.a
            t=np.r_[-z[3:0:-1],z,pi-z[-2:-5:-1]]
            W=np.eye(na+1)
            E=np.vstack([left*W[1],W,right*W[-2]])
            E=E[:,int(left<0):na+1-int(right<0)]
            self.ang.append(BSpline(t,E,3))
            self.sizes.append((nr-1)*E.shape[1])
        self.coef=np.zeros(sum(self.sizes))

class Waist:
    def __init__(self,cfg):
        z=np.asarray(cfg["turn_knots"]);cut=z[-1];m=len(z)-1
        # Cubic density on [0,cut], constant thereafter. First two controls
        # identical, last three set to zero above the constant background.
        W=np.vstack([np.eye(m-1)[0],np.eye(m-1),np.zeros((3,m-1))])
        self.bs=BSpline(np.r_[[0.]*3,z,[cut]*3],W,3)
        self.cut=cut;self.z=z;self.A=self.bs.antiderivative()
        self.full=self.A(cut);self.d0=np.array(cfg['turn_guess'])
        assert len(self.full)==len(self.d0)
    def fields(self,t):
        end=np.minimum(t,self.cut)
        return (self.A(end)-t[:,None]*self.full/(pi/2),
                self.bs(end)-self.full/(pi/2))

class Arc:
    def __init__(self,obj,a):
        z=np.unique(np.r_[0.,obj.z,a,pi/2]);v,w=np.polynomial.legendre.leggauss(10)
        self.tp=(z[:-1,None]+np.diff(z)[:,None]*(1+v)/2).ravel()
        self.mass=np.diff(z)[:,None]*w/2
        self.j=np.searchsorted(z,a);self.D=obj.fields(self.tp)[0]
        self.Da,self.Dd=obj.fields(a);self.a=a;self.obj=obj
    def curve(self,par):
        d=par[:-1];C=par[-1]
        th=self.tp+self.D@d;sn=np.sin(th);cs=np.cos(th)
        # primitive and its full derivative in the free turn coordinates
        F=np.column_stack([sn,cs,cs[:,None]*self.D,-sn[:,None]*self.D])
        quad=np.einsum("ij,ijk->ik",self.mass,F.reshape(*self.mass.shape,-1))
        E=np.vstack([np.zeros(F.shape[1]),np.cumsum(quad,axis=0)])
        n=len(d);B=E[self.j];stop=E[-1]
        w=stop[0]-stop[1]
        if not .58<C<1.7:raise ValueError("poor amplitude")
        dd=np.r_[np.zeros(len(d)),1/C]
        c0=1-self.obj.full@d/(pi/2);kt=np.r_[c0,c0+d]/C
        if max(abs(kt))>5.3:raise ValueError("not a thick convex waist")
        x=stop[0]-B[:,0];y=B[:,1]
        dx=stop[2:2+n]-B[:,2:2+n];dy=B[:,2+n:]
        q=self.a+self.Da@d;t=1+self.Dd@d
        a=np.cos(q);b=np.sin(q);dc=-b[:,None]*self.Da;ds=a[:,None]*self.Da
        vv=[(x,dx,y,dy),(-b,-ds,a,dc),
            (-t*a,-t[:,None]*dc-a[:,None]*self.Dd,-t*b,-t[:,None]*ds-b[:,None]*self.Dd)]

        Y=C*np.array([np.column_stack([X,Y]) for X,_,Y,_ in vv])
        dY=np.pad(C*np.array([np.stack([dX,dY],axis=1) for _,dX,_,dY in vv]),((0,0),(0,0),(0,0),(0,1)))+Y[:,:,:,None]*dd
        return C,dd*C,Y,dY,dict(intercepts=(stop[:2]*C).tolist(),max_k=float(kt.max()),
            min_k=float(kt.min()),weak_curvature=float(c0/C),spare=C*(pi/4-self.obj.cut))
class Orbit:
    def __init__(self,cfg):
        # Pole and mouth are clamped through second derivatives. Interior curvature can have either sign.
        e=np.linspace(0.,1.,cfg['nj']+1);self.B=BSpline(np.r_[[0.]*5,e,[1.]*5],np.eye(cfg['nj']+5)[:,3:-3],5)
        self.waist=Waist(cfg);self.end=4+cfg['nj']-1
        self.start=np.r_[cfg['pole'],cfg['L'],np.zeros(self.end-4),self.waist.d0,1.]
    def values(self,y,x,M,C,dc):
        L=x[3];dL=np.eye(1,len(x),3).ravel()
        if not 1.28<L<3.2:raise ValueError("meridian")
        A,B,Z=outer(y,3,0)
        u=A[:,0];v=y-A[:,0]-B[:,0]
        J=C*u+L*v+M@x[4:self.end]
        if (J/y).min()<.46:raise ValueError("axis")
        Jx=np.column_stack([np.zeros((len(y),3)),v,M,u[:,None]*dc])
        return L,J,dL/L,Jx/J[:,None]

def base(y,nphi,z):
    F=np.zeros((6,len(y)*nphi,3,5));outer0=[]
    for k,(dr,da) in enumerate(pairs):
        W,U,Z=[h[:,0] for h in outer(y,3,dr)]
        outer0.append(W)
        if not da:
            F[k,:,2,0]=np.repeat(z*W,nphi)
            F[k,:,2,1]=-np.repeat(U,nphi)
            F[k,:,2,2]=np.repeat(float(dr==0)-W,nphi)
    return F,outer0

class Family:
    def __init__(self,layers):
        self.all=layers
        self.sizes=np.sum(np.array([b.sizes for b in layers]),axis=0).tolist()
        self.coef=self.pack()
    def pack(self):
        a=[np.split(b.coef,np.cumsum(b.sizes)[:2]) for b in self.all]
        return np.concatenate([col for group in zip(*a) for col in group])
    def ops(self,y,a):
        operators=[b.ops(y,a) for b in self.all]
        return [[sp.hstack([L[k][i] for L in operators],format='csr') for i in range(3)] for k in range(6)]
    def jets(self,ops,v):return Layer.jets(self,ops,v)
    def unpack(self,v):
        blocks=np.split(v,np.cumsum(self.sizes)[:2])
        cols=[np.split(c,np.cumsum([b.sizes[i] for b in self.all])[:-1]) for i,c in enumerate(blocks)]
        for i,b in enumerate(self.all):b.coef=np.concatenate([s[i] for s in cols])
def shoulder_basis(rho,n,count):
    # Each working cell is a full cubic in distance u=1-y.
    v=np.arange(4)/3
    B=np.stack([(1-v)**3,3*v*(1-v)**2,3*v*v*(1-v),v**3],axis=1)
    u=((np.arange(count)[:,None]+v)/n).ravel()
    y=1-u
    M=rho.B(y,nu=2)
    cols=np.column_stack([u*(24-84*u+60*u*u),u*(-60+180*u-120*u*u),M])
    mat=(np.linalg.inv(B)@cols.reshape(count,4,-1)).reshape(4*count,-1)
    mat[abs(mat)<5.e-11]=0
    return mat

def active_map(rho,cfg):
    # Select the successively entering controls from the actual B-spline
    # expansion of J'', not an approximation by radial point inequalities.
    knots=np.r_[np.zeros(5),np.linspace(0.,1.,cfg['nj']+1),np.ones(5)]
    import math
    n=len(rho.start)
    G=np.zeros((len(knots)-6,n))
    # Bernstein-independent clamped coefficient rows for the two base polynomials.
    # Use the exact B-spline polynomial blossom (mean elementary symmetric monomials).
    for i in range(len(G)):
        z=1-knots[i+1:i+6]
        p=np.poly(-z)/np.array([math.comb(5,j) for j in range(6)])
        G[i,3]=4*p[3]-7*p[4]+3*p[5]
        G[i,n-1]=1-10*p[3]+15*p[4]-6*p[5]
    G[3:-3,4:rho.end]=np.eye(rho.end-4)
    for k in [5,4]:
        G=k*(G[1:]-G[:-1])/(knots[k+1:-1]-knots[1:-k-1])[:,None]
        knots=knots[1:-1]
    # Return the second derivative in order from waist to pole. Its first
    # row is 0. The next row is 2*tau/nj. Every cubic basis is nonnegative.
    G=G[::-1].copy()
    G[abs(G)<1e-9]=0
    assert np.max(abs(G[0]))==0
    select=np.r_[3,n-1,4:rho.end]
    cells=cfg["saddle_cells"]
    cert=shoulder_basis(rho,cfg["nj"],cells)
    t=(np.arange(cells)[:,None]+np.arange(4)/3).ravel()
    knots=1-knots[::-1]
    B=BSpline(knots,np.eye(len(G)),3)(t/cfg['nj'])
    u=np.arange(4)/3
    C=np.stack([(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3],axis=1)
    err=np.max(abs((B@G[:,select])-np.vstack([C@a for a in cert.reshape(cells,4,-1)])))
    if err>2e-8:raise ArithmeticError(('cubic coefficient discrepancy',err))
    return G

def jtab(rho,y,k):
    M=rho.B(y,nu=k)
    a,b,_=outer(y,3,k)
    c=a[:,0];v=(y if k==0 else float(k==1))-c-b[:,0]
    S=np.zeros((len(y),len(rho.start)))
    S[:,3]=v;S[:,4:rho.end]=M;S[:,-1]=c
    return S

def seat_matrix(rho,cfg):
    nc=cfg["cover"];n=cfg["nj"]
    v=np.arange(5)/4
    z=np.column_stack([(1-v)**4,4*v*(1-v)**3,6*v*v*(1-v)**2,4*v**3*(1-v),v**4])
    y=1-((np.arange(nc)[:,None]+v)/n).ravel()
    H=np.kron(np.eye(nc),np.linalg.inv(z))
    u,w=np.polynomial.legendre.leggauss(36)
    tau=1-((np.arange(nc)[:,None]+.5+.5*u)/n).ravel()
    return [H@jtab(rho,y,1),H@jtab(rho,y,2),np.tile(w/(2*n),nc),*[jtab(rho,tau,k) for k in range(3)]]

def arc_cost(rho,cfg,par):
    P,Q,wt,U,V,W=rho.seat
    L=par[3]
    v=np.eye(len(par))[3]/L
    da=np.zeros(len(par));da[rho.end:-1]=-rho.waist.full/(pi/2)
    a=1+da@par
    # Convex hull of the two degree-elevated derivatives on each complete cell.
    p=P@par/L;q=cfg['R']*(Q@par)/L**2
    h=np.hypot(p,q)
    dh=(p[:,None]*(P/L-p[:,None]*v)+q[:,None]*(cfg['R']*Q/L**2-2*q[:,None]*v))/np.maximum(h,1e-14)[:,None]
    floor=cfg['arc_margin'];cw=cfg['arc_cost']/np.sqrt(len(p))
    rr=h+floor-a
    residual=cw*np.maximum(rr,0.)
    D=cw*(rr>0)[:,None]*(dh-da)
    # A differentiable interior angle travel predictor. Price negative J_yy
    # separately in the complete saddle basis. The floor in the square root
    # is part of the search only; return the actual clock if the signs allow it.
    y=U@par;b=V@par/L;c=W@par
    e=a*a-b*b
    def clip(x,mu):
        h=np.hypot(x,mu)
        t=.5*(x+h)+1e-11
        return t,.5*(1+x/h)
    s,ds=clip(c,.0001)
    f,df=clip(e,.0006)
    speed=np.sqrt(s/(y*f));time=wt@speed
    J=wt*speed*.5
    dv=V/L-b[:,None]*v
    grad=(J*ds/s)@W-(J/y)@U-(J*df/f)@(2*a*da-2*b[:,None]*dv)
    goal=cfg['travel'];g=cfg['travel_cost']
    good=(c.min()>0 and e.min()>0 and a>0)
    diag=dict(weak=float(a/par[-1]),min_second=float(q.min()),arc_clearance=float(a-h.max()),
              geometric=float(h.max()/max(a,1.e-10)),growth=float(y.min()),
              travel=float(wt@np.sqrt(c/(y*e))) if good else None,
              surrogate=float(time),angle_needed=float(pi/2-rho.waist.cut))
    return np.r_[residual,g*min(time-goal,0.)],np.vstack([D,g*grad if time<goal else grad*0.]),diag

def tied(x,rho,cfg):
    n=len(rho.start);j=rho.end-1
    D=cfg["nj"]**3*(5./3.)
    h,U,V,L=x[:4];C=x[n-1]
    z=x.copy();A=np.eye(n)
    z[4]=(6*L-10*C-U*V/(6*L))/D
    A[4]=0.
    A[4,1]=-V/(6*L*D);A[4,2]=-U/(6*L*D)
    A[4,3]=(6+U*V/(6*L**2))/D;A[4,n-1]=-10/D
    # At the waist-indexed cubic knots B_0=(1-17(1-y))_+^3.
    # On both complete cells all remaining active coefficients are equal.
    length=cfg["slope"]
    R=rho.positive_kernel[1:5]
    B=R[:,j-3:j+1]
    da=np.zeros(n);da[rho.end:-1]=-rho.waist.full/(pi/2)
    a=1+da@z[:n]
    apex=L*L*length*a
    dval=L*L*length*da;dval[3]+=2*length*L*a
    A[j-3:j+1]=0;z[j-3:j+1]=0.
    z[j-3:j+1]=np.linalg.solve(B,apex-R@z[:n])
    A[j-3:j+1]=np.linalg.solve(B,dval[None,:]-R@A)
    if max(abs(R@z[:n]-apex))>5.e-10:raise ArithmeticError("two-cell coefficients")
    return z,A

import subprocess,ctypes,tempfile
cpp=r"""
#include <cmath>
#include <vector>
#include <algorithm>
#include <array>
using namespace std;
using row=array<double,14>;
extern "C" int belt(int n,int m,double e,double C,double k,double mu,const double *t,row *w,row *out){
    // row=Jc,J^2 b,X,T,V,N ; time in true meridian units
    vector<row> b(n),k1(n),k2(n),k3(n),k4(n);
    vector<double> a(n+6),q(n+6);
    double h=2*acos(-1.)/n,dtmax=.158/n;
    auto R=[&](row *u,row *v,double s)->bool{
        double r=max(0.,1-s/e),z=mu*(1-r*r*r);
        double j=C*k*mu*(s-e/4+e*pow(r,4)/4);
        double J=C*(1+k*mu*(s*s/2-e*s/4+e*e*(1-pow(r,5))/20));
        double d2=C*k*z/J;
        for(int i=0;i<n;i++){
            if(!(u[i][0]>.009))return false;
            double l=u[i][1]/(J*J),g=(l*l-d2)*J/u[i][0];
            if(!(abs(g)<22.)||(abs(l)+sqrt(d2))*dtmax>1.16*h*u[i][0])return false;
            q[i+3]=l;a[i+3]=J*g;
            for(int r=0;r<3;r++){
                v[i][2+r]=u[i][8+r];v[i][5+r]=l*u[i][11+r];
                v[i][8+r]=g*u[i][11+r];
                v[i][11+r]=-g*u[i][8+r]-l*u[i][5+r];
            }
        }
        for(int i=0;i<3;i++){
            a[i]=a[n+i];a[n+3+i]=a[i+3];
            q[i]=q[n+i];q[n+3+i]=q[i+3];
        }
        auto grad=[&](double *p){return (8*(p[1]-p[-1])+p[-2]-p[2])/(12*h);};
        for(int i=0;i<n;i++){
            v[i][0]=grad(&q[i+3])+j*a[i+3]/J;
            v[i][1]=grad(&a[i+3]);
            for(int j0=0;j0<2;j0++){
                auto V=[&](int d){int j=i+d;return u[j<0?j+n:j>=n?j-n:j][j0];};
                v[i][j0]+=.0012*(V(3)+V(-3)-6*(V(2)+V(-2))+15*(V(1)+V(-1))-20*V(0))/(.82/n);
            }
        }
        return true;
    };
    auto trial=[&](const vector<row>&f,double dt){
        for(int i=0;i<n;i++)for(int j=0;j<14;j++)b[i][j]=w[i][j]+dt*f[i][j];
    };
    double s=0;
    for(int h0=0;h0<m;h0++){
        // Count determined by normalized times only, independent of design.
        int count=max(1,int(ceil(.139*(t[h0]-(h0?t[h0-1]:0.))/dtmax)));
        double dt=(e*t[h0]-s)/count;
        for(int j0=0;j0<count;j0++){
            if(!R(w,k1.data(),s))return 100+h0;
            trial(k1,dt/2);
            if(!R(b.data(),k2.data(),s+dt/2))return 2;
            trial(k2,dt/2);
            if(!R(b.data(),k3.data(),s+dt/2))return 3;
            trial(k3,dt);
            if(!R(b.data(),k4.data(),s+dt))return 4;
            for(int i=0;i<n;i++)for(int j=0;j<14;j++)
                w[i][j]+=dt*(k1[i][j]+2*(k2[i][j]+k3[i][j])+k4[i][j])/6;
            s+=dt;
        }
        copy(w,w+n,out+h0*n);
    }
    return 0;
}
"""
def compile_wave():
    global wave
    with tempfile.TemporaryDirectory() as root:
        path=Path(root)
        (path/'belt.cpp').write_text(cpp)
        subprocess.run(['g++','-std=c++17','-O3','-march=x86-64-v2','-shared','-fPIC',str(path/'belt.cpp'),'-o',str(path/'belt.so')],check=True)
        wave=ctypes.CDLL(str(path/'belt.so')).belt
        ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
        wave.argtypes=[ctypes.c_int]*2+[ctypes.c_double]*4+[ptr]*3
        wave.restype=ctypes.c_int

class Forward:
    def __init__(self,grid,n):
        self.grid=grid;self.n=n
        cfg=grid.cfg
        self.rho=grid.rho
        self.nu=grid.nu
        t=(1-grid.y)*cfg['nj']
        self.rows=np.flatnonzero((t>1.e-9)&(t<2.0000000001))[::-1]
        self.ids=(self.rows[:,None]*len(grid.a)+np.arange(len(grid.a))[None,:]).ravel()
        times=np.unique(np.r_[np.linspace(.02,2,37),t[self.rows]])
        self.at=np.searchsorted(times,t[self.rows])
        self.times=times;self.ang=Arc(self.rho.waist,np.linspace(0.,pi/2,n//4+1))
        theta=np.arange(n)*(2*pi/n)
        u=np.arange(n)%(n//2)
        self.q=np.minimum(u,n//2-u)
        self.sign=np.sign(np.column_stack([np.cos(theta),np.sin(theta)])+1e-14)
        af=grid.a*n/(2*pi)
        ai=af.astype(int);al=af-ai
        self.ai=(ai[:,None]+np.arange(-1,3)[None,:])%n
        self.al=np.column_stack([-al*(al-1)*(al-2)/6,(al+1)*(al-1)*(al-2)/2,
                         -(al+1)*al*(al-2)/2,(al+1)*al*(al-1)/6])
    def propagate(self,x):
        n=self.n;cfg=self.grid.cfg
        e=x[3]/cfg['nj'];m=cfg['slope']
        c,_,Y,_,meta=self.ang.curve(x[self.rho.end:self.nu])
        k=meta['weak_curvature']
        R=np.zeros((n,14))
        R[:,2:4]=Y[0,self.q]*self.sign;R[:,4]=cfg['halfdepth']
        R[:,5:7]=Y[1,self.q]*self.sign[:,::-1]/c
        R[:,10]=1.
        R[:,11:]=np.cross(R[:,8:11],R[:,5:8])
        R[:,0]=dot(Y[2,self.q]*self.sign,R[:,11:13])/c
        z=np.empty((len(self.times),n,14))
        err=wave(n,len(z),e,c,k,m,self.times,R,z)
        if err:raise ValueError(('saddle exits',n,err))
        s=e*self.times;l=np.maximum(0.,1-self.times)
        d=m*(1-l**3);H=m*(s-e/4+e*l**4/4)
        I=m*(s*s/2-e*s/4+e*e*(1-l**5)/20)
        J=c*(1+k*I);jp=c*k*H;d2=c*k*d/J
        b=z[:,:,1]/J[:,None]**2;w=z[:,:,0]/J[:,None]
        a=(b*b-d2[:,None])/w
        foc=cfg['R']*(abs(a+w)+np.hypot(a-w,2*b))*.5
        # angular interpolation of frames and shape before forming normalized derivatives
        Z=np.concatenate((z[:,:,2:],a[:,:,None],b[:,:,None],w[:,:,None]),axis=2)
        B=np.einsum('rijd,ij->rid',Z[self.at][:,self.ai],self.al)
        X,T,V,N=np.split(B[:,:,:12],4,axis=2)
        aa,bb,ww=[B[:,:,k:k+1] for k in range(12,15)]
        q=(jp/J)[self.at,None,None]
        jets=np.array([X,-V,T,aa*N,-bb*N-q*T,ww*N-q*V]).reshape(6,-1,3)
        if not np.isfinite(foc).all() or not np.isfinite(jets).all():raise ValueError('nonfinite wave')
        return jets,foc[:,:n//4+1]
    def all(self,x,jac):
        jets,foc=self.propagate(x)
        ij=np.unravel_index(foc.argmax(),foc.shape)
        peak=[float(foc[ij]),float(self.times[ij[0]]*x[3]/self.grid.cfg['nj']),float(ij[1]*(2*pi/self.n))]
        mu=.008
        p=(foc-.966)/mu
        keep=p>-12
        scale=self.grid.cfg["wave_gate"]*np.sqrt(len(self.grid.y)*len(self.grid.a)/foc.size)
        val=scale*mu*np.logaddexp(0.,p[keep])
        if not jac:return jets,None,val,None,peak
        der=np.zeros(jets.shape+(self.nu,))
        dres=np.zeros((len(val),self.nu))
        fac=scale/(1+np.exp(-p[keep]))
        for j in [3]+list(range(self.rho.end,self.nu)):
            h=1.5e-6
            xl=x.copy();xr=x.copy();xl[j]-=h;xr[j]+=h
            jl,fl=self.propagate(xl)
            jr,fr=self.propagate(xr)
            der[:,:,:,j]=(jr-jl)/(2*h)
            dres[:,j]=fac*(fr[keep]-fl[keep])/(2*h)
        return jets,der,val,dres,peak

class Grid:
    def __init__(self,cfg,rho,layers,y,a):
        self.M=rho.B(y);self.rho=rho;self.y=y;self.a=a;self.cfg=cfg
        self.C,self.W=base(y,len(a),cfg['halfdepth']);self.layer=layers[-1]
        self.arc=Arc(rho.waist,a)
        for i,(dr,da) in enumerate(pairs):
            W,U,Z=[h[:,0,None] for h in outer(y,3,dr)]
            t=y[:,None];t1=(t if dr==0 else float(dr==1))-W-U
            t2=(.5*t*t if dr==0 else t if dr==1 else 1)-.5*W-U-Z
            self.C[i,:,0,1]=(t1*np.cos(a+da*pi/2)).ravel()
            self.C[i,:,1,1]=(t1*np.sin(a+da*pi/2)).ravel()
            cs=2**da*np.cos(2*a+da*pi/2)
            self.C[i,:,2,3]=(-.5*t2*(float(da==0)+cs)).ravel()
            self.C[i,:,2,4]=(-.5*t2*(float(da==0)-cs)).ravel()
        self.fixed=np.zeros(self.C.shape[:-1])
        for b in layers[:-1]:
            self.fixed+=b.jets(b.ops(y,a))
        self.ops=self.layer.ops(y,a)
        self.nu=len(rho.start)
    def eval(self,x,jac=False,detail=False):
        x,chain=tied(x,self.rho,self.cfg)
        h,cx,cy=x[:3];end=self.rho.end
        Cb,dc,Y,dY,meta=self.arc.curve(x[end:self.nu])
        L,J,dL,dJ=self.rho.values(self.y,x[:self.nu],self.M,Cb,dc)
        J=J.repeat(len(self.a));dJ=dJ.repeat(len(self.a),axis=0)
        basis=np.r_[1,L,h,cx,cy]
        comb=np.zeros((5,self.nu));comb[1,3]=1;comb[2:,:3]=np.eye(3)
        jets=self.C@basis+self.fixed+self.layer.jets(self.ops,x[self.nu:])
        for i,(dr,da) in enumerate(pairs):
            jets[i,:,:2]+=(self.W[i][:,None,None]*Y[da]).reshape(-1,2)
        X,S,T,P,Q,Z=jets
        U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
        cr=np.cross(U,V);area=length(cr)
        if area.min()<1e-7:raise ValueError('singular')
        N=cr/area[:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
        b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
        r=self.cfg['R'];axis=np.asarray(self.cfg['flow_axis'])
        rad=length(X);flow=dot(N*axis,X-r*N)
        outv=[];blocks=[]
        def add(value,deriv,idx=None,scale=1.,smooth=0.):
            if idx is None:idx=slice(None)
            if not smooth:g=value[idx]*scale
            else:
                idx=value/smooth > -12
                v=value[idx]/smooth
                g=np.logaddexp(0.,v)*(smooth*scale)
                scale=scale/(1+np.exp(-v))
            if not len(g):return
            outv.append(g)
            if not jac:return
            # Partials w.r.t. X,U,V,A,B,C,N. Missing slots are identically zero.
            grad=deriv(idx)
            if 6 in grad:
                d=grad.pop(6);n=N[idx];q=(d-mul(dot(d,n),n))/area[idx,None]
                grad[1]=grad.get(1,0)+np.cross(V[idx],q)
                grad[2]=grad.get(2,0)+np.cross(q,U[idx])

            dd=np.zeros((len(g),5));curve=np.zeros((len(g),len(dc)));col=[None]*3
            logL=np.zeros(len(g));logJ=logL.copy()
            for t,z in grad.items():
                a,b=pairs[t]
                zz=z/((L**a)*(J[idx,None]**b))
                df=dot(zz,jets[t,idx])
                logL-=a*df;logJ-=b*df
                dd+=np.einsum('ik,ikj->ij',zz,self.C[t,idx])
                iy,ia=pairs[t]
                kk=np.arange(len(X))[idx]
                curve+=np.einsum('il,ilk->ik',zz[:,:2],dY[ia,kk%len(self.a)])*self.W[t][kk//len(self.a),None]
                for l in range(3):
                    tmp=self.ops[t][l][idx].multiply(zz[:,l,None]).tocsr()
                    col[l]=tmp if col[l] is None else col[l]+tmp
            dense=dd@comb+logL[:,None]*dL+logJ[:,None]*dJ[idx]
            dense[:,end:]+=curve
            table=sp.hstack([sp.csr_matrix(dense),*col],format='csr')
            blocks.append(table.multiply(scale[:,None]).tocsr() if smooth else table*scale)

        add(E-1,lambda i:{1:2*U[i]})
        add(F,lambda i:{1:V[i],2:U[i]},scale=np.sqrt(2.))
        add(G-1,lambda i:{2:2*V[i]})
        focus,convex,flowweight,sizeweight=self.cfg['gate']
        add(flow-.03,lambda i:{0:N[i]*axis,6:(X[i]-2*r*N[i])*axis},None,flowweight,-.004)
        add(rad-self.cfg['radius_target'],lambda i:{0:X[i]/rad[i,None]},None,sizeweight,.002)

        slack=self.cfg['slack']
        for alpha,beta,margin,weight in [(1.,-r,slack,focus),(1.,r,slack,focus),(0.,r,0.,convex)]:
            # Require the actual generalized radii, not principal values in the unachieved target.
            a=alpha*E+beta*b0;d=alpha*G+beta*b2;b=alpha*F+beta*b1
            low=.5*(a+d-np.hypot(a-d,2*b))
            def mineig(i):
                th=.5*np.arctan2(2*b[i],a[i]-d[i]);p=-np.sin(th);q=np.cos(th)
                v=mul(p,U[i])+mul(q,V[i])
                t=-beta*N[i];pp=p*p;pq=2*p*q;qq=q*q
                return {1:mul(2*alpha*p,v),2:mul(2*alpha*q,v),
                        3:mul(pp,t),4:mul(pq,t),5:mul(qq,t),
                        6:-beta*(mul(pp,A[i])+mul(pq,B[i])+mul(qq,C[i]))}
            if weight:add(low-margin,mineig,None,weight,-self.cfg['soft_focus'])
        # Both extremal eigenvalues of G-I; the two signed hinge costs
        # are continuous through a repeated eigenvalue.
        cap=self.cfg['gram_cap'];wg=self.cfg['gram_weight']
        mag=np.hypot(E-G,2*F)
        for sign in (-1,1):
            val=.5*(sign*(E+G-2)+mag)
            def active(i):
                th=.5*np.arctan2(2*F[i],E[i]-G[i])
                p=np.cos(th);q=np.sin(th)
                if sign<0:p,q=-q,p
                direction=mul(p,U[i])+mul(q,V[i])
                return {1:mul(2*sign*p,direction),2:mul(2*sign*q,direction)}
            add(val-cap,active,None,wg,.004)
        dw=-self.rho.waist.full/(pi/2)
        kvec=(1+dw@x[end:self.nu-1]+np.r_[0.,x[end:self.nu-1]])/Cb
        kder=(np.pad(dw+np.vstack([np.zeros(len(dw)),np.eye(len(dw))]),((0,0),(0,1)))-kvec[:,None]*dc)/Cb
        scale=np.sqrt(len(X))*.45
        outv.append(scale*(np.maximum(kvec-3.295,0.)+np.minimum(kvec+3.295,0.)))
        if jac:
            dk=scale*kder*((kvec>3.295)|(kvec< -3.295))[:,None]
            blocks.append(sp.hstack([sp.csr_matrix((len(kvec),end)),sp.csr_matrix(dk),sp.csr_matrix((len(kvec),len(x)-self.nu))],format="csr"))

        vy=np.repeat(-outer(self.y,3,2)[0][:,0]-outer(self.y,3,2)[1][:,0],len(self.a))
        uy=np.repeat(outer(self.y,3,2)[0][:,0],len(self.a))
        M2=self.rho.B(self.y,2).repeat(len(self.a),axis=0)
        ddy=np.column_stack([np.zeros((len(J),3)),vy,M2,uy[:,None]*dc])
        Jyy=vy*L+M2@x[4:end]+uy*Cb
        K=-Jyy/(J*L**2)
        KK=(b0*b2-b1*b1)/D
        err=r*r*(b0*b2-b1*b1-K*D)
        gw=r*r*self.cfg['gauss']
        def dgauss(i):
            return {1:-2*mul(K[i],mul(G[i],U[i])-mul(F[i],V[i])),
                    2:-2*mul(K[i],mul(E[i],V[i])-mul(F[i],U[i])),
                    3:-mul(b2[i],N[i]),4:mul(2*b1[i],N[i]),5:-mul(b0[i],N[i]),
                    6:-mul(b2[i],A[i])+mul(2*b1[i],B[i])-mul(b0[i],C[i])}
        add(err/(r*r),dgauss,scale=gw)
        if jac:
            dK=-ddy/(J[:,None]*L**2)-K[:,None]*(2*dL+dJ)
            correction=sp.csr_matrix((-gw*D[:,None])*dK)
            blocks[-1]+=sp.hstack([correction,sp.csr_matrix((len(J),len(x)-self.nu))],format='csr')
        # Every angular curvature is bounded from below on the positive-seat variant.
        floor=self.cfg['turn_floor'];ww=self.cfg['turn_weight']*np.sqrt(len(J)/len(kvec))
        outv.append(ww*np.minimum(kvec-floor,0))
        if jac:
            dk=ww*kder*(kvec<floor)[:,None]
            blocks.append(sp.hstack([sp.csr_matrix((len(kvec),end)),sp.csr_matrix(dk),sp.csr_matrix((len(kvec),len(x)-self.nu))],format='csr'))
        Mdd=self.rho.positive_kernel[2:self.cfg['saddle_cells']+3]
        turns=Mdd@x[:self.nu]
        wcon=np.sqrt(len(J)/len(turns))*self.cfg['saddle_weight']
        bound=self.cfg['saddle_floor']
        outv.append(wcon*np.minimum(turns-bound,0.))
        if jac:
            gcon=sp.csr_matrix(Mdd*(wcon*(turns<bound))[:,None])
            blocks.append(sp.hstack([gcon,sp.csr_matrix((len(turns),len(x)-self.nu))],format="csr"))
        # Spectral price on the two signed Gauss tails in addition to the mean energy.
        cutoff=self.cfg['gauss_cap'];pw=self.cfg['gauss_tail']
        for sign in (-1.,1.):
            select=sign*err>cutoff
            if not np.any(select):continue
            add(err/(r*r)-sign*cutoff/(r*r),dgauss,idx=select,scale=pw*r*r)
            if jac:
                blocks[-1]+=sp.hstack([correction[select]*(pw/self.cfg['gauss']),
                       sp.csr_matrix((int(select.sum()),len(x)-self.nu))],format='csr')
        r1,d1,sd=arc_cost(self.rho,self.cfg,x[:self.nu])
        outv.append(r1*np.sqrt(len(J)))
        if jac:blocks.append(sp.hstack([sp.csr_matrix(d1*np.sqrt(len(J))),
                         sp.csr_matrix((len(r1),len(x)-self.nu))],format="csr"))
        if not hasattr(self,'forward'):
            self.forward=Forward(self,self.cfg['nwave'])
        direct,dworld,over,dover,fy=self.forward.all(x[:self.nu],jac)
        outv.append(over)
        if jac:blocks.append(sp.hstack([sp.csr_matrix(dover),sp.csr_matrix((len(over),len(x)-self.nu))],format='csr'))
        ids=self.forward.ids
        gap=[]
        for slot,(field,wt) in enumerate(zip([X,U,V,A,B,C],self.cfg['six'])):
            delta=field[ids]-direct[slot]
            gap.append(float(length(delta).max()) if len(ids) else None)
            if not len(ids) or not wt:continue
            for q in range(3):
                vec=np.broadcast_to(np.eye(3)[q],(len(ids),3))
                t0=np.zeros(len(X));t0[ids]=delta[:,q]
                add(t0,lambda i:{slot:vec},ids,wt)
                if jac:blocks[-1]-=sp.hstack([sp.csr_matrix(wt*dworld[slot,:,q,:]),sp.csr_matrix((len(ids),len(x)-self.nu))],format='csr')
        marker=None
        if hasattr(self,'pair'):
            ij=self.pair
            left,right=X[ij[0]],X[ij[1],[1,0,2]]
            delta=abs(left)-abs(right)
            distance=length(delta[None,:])[0]
            ddir=delta/max(distance,1.e-11)
            marker=dict(left=left.tolist(),right=right.tolist(),distance=float(distance),samesign=bool(np.min(left*right)>-1e-10))
            wmark=self.cfg["mark_weight"]*np.sqrt(len(X))
            if jac:
                # The two material points can lie in remote columns. Assemble the
                # one joint amplitude row before the spatial solve.
                dv=np.array([ddir*np.sign(left),(-ddir*np.sign(right))[[1,0,2]]])
                add(np.zeros(len(X)),lambda i:{0:dv},ij,1.)
                rows=blocks.pop();outv.pop()
                Jmark=(rows[0]+rows[1])*wmark
                blocks.append(Jmark)
            outv.append(np.array([wmark*(distance-self.cfg['amplitude'])]))
        f=np.hstack(outv)
        if jac:
            M=sp.vstack(blocks,format='csr');M.eliminate_zeros()
            M=sp.hstack([M[:,:self.nu]@sp.csr_matrix(chain),M[:,self.nu:]],format="csr")
            return f,M
        if not detail:return f
        spec=.5*(abs(E+G-2)+np.hypot(E-G,2*F))
        mu=(G*b0-2*F*b1+E*b2)/(2*D)
        dev=np.sqrt(np.maximum(0.,mu*mu-(b0*b2-b1*b1)/D))
        def peak(v):
            i,j=np.unravel_index(v.argmax(),(len(self.y),len(self.a)))
            return [float(v.max()),float(self.y[i]),float(self.a[j])]
        flow_candidates=[]
        for aa in self.cfg['flow_grid']:
            w=dot(N*np.asarray(aa),X-r*N)
            flow_candidates.append((float(w.min()),aa))
        opt=max(flow_candidates,key=lambda a:a[0])
        return dict(wave_jets=gap,wave_focal=fy,seat=sd,full_shoulder=turns.tolist(),first_cubic_control=float(self.rho.positive_kernel[1]@x[:self.nu]),which_K=peak(r*r*abs(K)),gauss=peak(r*r*abs(KK-K)),gauss_rms=float(np.mean((KK-K)**2)**.5*r*r),mark=marker,better_axis=opt,n=len(J),L=float(L),H=float(h),Cx=float(cx),Cy=float(cy),
            pole_focal=float(r*max(abs(cx),abs(cy))/L**2),
            spec=peak(spec),rms=float(np.mean(spec**2)**.5),
            cost=float(np.dot(f,f)/len(J)),area=float(area.min()),radius=float(rad.max()),
            mixed=float(abs(F).max()),flow=float(flow.min()),focal=peak(r*(abs(mu)+dev)),
            smallest=float(np.min(mu-dev)),waist=meta,Cb=Cb,profile=x[4:end].tolist())




    def pick(self,y,a):
        r=int(np.argmin(abs(self.y-y)))
        j,k=[int(np.argmin(abs(self.a-b))) for b in [a,pi/2-a]]
        assert max(abs(self.y[r]-y),abs(self.a[j]-a),abs(self.a[k]+a-pi/2))<1.e-12
        self.pair=np.array([r*len(self.a)+j,r*len(self.a)+k])
    def scan(self,x):
        h,cx,cy=x[:3]
        end=self.rho.end
        Cb,dc,Y,dY,meta=self.arc.curve(x[end:self.nu])
        X=self.C[0]@np.r_[1.,x[3],h,cx,cy]+self.fixed[0]+self.layer.jets([self.ops[0]],x[self.nu:])[0]

        X[:,:2]+=(self.W[0][:,None,None]*Y[0]).reshape(-1,2)
        P=X.reshape(len(self.y),len(self.a),3)
        assert np.max(abs(self.a+self.a[::-1]-pi/2))<1.e-13
        Q=P[:,::-1,:][:,:,[1,0,2]]
        diff=abs(P)-abs(Q)
        D=np.sqrt(np.sum(diff**2,axis=2))
        def best(lo,hi):
            mask=(self.y>=lo)&(self.y<=hi)
            v=D[mask,:len(self.a)//2]
            u,j=np.unravel_index(v.argmax(),v.shape)
            return dict(distance=float(v[u,j]),components=diff[mask][u,j].tolist(),
                        y=float(self.y[mask][u]),angle=float(self.a[j]))
        windows=[(.05,.70),(.70,.85),(.85,.93),(.93,.975),(.975,.998),(.998,1.)]
        return dict(all=best(0.,1.),windows=[best(*z) for z in windows],waist=meta,
             maximum_pair_speed=float(np.max(np.linalg.norm(P-Q,axis=2))))

def solve(obj,x,niter,eta):
    # Shift the sparse spatial block and use a Schur complement for global parameters.
    hist=[];nu=obj.nu
    for step in range(niter):
        f,M=obj.eval(x,jac=True);sq=f@f
        b=dens(M.T@f);G=(M.T@M).tocsc()
        geom=M[:3*len(obj.y)*len(obj.a)]
        diag0=np.asarray(geom.power(2).sum(axis=0)).reshape(-1)+1.e-5*G.diagonal()
        if not step:
            rnd=np.random.default_rng(3211)
            v=rnd.normal(size=len(x))/np.maximum(1,np.sqrt(G.diagonal()))
            h=1e-6
            hi=obj.eval(x+h*v);lo=obj.eval(x-h*v)
            fd=(hi@hi-lo@lo)/(4*h);adj=b@v
            out(finite_difference=fd,adjoint=adj,variables=len(x),nonzeros=M.nnz)
            assert abs(fd-adj)<2e-5*(1+abs(fd)+abs(adj))
        accept=False
        for trial in range(7):
            damp=np.maximum(diag0,1.e-5)
            W=G+sp.diags(eta*damp,format='csc')
            dense=W[:nu,:nu].toarray();cross=W[nu:,:nu].toarray()
            lu=splu(W[nu:,nu:].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.)
            Z=lu.solve(np.column_stack((cross,b[nu:])))
            dg=np.linalg.solve(dense-cross.T@Z[:,:nu],cross.T@Z[:,nu]-b[:nu])
            dx=np.r_[dg,-Z[:,nu]-Z[:,:nu]@dg]
            if not np.isfinite(dx).all():raise ValueError("direction")
            for j in range(10):
                alpha=.5**j;t=x+alpha*dx
                try:q=obj.eval(t)
                except ValueError:continue
                q2=q@q
                if q2<=sq+2.e-4*alpha*(b@dx) and q2<sq:
                    accept=True;break
            if accept:break
            eta*=20.
        if not accept:break
        model=f+alpha*(M@dx)
        ratio=(sq-q2)/max(1e-28,sq-model@model)
        x=t;eta=np.clip(eta*(.4 if ratio>.72 and alpha==1 else .85 if alpha>=.5 and ratio>.36 else 1.35 if alpha>=.125 else 3.2),1e-10,300.)
        hist.append([float(q2),alpha,float(eta)])
        if step in (0,4) or (step+1)%10==0:out(step=step+1,ls=alpha,eta=eta,work=obj.eval(x,detail=True))
    return x,hist

def main():
    compile_wave()
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    old=np.load(cfg['input']);rho=Orbit(cfg)
    rho.seat=seat_matrix(rho,cfg)
    rho.positive_kernel=active_map(rho,cfg)
    a=np.linspace(0,pi/2,1025)
    kn=1+rho.waist.fields(a)[1]@rho.waist.d0
    rows=np.zeros((4096,2));rows[:1025,0]=kn
    layers=[];records=[];saved={}
    for level,(nr,na,_) in enumerate(cfg['grids']):
        b=SavedLayer((old[f'radial{level}'],old[f'angular{level}']),nr,na);layers.append(b)
        assert np.array_equal(b.r,old[f'radial{level}']) and np.array_equal(b.a,old[f'angular{level}'])
        b.coef=old[f'level{level}'][len(rho.start):].copy()
    family=Family(layers)
    x=np.r_[old['level2'][:len(rho.start)],family.coef]
    wy,wa=cfg['mark']
    out(chosen=[wy,wa])

    ry=np.unique(np.r_[samples(b.r,[.15,.48,.84],False),np.concatenate([o.r[1:-1] for o in layers]),[.7848994445693287,.9924962297246982,.8896568455032741,.9718022000169098,.8354097725775517,.9953992246496404,.7977438792590698,.9935652025851462,.8764664993912693,.03285567468687529,.05159647064609589,.6809862154476064,.8239675554259674]])
    aa=np.unique(np.r_[samples(b.a,[.16,.51,.84],True),np.concatenate([o.a[1:-1] for o in layers]),[.1682523838383471,.8458223970993048,.25456727807001994,1.0661312569213568,.3420639569320848,.6736570007340886,.6868326480346361,1.4560837825427235,.7331250725078358,.6682958752807624]])
    ytest=samples(b.r,[.003,.092,.284,.381,.561,.749,.921,.994],False)
    atest=samples(b.a,[.002,.102,.364,.594,.724,.887,.991],True)
    ry=np.unique(np.r_[ry,wy,.3931959373707414,.7410130724236266,1-2./17,.8082222614906631]);aa=np.unique(np.r_[aa,wa,pi/2-wa,.41741713764548,.18196724034349973,.3760115071949121])
    ytest=np.unique(np.r_[ytest,wy]);atest=np.unique(np.r_[atest,wa,pi/2-wa])
    for phase,phasecfg in enumerate(cfg['schedule']):
        cfg.update(phasecfg)
        obj=Grid(cfg,rho,[family],ry,aa)
        obj.pick(wy,wa)
        if not phase:
            for mesh in cfg['start_meshes']:
                cfg['nwave']=mesh
                obj.forward=Forward(obj,mesh)
                try:probe=obj.eval(x,detail=True);break
                except ValueError as e:out(rejected=str(e))
            else:raise ValueError('no stable initial resolution')
            out(initial=probe)
            # Use the best single diagonal flow from the bank, then solve
            # for real positions against this one fixed choice across the disk.
            cfg['flow_axis']=probe['better_axis'][1]
        x,hist=solve(obj,x,cfg['iterations'],cfg['eta'])
        x=tied(x,rho,cfg)[0]
        family.unpack(x[obj.nu:])
        assert np.allclose(family.pack(),x[obj.nu:],rtol=0.,atol=0.)
        train=obj.eval(x,detail=True);del obj
        cfg['nwave']=2048
        test=Grid(cfg,rho,[family],ytest,atest)
        test.pick(wy,wa)
        independent=test.eval(x,detail=True);del test
        cfg['nwave']=phasecfg['nwave']
        oldmark=cfg["interior_mark"]
        markgrid=Grid(cfg,rho,[family],np.array([oldmark[0]]),np.array([oldmark[1],pi/2-oldmark[1]]))
        markgrid.pick(*oldmark)
        independent['previous_interior']=markgrid.eval(x,detail=True)['mark'];del markgrid
        probe=Grid(cfg,rho,[family],np.linspace(.004,1.,241),np.linspace(0,pi/2,257))
        scan=probe.scan(x);del probe
        record=dict(survey=scan,phase=phase,steps=len(hist),axis=cfg["flow_axis"],train=train,independent=independent,seconds=time.monotonic()-start)
        out(**record);records.append(record)
        saved["chosen_mark"]=np.array([wy,wa]);saved[f'steps{phase}']=np.asarray(hist)
        for j,g in enumerate(layers):
            saved.update({f'level{j}':np.r_[x[:len(rho.start)],g.coef],f'radial{j}':g.r,f'angular{j}':g.a})

        path=dest/f"recomputed-full-wave-{phase}.npz"
        np.savez_compressed(path,**saved)
        print("RECLOSED_ARRAY",hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
        (dest/'full-joint.json').write_text(json.dumps(dict(records=records,settings=cfg),indent=2))
if __name__=='__main__':main()
