"""Fit the entire high single-port shoulder in actual 3D, with an arbitrary radial metric."""
import json
import os
from pathlib import Path
import sys
import time
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize, brentq
from scipy.special import roots_legendre
from metric_jacobian import CommonMetricResidual
from geometry_jacobian import CompleteGeometryResidual
import seed

A,B=seed.a,seed.b
H=seed.h+seed.z
# This is a conservative REQUIRED length from the real hard high lip and its two prescribed tangents.
MIN_LENGTH=8.
SPEC=(.035,.86,.14,.965,1,0.)
QUAD,WEIGHT=roots_legendre(48)
QUAD=(QUAD+1)/2
WEIGHT=WEIGHT/2

def positive_core(t):
    if t<=0:
        return 0.,0.
    v=(3.91/3.87)**2-1
    q=t*QUAD
    e=np.exp(-1/(v*q))
    return t*t*np.sum(WEIGHT*(1-QUAD)*e),t*np.sum(WEIGHT*e)/v
NORM=positive_core(1.)[0]

def hard_sites(nu,nv,rotation):
    az=np.arange(nu)*2*np.pi/nu
    cc,ss=np.cos(az),np.sin(az)
    sites=[]
    normals=[]
    def add(X,N):
        sites.append(np.asarray(X).reshape(-1,3))
        normals.append(np.broadcast_to(N,np.shape(X)).reshape(-1,3).copy())
    # The upper disk stays fixed in the frame where the free image is Y itself.
    for rad in np.linspace(0,A,6):
        add(np.stack([rad*seed.cosine*cc,rad*ss,H-rad*seed.sine*cc],-1),[seed.sine,0.,seed.cosine])
    top=1/np.sqrt((cc/3.87)**2+(ss/3.73)**2)
    first=len(sites)
    for sgn in (-1,1):
        for t in np.linspace(0,1,6):
            rad=top*t if sgn<0 else B+(top-B)*t
            add(np.stack([rad*cc,rad*ss,np.full(nu,sgn*seed.h)],-1),[0.,0.,sgn])
    # Actual curved core normals at prescribed physical polar angles. Antipodal halves share axial function.
    for j in range(1,nv):
        polar=np.pi*j/nv
        ca,sa=np.cos(polar),np.sin(polar)
        cabs=abs(ca)
        for cp,sp in zip(cc,ss):
            nxy=np.hypot(cp/3.87,sp/3.73)
            def slope(t):
                F,Fp=positive_core(t)
                v=1+t*((3.91/3.87)**2-1)
                return cabs*.01*Fp/NORM*np.sqrt(v)*nxy-sa*np.sqrt(max(0.,1-F/NORM))
            t=1. if cabs<1e-12 else brentq(slope,0.,1.,xtol=2e-15)
            F,Fp=positive_core(t)
            v=1+t*((3.91/3.87)**2-1)
            dz=np.sign(ca)*.01*np.sqrt(max(0.,1-F/NORM))
            n=np.array([sa*cp/(3.87*nxy),sa*sp/(3.73*nxy),ca])
            x=np.array([3.87*np.sqrt(v)*cp,3.73*np.sqrt(v)*sp,dz])+1.005*n
            add(x,n)
    cs,sn=np.cos(rotation),np.sin(rotation)
    rot=np.array([[cs,sn,0],[-sn,cs,0],[0,0,1.]])
    # Move only the stationary base into the rotating frame.
    for i in range(first,len(sites)):
        sites[i]=sites[i]@rot.T
        normals[i]=normals[i]@rot.T
    return np.concatenate(sites),np.concatenate(normals)

class Tensor:
    def __init__(self,r,u):
        lo=A+.025*(B-A);hi=B-.025*(B-A)
        knots=np.r_[[lo]*6,np.linspace(lo,hi,12)[1:-1],[hi]*6]
        spline=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)
        # The first/last three coefficients vanish; extension beyond the two openings has a genuine zero 2-jet.
        self.R=[np.nan_to_num(spline(r,nu=i)[:,3:-3]) for i in range(3)]
        self.U=[]
        k=np.arange(1,7)
        for d in range(3):
            arg=u[:,None]*k+d*np.pi/2
            self.U.append(np.c_[np.full(len(u),float(d==0)),np.cos(arg)*k**d,np.sin(arg)*k**d])
        self.scale=1/(1+np.r_[0,k,k]**2/18)
        self.shape=(self.R[0].shape[1],self.U[0].shape[1],3)
        self.order=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    def forward(self,co):
        co=co.reshape(self.shape)*self.scale[None,:,None]
        vals=[np.einsum("ij,jkc,lk->ilc",self.R[m],co,self.U[n],optimize=True) for m,n in self.order]
        return np.stack(vals,-2)
    def transpose(self,l):
        grad=np.zeros(self.shape)
        for j,(m,n) in enumerate(self.order):
            grad+=np.einsum("ij,ilc,lk->jkc",self.R[m],l[...,j,:],self.U[n],optimize=True)
        return (grad*self.scale[None,:,None]).ravel()

