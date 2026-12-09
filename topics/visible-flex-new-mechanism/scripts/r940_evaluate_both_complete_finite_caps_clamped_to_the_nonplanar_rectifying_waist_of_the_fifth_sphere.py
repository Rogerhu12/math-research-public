"""Evaluate finite two-cap worlds with the exact spectrally prescribed space waist, and compare every full Gram to the same fifth-state material."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial import chebyshev as ch
from r940_solve_the_complete_two_cap_linearized_three_Gram_problem_with_nonplanar_material_waist_loads_on_the_actual_fifth_sphere import World,Bank,HALF,herm,xy

def dot(x,y):
    return np.einsum('...i,...i->...',x,y)
def col(x):
    return x[...,None]
def graph(w,u,k,t,load):
    wave=np.exp(1j*np.outer(u,[2,2,4,4,6,6]))*np.array([1,-1j,1,-1j,1,-1j])
    h=((wave*(1j*np.array([2,2,4,4,6,6]))**k).real)@load
    return np.column_stack((xy(w.curve(u,k)),t*h))

def primitive(v):
    n=len(v);two=2*np.pi
    freq=np.fft.fftfreq(n,1/n)
    a=np.fft.fft(v);keep=freq!=0
    a[keep]/=1j*freq[keep];a[~keep]=0.
    y=np.fft.ifft(a).real;y-=y[0]
    sp=CubicSpline(np.linspace(0,two,n+1),np.r_[y,0.],bc_type='periodic')
    return lambda t:v.mean()*t+sp(t%two), v.mean()*two

def seam(w,theta,t,load,ng):
    grid=2*np.pi*np.arange(ng)/ng
    S0,per=primitive(abs(w.curve(grid,1)))
    St,raw=primitive(np.linalg.norm(graph(w,grid,1,t,load),axis=1))
    scale=per/raw
    def actual(u):
        X,V,A,J,K,Q=[scale*graph(w,u,k,t,load) for k in range(6)]
        l=np.linalg.norm(V,axis=1);C=np.cross(V,A);C1=np.cross(V,J);C2=np.cross(A,J)+np.cross(V,K);D=np.linalg.norm(C,axis=1)
        p=dot(V,A)/l**2;p1=(dot(A,A)+dot(V,J))/l**2-2*p*p
        q=dot(C,C1)/D**2;q1=(dot(C1,C1)+dot(C,C2))/D**2-2*q*q
        H=dot(C,J);H1=dot(C,K);H2=dot(C1,K)+dot(C,Q)
        beta=3*(p-q);b1=3*(p1-q1);rat=-(l/D)**3
        a=rat*H;au=rat*(H1+beta*H);auu=rat*(H2+2*beta*H1+(beta**2+b1)*H)
        av=au/l;auv=(auu-p*au)/l**2
        k=D/l**3;ks=k*(q-3*p)/l;T=V/col(l);e=C/col(D);N=np.cross(e,T)
        return X,l,a,av,auv,k,ks,T,e,N
    u=theta.copy();target=S0(theta)
    for _ in range(12):
        _,l,a,ds,*_=actual(u);J=1-HALF*ds
        if np.min(J)<=0:raise ValueError('waist chart folds')
        delta=(scale*St(u)-HALF*a-target)/(l*J)
        u-=delta
        if max(abs(delta))<3e-15:break
    X,l,a,ds,dss,k,ks,T,e,N=actual(u)
    J=1-HALF*ds;g0=w.curve(theta,0);v0=w.curve(theta,1);l0=abs(v0);m2=2*w.m0
    zer=np.array([0.,0.,1.])
    B0=X+HALF*(e-col(a)*T)-np.column_stack((xy(g0),np.full(len(g0),HALF)))
    B1=m2*(e-zer);f=a*a*k/J;B2=m2**2*col(f)*N
    C0=col(l0)*T-np.column_stack((xy(v0),np.zeros(len(g0))))
    C1=m2*col(a*k*l0/J)*N
    fs=(2*a*ds*k+a*a*ks)/J+a*a*k*HALF*dss/J**2
    Ns=-col(k)*T-col(a*k)*e;C2=m2**2*col(l0/J)*(col(fs)*N+col(f)*Ns)
    # The minimum covers these sampled material points; stringent all-parameter proof is separate.
    dense=actual(grid);dense_ds=dense[3]
    return (B0,B1,B2),(C0,C1,C2),dict(scale=float(scale),strip_minimum_95_grid=float(1-HALF*max(abs(dense_ds))),seam_equation_error=float(max(abs(scale*St(u)-HALF*a-target))),max_curvature=float(max(dense[5])))

def positions(w,y,theta):
    s=1-y**4;r=np.sqrt(s)
    A=herm(w.H,y)@np.exp(1j*np.outer(w.k,theta))+np.exp(1j*theta)
    z=herm(w.Z,y);Z=z[:,:1]+s[:,None]*(z[:,1:]@np.cos(np.outer(w.vertical_k,theta)))
    n=len(w.mcoef);anti=ch.chebint(w.mcoef.T,axis=0)
    primitive0=ch.chebval(-1,anti);integrals=(ch.chebval(1,anti)-primitive0)/(2*n)
    j=np.minimum((y*n).astype(int),n-1);t=2*(y*n-j)-1
    partial=(ch.chebval(t,anti[:,j],tensor=False)-primitive0[j])/(2*n)
    hz=HALF+2*(np.r_[0.,np.cumsum(integrals)][j]+partial)
    return np.concatenate((xy(r[:,None]*A),(hz[:,None]+y[:,None]**7*Z)[...,None]),axis=-1)

def fields(bank,coef,ys,th,r,d):
    rad=bank.rad(ys)[:,3:];dy=bank.rad(ys,1)[:,3:]
    mode=bank.mode;k=bank.q
    wave=np.exp(1j*np.outer(th,mode))*np.where(bank.cs,-1j,1)
    co=coef.reshape(bank.nrad,len(mode));ac=rad@co;dc=dy@co
    rp=r[:,None]**np.maximum(0,k-1)
    amp=ac*r[:,None]**k
    ay=(-2*ys[:,None]**3*k*rp*ac+r[:,None]**(k+1)*dc)/(2*np.sqrt(d)[:,None])
    au=ac*rp*np.where(mode==0,0,1)
    def collect(arr,b):
        return np.stack([arr[:,bank.ax==ax]@b[:,bank.ax==ax].T for ax in range(3)],axis=-1)
    return collect(amp,wave.real),collect(ay,wave.real),collect(au,(1j*mode*wave).real)

def spec(p,q):
    a=dot(p,p)-1;c=dot(q,q)-1;b=dot(p,q)
    return abs(.5*(a+c))+np.hypot(.5*(a-c),b),np.stack((a,b,c),axis=-1)

def prepare(w,bank,coef,ys,th):
    p,q,r,d=w.tangent(ys,th);x=positions(w,ys,th)
    vf,vy,vt=fields(bank,coef,ys,th,r,d)
    return p,q,r,d,x,vf,vy,vt

def one(w,prep,y,th,t,load,ng):
    p,q,r,d,x,vf,vy,vt=prep
    Bs,Cs,s=seam(w,th,t,load,ng);a,b,c=Bs;da,db,dc=Cs
    yy=y[:,None,None];chi=(1-yy**3)**3;cy=-9*yy**2*(1-yy**3)**2
    f=a+yy*b+.5*yy**2*c;df=da+yy*db+.5*yy**2*dc
    P=p+t*vy+col(col(r/(2*np.sqrt(d))))*(cy*f+chi*(b+yy*c))
    coeff=np.divide(chi[:,0,0],r,out=np.zeros_like(r),where=r>0)
    Q=q+t*vt+col(col(coeff))*df
    X=x+t*vf+chi*f
    peak,g=spec(P,Q);ij=np.unravel_index(np.argmax(peak),peak.shape)
    s.update(peak=float(peak[ij]),where=[float(y[ij[0]]),float(th[ij[1]])],rms=float(np.sqrt(np.mean(g[...,0]**2+2*g[...,1]**2+g[...,2]**2))),component_peaks=np.max(abs(g),axis=(0,1)).tolist())
    return s,X,g

def landmarks(x,u,v):
    from scipy.spatial.distance import pdist
    pick=np.unique(np.r_[0,np.linspace(1,x.shape[0]-1,14).astype(int)])
    angles=np.linspace(0,x.shape[1]-1,39).astype(int)
    def take(x):return x[pick[:,None],angles[None,:]].reshape(-1,3)
    X=np.r_[take(x),take(x)*[1,1,-1]]
    Y=np.r_[take(u),take(v)*[1,1,-1]]
    ds=abs(pdist(X)-pdist(Y));return float(.5*ds.max())
def run(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');response,=root.rglob('waist-response-41-19.npz')
    w=World(world);h=np.load(response);bank=Bank(w,int(h['ns']),int(h['mm']));load=h['load'];coef=h['coefficients']@load
    rows=[]
    for nr,na,ng in ((127,173,1024),(273,337,2048)):
        y=np.r_[0.,(np.arange(nr)+.383)/nr,1-1e-9,1.];th=(np.arange(na)+.263)*2*np.pi/na
        prep=prepare(w,bank,coef,y,th);base,x,g0=one(w,prep,y,th,0,load,ng)
        for t in (1e-6,3e-6,1e-5,3e-5,.0001,.001,.005,.015,.04,.08,.12,.20):
            try:
                a,u,ga=one(w,prep,y,th,t,load,ng);b,v,gb=one(w,prep,y,th,-t,load,ng)
                G=(ga-gb)/(2*t);pn=abs(.5*(G[...,0]+G[...,2]))+np.hypot(.5*(G[...,0]-G[...,2]),G[...,1])
                row=dict(nr=nr,na=na,ng=ng,t=t,both_caps_peak=max(a['peak'],b['peak']),base=base,upper=a,reflected_lower=b,central_linear_peak=float(pn.max()),two_point_material_lower=landmarks(x,u,v),h=load.tolist())
            except ValueError as err:row=dict(nr=nr,na=na,ng=ng,t=t,failure=str(err))
            rows.append(row);print('FINITE CLOSED WAIST',json.dumps(row,separators=(',',':')),flush=True)
    (out/'true-finite-waist-and-both-clamped-caps.json').write_text(json.dumps(rows,separators=(',',':'),allow_nan=False))
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
