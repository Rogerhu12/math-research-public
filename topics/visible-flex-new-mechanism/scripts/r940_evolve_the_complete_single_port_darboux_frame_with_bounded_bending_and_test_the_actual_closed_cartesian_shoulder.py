"""Bound a complete moving Darboux frame, close both true hard collars, and solve all-angle spatial geometry."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from metric_jacobian import CommonMetricResidual
from geometry_jacobian import CompleteGeometryResidual
import seed
import parent

A,B=parent.A,parent.B
H,h=parent.H,seed.h
L=8.30
NU=6
NR=9
RADIAL=np.linspace(0.,1.,NR-2)
KNOTS=np.r_[np.zeros(4),RADIAL[1:-1],np.ones(4)]
SPLINE=BSpline(KNOTS,np.eye(NR),3)
E1=np.array([1.,0.,0.])
EZ=np.array([0.,0.,1.])
EYE=np.eye(3)
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def order(x):return np.max(np.abs(x),axis=tuple(range(x.ndim-1)))

def gate(s):
    z=np.clip((s-.025)/.12,0,1)
    zz=np.clip((.975-s)/.12,0,1)
    return z**3*(10-15*z+6*z*z)*zz**3*(10-15*zz+6*zz*zz)
def radial(s):
    return SPLINE(s)*gate(s)[:,None]
def angular(u):
    k=np.arange(1,NU+1)
    return np.c_[np.ones(len(u)),np.cos(u[:,None]*k),np.sin(u[:,None]*k)]
def theta_matrix(n,order):
    k=np.fft.fftfreq(n,1/n)
    return np.fft.ifft((1j*k[:,None])**order*np.fft.fft(np.eye(n),axis=0),axis=0).real
def angular_derivative(D,field):
    return np.einsum("ij,sjc->sic",D,field,optimize=True)
def rotation_frame(u,twist):
    c,s=np.cos(u),np.sin(u)
    d=np.stack([seed.cosine*c,s,-seed.sine*c],-1)
    du=np.stack([-seed.cosine*s,c,seed.sine*s],-1)
    n=np.broadcast_to([seed.sine,0.,seed.cosine],d.shape)
    v=np.stack([np.cos(u+twist),np.sin(u+twist),0*u],-1)
    vu=np.stack([-np.sin(u+twist),np.cos(u+twist),0*u],-1)
    X=H*EZ+A*d;Q=h*EZ+B*v
    G=np.broadcast_to(np.eye(4),(len(u),4,4)).copy()
    G[:,:3,0]=d;G[:,:3,1]=du;G[:,:3,2]=n;G[:,:3,3]=X
    R=np.stack([v,vu,np.broadcast_to(EZ,d.shape)],-1)
    return G,Q,R
def skew(w):
    a=np.zeros(w.shape[:-1]+(3,3),dtype=w.dtype)
    a[...,0,1]=-w[...,2];a[...,1,0]=w[...,2]
    a[...,0,2]=w[...,1];a[...,2,0]=-w[...,1]
    a[...,1,2]=-w[...,0];a[...,2,1]=w[...,0]
    return a
def series(q,offset):
    # Polynomial in q. On an interval of length <=.35 and |omega|<=1, the next term is below 1e-19.
    import math
    co=np.array([(-1.)**i/math.factorial(2*i+offset) for i in range(7)])
    return np.polynomial.polynomial.polyval(q,co),np.polynomial.polynomial.polyval(q,co[1:]*np.arange(1,len(co)))
def increment(z,ds):
    a,b=z[...,0],z[...,1]
    w=np.stack([b,-a,0*a],-1);O=skew(w);O2=O@O
    q=(a*a+b*b)*ds*ds
    c1,d1=series(q,1);c2,d2=series(q,2);c3,d3=series(q,3)
    def sc(s):return s[...,None,None]
    rot=EYE+ds*sc(c1)*O+ds**2*sc(c2)*O2
    tr=ds*(EYE+ds*sc(c2)*O+ds**2*sc(c3)*O2)[...,0]
    E=np.zeros(z.shape[:-1]+(4,4));E[...,:3,:3]=rot;E[...,:3,3]=tr;E[...,3,3]=1
    der=[]
    for j,unit in enumerate([[0.,-1.,0.],[1.,0.,0.]]):
        dO=skew(np.array(unit));dO2=O@dO+dO@O;dq=2*ds**2*z[...,j]
        R=ds*(sc(d1*dq)*O+sc(c1)*dO)+ds*ds*(sc(d2*dq)*O2+sc(c2)*dO2)
        t=ds**2*(sc(d2*dq)*O+sc(c2)*dO+ds*(sc(d3*dq)*O2+sc(c3)*dO2))[...,0]
        de=np.zeros_like(E);de[...,:3,:3]=R;de[...,:3,3]=t;der.append(de)
    return E,der

def controls(v):
    d=np.sqrt(1+dot(v,v))
    y=v/d[...,None]
    return y,(np.eye(2)-y[...,None]*y[...,None,:])/d[...,None,None]

def restore():
    data=Path('unit.zip').read_bytes()
    assert len(data)==7574474 and hashlib.sha256(data).hexdigest()=='0484e6749d9dc366c226cd2d5f8ca972aac472c8b157f9043d8378c36f3a953c'
    with zipfile.ZipFile(io.BytesIO(data)) as arc:
        member=next(m for m in arc.namelist() if m.endswith('unit-speed-whole-port-and-hard-edges-2.npz'))
        f=np.load(io.BytesIO(arc.read(member)))
        W,u,s=f['six'],f['u'],f['s'];twist=f['controls'][1]
    T,U=W[...,1,:],W[...,2,:]
    N=np.cross(T,U);N/=norm(N)[...,None]
    n=dot(W[...,3,:],N)
    m=dot(W[...,4,:],N)/np.maximum(norm(U),.4)
    cm=np.stack([n,m],-1)
    cap=np.maximum(1,norm(cm)/.80)
    cm=cm/cap[...,None]
    v=cm/np.sqrt(1-dot(cm,cm))[...,None]
    rr=radial(s/s[-1]);uu=angular(u)
    co=np.einsum('si,ijc,kj->skc',np.linalg.pinv(rr),v,np.linalg.pinv(uu),optimize=True)
    return np.r_[co.ravel(),twist]

class Layout:
    def __init__(self,nr,nu,offset,phases,hardnu,hardv):
        self.u=(np.arange(nu)+offset)*2*np.pi/nu
        self.s=np.linspace(0.,L,nr);self.x=self.s/L
        self.ds=L/(nr-1)
        self.r0=radial(self.x);self.r1=radial((self.x[:-1]+self.x[1:])/2)
        self.uu=angular(self.u);self.D=theta_matrix(nu,1);self.D2=theta_matrix(nu,2)
        self.b=np.broadcast_to(A+(B-A)*self.x[:,None],(nr,nu))
        self.phases=phases;self.hards=[parent.hard_sites(hardnu,hardv,t) for t in phases]
        self.J,self.J1,self.J2=seed.transition(self.s,.12*L,.90*L)
        self.Psi=(self.s-L)*self.J
        self.Psi1=self.J+(self.s-L)*self.J1
        self.Psi2=2*self.J1+(self.s-L)*self.J2
        self.w=np.ones(nr);self.w[[0,-1]]=.5;self.w/=self.w.sum()
    def field(self,x):
        co=x[:-1].reshape(NR,2*NU+1,2);G0,Q,R=rotation_frame(self.u,x[-1])
        v0=np.einsum('ij,jkc,lk->ilc',self.r0,co,self.uu,optimize=True)
        v1=np.einsum('ij,jkc,lk->ilc',self.r1,co,self.uu,optimize=True)
        q0,p0=controls(v0);q1,p1=controls(v1)
        E,de=increment(q1,self.ds)
        G=np.empty((len(self.s),len(self.u),4,4));G[0]=G0
        for i in range(len(E)):G[i+1]=G[i]@E[i]
        X=G[...,:3,3];T=G[...,:3,0];N=G[...,:3,2]
        S=q0[...,0,None]*N
        dP=Q-X[-1];dT=R[...,0]-T[-1]
        def lift(y,k1,k2):return y+k1[:,None,None]*dP+k2[:,None,None]*dT
        Xc=lift(X,self.J,self.Psi);Tc=lift(T,self.J1,self.Psi1);Sc=lift(S,self.J2,self.Psi2)
        W=np.stack([Xc,Tc,angular_derivative(self.D,Xc),Sc,angular_derivative(self.D,Tc),angular_derivative(self.D2,Xc)],axis=-2)
        return W,(G,Q,R,E,de,q0,p0,q1,p1,dP,dT)
    def objective(self,x,weights,detail=False):
        wf,wpose,wm,wg=weights
        W,state=self.field(x)
        G,Q,R,E,de,q0,p0,q1,p1,dP,dT=state
        X,U=G[...,:3,3],G[...,:3,1]
        lG=np.zeros_like(G)
        # Raw Fermi compatibility. P(s) is eliminated from this residual by its true angular least squares fit.
        Xu=angular_derivative(self.D,X);P=dot(Xu,U).mean(axis=1)
        err=Xu-P[:,None,None]*U
        w=wf*self.w[:,None]/(len(self.u)*self.b**2)
        cost=.5*np.sum(w*dot(err,err));load=w[...,None]*err
        # U is unit by the spatial Darboux integration. Its on-manifold directional derivative has U dot dU=0.
        lG[...,:3,3]+=angular_derivative(self.D.T,load)
        lG[...,:3,1]-=P[:,None,None]*load
        nr0=len(self.u)
        DR=G[-1,:,:3,:3]-R
        cost+=.5*wpose*(np.sum(dP*dP)+.7*np.sum(DR**2))/nr0
        lG[-1,:,:3,3]-=wpose*dP/nr0
        lG[-1,:,:3,:3]+=.7*wpose*DR/nr0
        lr=-.7*wpose*DR/nr0
        lQ=wpose*dP/nr0
        metric=CommonMetricResidual(W,average_axis=1,weights=self.w)
        l=wm*metric.gradient();cost+=wm*metric.value()
        geoms=[]
        for j,(hx,hn) in enumerate(self.hards):
            geom=CompleteGeometryResidual(W,self.b,hx,hn,radius=1.,diameter_limit=10. if j==0 else None,outward_sign=1,
                    weights=dict(focal=1.5,pencil=.04,rank=.12,ordinary=4.,opposite=6.,diameter=4.))
            f=wg/len(self.hards)
            cost+=f*geom.value();l+=f*geom.vjp(geom.residual())[0];geoms.append(geom.records)
        lX=l[...,0,:]+angular_derivative(self.D.T,l[...,2,:])+angular_derivative(self.D2.T,l[...,5,:])
        lT=l[...,1,:]+angular_derivative(self.D.T,l[...,4,:])
        lS=l[...,3,:]
        def comb(x0,x1,x2):return np.einsum('i,ijc->jc',x0,lX)+np.einsum('i,ijc->jc',x1,lT)+np.einsum('i,ijc->jc',x2,lS)
        lp=comb(self.J,self.J1,self.J2);lt=comb(self.Psi,self.Psi1,self.Psi2)
        lG[...,:3,3]+=lX;lG[...,:3,0]+=lT
        lG[-1,:,:3,3]-=lp;lG[-1,:,:3,0]-=lt
        lQ+=lp;lr[...,0]+=lt
        lG[...,:3,2]+=q0[...,0,None]*lS
        lq0=np.zeros_like(q0);lq0[...,0]=dot(lS,G[...,:3,2])
        lq1=np.zeros_like(q1)
        for i in range(len(E)-1,-1,-1):
            # Frobenius derivative of the ordered full SE(3) product.
            le=np.swapaxes(G[i],-1,-2)@lG[i+1]
            for j in range(2):lq1[i,:,j]=np.sum(le*de[j][i],axis=(-1,-2))
            lG[i]+=lG[i+1]@np.swapaxes(E[i],-1,-2)
        def back(rr,pp,qq):
            lv=np.einsum('...ij,...i->...j',pp,qq)
            return np.einsum('ij,ilc,lk->jkc',rr,lv,self.uu,optimize=True)
        grad=back(self.r0,p0,lq0)+back(self.r1,p1,lq1)
        da=np.sum(lQ*B*R[...,1])+np.sum(lr[...,0]*R[...,1]-lr[...,1]*R[...,0])
        reg=.0006
        cost+=.5*reg*dot(x[:-1],x[:-1]);grad+=reg*x[:-1].reshape(grad.shape)
        if not detail:return float(cost),np.r_[grad.ravel(),da]
        eig=np.linalg.eigvalsh(metric.B)
        GG,NN,KK,JJ=seed.geometry(W)
        vel=norm(W[...,1,:])
        def gm(k):return max(float(a[k]) for a in geoms if k in a and a[k] is not None)
        return dict(cost=float(cost),Gram=float(abs(eig).max()),Gram_rms=float(np.mean(eig**2)**.5),k_actual=float(abs(KK).max()),
             rod_raw=float(abs(q0[...,0]).max()),turn_pair=float(norm(q0).max()),fermi=float((norm(err)/self.b).max()),raw_P=[float(P.min()),float(P.max())],
             preclosure_world=float(norm(dP).max()),preclosure_frame=float(np.linalg.norm(DR,axis=(-1,-2)).max()),twist=float(x[-1]),
             actual_lengths=[float(np.trapezoid(vel,self.s,axis=0).min()),float(np.trapezoid(vel,self.s,axis=0).max())],
             actual_min_rank=float(np.linalg.eigvalsh(GG)[...,0].min()),ordinary=max(gm('ordinary_-1'),gm('ordinary_1')),
             opposite=max(gm('opposite_-1'),gm('opposite_1')),point_D=float(geoms[0]['point_D']),inside_D=float(geoms[0]['inside_ball_D']))

def main(out):
    out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter()
    x=restore()
    train=Layout(36,47,.19,[0.,1.05,seed.end],32,8)
    held=Layout(91,121,.37,[0.,.49,1.56,2.42,seed.end],47,10)
    rng=np.random.default_rng(615421)
    x+=.00032*rng.normal(size=len(x))
    weights=(1.5,2.5,1.0,.20)
    z=x+.001*rng.normal(size=len(x));d=rng.normal(size=len(x));d/=norm(d)
    val,g=train.objective(z,weights);slope=g@d
    probe=[]
    for eps in [1e-5,2e-6,3e-7]:
        fd=(train.objective(z+eps*d,weights)[0]-train.objective(z-eps*d,weights)[0])/(2*eps)
        probe.append([eps,float(fd),float(slope),float(abs(fd-slope)/max(1,abs(fd),abs(slope)))])
    assert min(q[-1] for q in probe)<.0003,probe
    records=[]
    def save_result(stage,weights,nit,nfev):
        r=held.objective(x,weights,True);t=train.objective(x,weights,True);records.append(dict(stage=stage,iterations=nit,evaluations=nfev,train=t,held=r))
        W,st=held.field(x);raw=st[0]
        np.savez_compressed(out/('full-physical-darboux-world-%d.npz'%stage),controls=x,s=held.s,u=held.u,six=W,edge_six=W[[0,-1]],
            raw_pose=raw,raw_curvature_twist=st[5],raw_target_position=st[1],raw_target_frame=st[2],final_clock=seed.end)
        print('REAL_DARBOUX_FULL_PHYSICAL_STEP',stage,json.dumps(r),flush=True)
    save_result(0,weights,0,0)
    for i,(weights,nit) in enumerate([((1.5,2.5,1.,.20),90),((2.,4.,2.,.7),110),((2.,4.,1.4,2.),90)],1):
        ans=minimize(lambda z:train.objective(z,weights),x,jac=True,method='L-BFGS-B',options=dict(maxiter=nit,maxls=26,maxcor=24,ftol=5e-14,gtol=1e-7))
        x=ans.x;save_result(i,weights,ans.nit,ans.nfev)
    value=dict(seconds=time.perf_counter()-tic,fd=probe,records=records,independent_layout=[91,121],controls=len(x),
               physical_guide='bounded raw axial Darboux controls, complete closed Cartesian two-jet lift, physical residuals measured on lifted surface')
    (out/'summary.json').write_text(json.dumps(value,indent=2)+'\n')
    print('FULL_CONTROLLED_DARBOUX_RETURN',json.dumps(value))
if __name__=='__main__':main(Path(sys.argv[1]))