class Layout:
    def __init__(self,nr,nu,phase,hard_n,hard_v,angles):
        q=np.linspace(0,1,nr)
        # Interior alternation changes all held radial points while keeping both real hard interfaces.
        q[1:-1]+=phase*np.sin(np.arange(1,nr-1)*1.618)/nr
        self.r=A+(B-A)*q
        self.u=2*np.pi*(np.arange(nu)+phase)/nu
        self.base=seed.field(self.r[:,None],self.u[None,:],SPEC)
        self.T=Tensor(self.r,self.u)
        self.guide=np.broadcast_to(self.r[:,None],(nr,nu))
        self.w=np.zeros(nr);dr=np.diff(self.r)
        self.w[:-1]+=dr/2;self.w[1:]+=dr/2
        self.hard=[hard_sites(hard_n,hard_v,t) for t in angles]
        self.angles=angles
    def objective(self,co,weights,details=False):
        W=self.base+self.T.forward(co)
        metric=CommonMetricResidual(W,average_axis=1,weights=self.w)
        wm,wg,wl,wq=weights
        l=wm*metric.gradient()
        cost=wm*metric.value()
        geom=[]
        for i,(hx,hn) in enumerate(self.hard):
            p=CompleteGeometryResidual(W,self.guide,hx,hn,radius=1.,diameter_limit=10. if i==0 else None,
                     outward_sign=1,weights=dict(focal=1.75,pencil=.10,rank=.06,ordinary=5.,opposite=7.,diameter=5.))
            fac=wg/len(self.hard)
            ll,_,_=p.vjp(p.residual());l+=fac*ll;cost+=fac*p.value()
            geom.append(p.diagnostics())
        Y,U=W[...,1,:],W[...,2,:]
        G=metric.M
        m=G[:,0,1]/G[:,1,1]
        v=np.sqrt(G[:,0,0]-G[:,0,1]*m); total=self.w@v
        d=min(0.,total-MIN_LENGTH)
        cost+=.5*wl*d*d
        f=wl*d*self.w[:,None,None]/(v[:,None,None]*len(self.u))*(Y-m[:,None,None]*U)
        l[...,1,:]+=f;l[...,2,:]-=m[:,None,None]*f
        # Each fixed-angle material path is another true path across both boundaries.
        speed=np.linalg.norm(Y,axis=-1)
        lengths=self.w@speed
        deficit=np.minimum(0.,lengths-MIN_LENGTH)
        cost+=.5*wq*np.mean(deficit**2)
        l[...,1,:]+=wq*(self.w[:,None]*deficit[None,:]/(speed*len(self.u)))[...,None]*Y
        grad=self.T.transpose(l)
        if details:
            eig=np.linalg.eigvalsh(metric.B)
            return dict(cost=float(cost),metric_peak=float(abs(eig).max()),metric_rms=float(np.mean(eig**2)**.5),
                length_mean=float(total),lengths=[float(lengths.min()),float(lengths.max())],max_abs_k=geom[0]["max_abs_k"],
                finite_ordinary=max(max(g["ordinary_-1"],g["ordinary_1"]) for g in geom),
                finite_opposite=max(max(g["opposite_-1"],g["opposite_1"]) for g in geom),
                point_D=geom[0]["point_D"],inside_required_D=geom[0]["inside_ball_D"],min_area=float(geom[0]["minimum_area"]))
        return float(cost),grad
    def save(self,p,co):
        W=self.base+self.T.forward(co);G,N,K,J=seed.geometry(W)
        np.savez_compressed(p,r=self.r,u=self.u,six=W,G=G,N=N,K=K,area=J,mean_G=G.mean(1),coeff=co,spec=np.array(SPEC),
            edge_six=W[[0,-1]],source_height=seed.z,deformation="Y(r,u) plus a full spline-Fourier XYZ field applied before R_phase and material angular shift")

def main(out):
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    train=Layout(34,48,0.,32,8,[0.,.9,seed.end])
    held=Layout(69,109,.34,49,10,[0.,.47,1.51,2.34,seed.end])
    co=np.zeros(np.prod(train.T.shape));weights=(2.,1.,.4,.2)
    rng=np.random.default_rng(61407)
    d=rng.normal(size=len(co));d/=np.linalg.norm(d)
    # Test a true coefficient derivative away from exactly tied hinge branches.
    probe=co+.0007*rng.normal(size=len(co))
    eps=2e-7
    val,grad=train.objective(probe,weights)
    fd=(train.objective(probe+eps*d,weights)[0]-train.objective(probe-eps*d,weights)[0])/(2*eps)
    diff=abs(fd-grad@d)/max(1.,abs(fd),abs(grad@d))
    assert diff<2e-4,(diff,fd,grad@d)
    hist=[dict(stage="source",train=train.objective(co,weights,True),held=held.objective(co,weights,True))]
    for j,(weight,nit) in enumerate([((2.,1.,.4,.2),80),((2.,1.5,.65,.35),100)]):
        ans=minimize(lambda p:train.objective(p,weight),co,jac=True,method="L-BFGS-B",options=dict(maxiter=nit,maxls=25,maxcor=24,ftol=3e-13,gtol=2e-7))
        co=ans.x
        item=dict(stage=j,iterations=ans.nit,evaluations=ans.nfev,message=str(ans.message),weights=weight,
                  train=train.objective(co,weight,True),held=held.objective(co,weight,True))
        hist.append(item)
        held.save(out/("single-static-annulus-held-stage-%d.npz"%j),co)
        print("TRUE_SINGLE_PORT_VARIATIONAL_STEP",json.dumps(item),flush=True)
    np.savez_compressed(out/"complete-movable-single-shoulder-coefficients.npz",coef=co,shape=train.T.shape,spec=SPEC,
                       terminal=seed.end,source_height=seed.z,retained_radius=[A,B])
    result=dict(seconds=time.perf_counter()-start,fd_relative=diff,coefficients=len(co),history=hist,common_metric="current angular mean on each trial, domain fixed")
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ACTUAL_STATIC_RING_FULL_RETURN",json.dumps(result))

if __name__=="__main__":main(Path(sys.argv[1]))
