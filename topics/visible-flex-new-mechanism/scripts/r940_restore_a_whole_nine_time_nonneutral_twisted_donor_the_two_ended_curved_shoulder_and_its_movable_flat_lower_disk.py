"""Continuous spatial seed of a closed nine-phase nonreal donor and a rigid movable lower disk."""
import hashlib
import io
import json
import math
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.distance import pdist
from scipy.spatial.transform import Rotation, Slerp
from scipy.stats import qmc

TWOPI=2*np.pi
GX,GW=np.polynomial.legendre.leggauss(24)


def read_archive(path,expected=None):
    raw=Path(path).read_bytes()
    if expected and (len(raw)!=expected[0] or hashlib.sha256(raw).hexdigest()!=expected[1]):
        raise ValueError(("unregistered archive",str(path)))
    arc=zipfile.ZipFile(io.BytesIO(raw))
    def member(name):
        names=[n for n in arc.namelist() if Path(n).name==name]
        if len(names)!=1:raise ValueError((name,names))
        with np.load(io.BytesIO(arc.read(names[0]))) as z:return dict(z)
    return member


def unit(a):
    return a/np.maximum(1e-15,np.linalg.norm(a,axis=-1,keepdims=True))


def fourier(val,theta,order=0):
    n=val.shape[-2]
    k=np.arange(n//2+1);c=np.fft.rfft(val,axis=-2)/n
    factors=np.full(len(k),2.);factors[0]=1
    if not n%2:factors[-1]=1.
    E=np.exp(1j*k[:,None]*np.asarray(theta)[None,:])*(factors*(1j*k)**order)[:,None]
    return np.moveaxis((np.moveaxis(c,-2,-1)@E).real,-1,-2)


def coefficients(a,b,length,mid=None):
    x,d,dd=a;y,f,ff=b
    p0=x;p1=d*length;p2=dd*length**2/2
    h=y-p0-p1-p2;k=length*f-p1-2*p2;l=length**2*ff-2*p2
    C=np.stack([p0,p1,p2,10*h-4*k+l/2,-15*h+7*k-l,6*h-3*k+l/2,np.zeros_like(h)])
    if mid is not None:
        C[3]+=64*mid;C[4]-=192*mid;C[5]+=192*mid;C[6]-=64*mid
    return C


def rod(x,T,N,n0,kf,rad,length):
    # The world directions T and N are frozen for this circular-plane meridian entrance.
    # Its angle and curvature ramp match both given endpoint derivatives.
    w=length*.38
    n0=np.asarray(n0)[...,None];kf=np.asarray(kf)[...,None]
    def angle(s):
        tt=np.minimum(s/w,1.)
        integral=w*(2.5*tt**4-3*tt**5+tt**6)+np.maximum(0.,s-w)
        a=n0*s+(kf-n0)*integral
        k=n0+(kf-n0)*(10*tt**3-15*tt**4+6*tt**5)
        return a,k
    # Split quadrature at the endpoint of the curvature ramp.
    Ic=np.zeros_like(n0);Is=np.zeros_like(n0)
    for left,right in ((0,min(rad,w)),(w,rad)):
        if right<=left:continue
        z=(right+left)/2+(right-left)*GX/2
        aa,_=angle(z)
        Ic=Ic+(right-left)/2*(np.cos(aa)@GW)[...,None]
        Is=Is+(right-left)/2*(np.sin(aa)@GW)[...,None]
    a,k=angle(rad)
    return x+Ic*T+Is*N,np.cos(a)*T+np.sin(a)*N,k*(-np.sin(a)*T+np.cos(a)*N)


def make_body(hard,tau,cfg,p):
    # hard[time,u,6,3] in the common spatial-angle grid alpha=u+tau.
    H=hard[:,:,0];T=hard[:,:,1];N=unit(np.cross(T,hard[:,:,2]))
    n0=np.sum(hard[:,:,3]*N,axis=2)
    n=H.shape[1];ang=TWOPI*np.arange(n)/n
    c0=np.asarray(cfg["center"]);w=unit(np.asarray(cfg["axis"]));a=cfg["radius"]
    P=H[0]-H[0].mean(axis=0)
    Q=[];centers=[]
    for hs in H:
        D=hs-hs.mean(axis=0);U,_,V=np.linalg.svd(D.T@P)
        M=U@np.diag([1.,1.,np.linalg.det(U@V)])@V
        Q.append(M);centers.append(hs.mean(axis=0)+M@(c0-H[0].mean(axis=0)))
    Q=np.array(Q);centers=np.array(centers)
    # Body coordinates use the co-moving lower disk center and proper orthogonal frame.
    H=np.einsum("tui,tij->tuj",H-centers[:,None],Q)
    T=np.einsum("tui,tij->tuj",T,Q);N=np.einsum("tui,tij->tuj",N,Q)
    A=unit(np.array([1.,0.,0.])-w*w[0]);B=np.cross(w,A)
    z=H[0]@A+1j*(H[0]@B)
    phase=np.angle(np.mean(z*np.exp(-1j*ang)))+p[5]
    er=np.cos(ang+phase)[:,None]*A+np.sin(ang+phase)[:,None]*B
    er=np.broadcast_to(er,H.shape);up=np.broadcast_to(w,H.shape)
    L,lu,ll,ku,kl,_,ku2,bulge_r,bulge_n,bulge_z=p
    upper=[];lower=[]
    for f in (0.,.38,.69,1.):
        upper.append(rod(H,T,N,n0,ku+ku2*np.cos(2*ang)[None,:],f*lu,lu))
        low=rod(a*er,er,up,np.zeros(n),np.array(kl),f*ll,ll)
        lower.append((low[0],-low[1],low[2]))
    knots=np.array([0,.38*lu,.69*lu,lu,L-ll,L-.69*ll,L-.38*ll,L])
    nodes=upper+lower[::-1]
    seg=[]
    for i in range(7):
        mid=bulge_r*er+bulge_n*N+bulge_z*up if i==3 else None
        seg.append(coefficients(nodes[i],nodes[i+1],knots[i+1]-knots[i],mid))
    return np.transpose(np.array(seg),(2,0,1,3,4)),knots,Q,centers,np.array([A,B,w]),phase


def eval_body(controls,knots,xi,angle):
    s=np.atleast_1d(xi)*knots[-1];indices=np.clip(np.searchsorted(knots,s,side="right")-1,0,len(knots)-2)
    result=np.empty((len(s),len(angle),6,3))
    for i in np.unique(indices):
        ids=np.where(indices==i)[0];ds=knots[i+1]-knots[i];x=(s[ids]-knots[i])/ds
        basis=[]
        for d in (0,1,2):
            basis.append(np.stack([math.factorial(k)/math.factorial(k-d)*x**(k-d)/ds**d if k>=d else np.zeros_like(x) for k in range(7)],axis=1))
        for j,(o,h) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            coeff=fourier(controls[i],angle,h)
            result[ids,:,j]=np.einsum("ik,kuc->iuc",basis[o],coeff)
    return result


class GeometryFactory:
    """seed(tau,xi,theta) uses fixed s=L xi; W=[X,Xs,Xu,Xss,Xsu,Xuu]."""
    outward_sign=1
    def __init__(self,registered,donor_archive=None,collar_archive=None):
        data=np.load(registered) if not isinstance(registered,dict) else registered
        self.tau=np.asarray(data["tau"]);self.L=float(data["knots"][-1])
        self.knots=np.asarray(data["knots"]);self.controls=np.asarray(data["controls"])
        self.centers=np.asarray(data["centers"]);self.rotations=np.asarray(data["rotations"])
        self.basis=np.asarray(data["basis"]);self.phase=float(data["phase"]);self.radius=float(data["radius"])
        self.slerp=Slerp(self.tau,Rotation.from_matrix(self.rotations))
        self.spline=None;self.donor=None;self.collar=None
        if donor_archive is not None:
            self.donor=read_archive(donor_archive)("held-complete-twisted-donor-1.npz")
        if collar_archive is not None:
            take=read_archive(collar_archive)
            self.collar=[take(f"all-real-nonradial-shoulder-{j:02d}.npz") for j in range(9)]
    def pose(self,tau):
        j=np.flatnonzero(self.tau==tau)
        if len(j):return self.rotations[j[0]],self.centers[j[0]]
        return self.slerp(float(tau)).as_matrix(),CubicSpline(self.tau,self.centers,axis=0)(tau)
    def seed(self,tau,xi,theta):
        if np.ndim(tau):
            return np.stack([self.seed(float(t),xi,theta) for t in tau])
        tau=float(tau);ids=np.flatnonzero(self.tau==tau)
        if len(ids):C=self.controls[ids[0]]
        else:
            if self.spline is None:self.spline=CubicSpline(self.tau,self.controls,axis=0)
            C=self.spline(tau)
        R,center=self.pose(tau);W=eval_body(C,self.knots,xi,np.asarray(theta)+tau)@R.T
        W[:,:,0]+=center
        return W
    def hard_lower(self,tau,theta,radial_grid):
        R,center=self.pose(tau);a=np.asarray(theta)+tau+self.phase
        er=np.cos(a)[:,None]*self.basis[0]+np.sin(a)[:,None]*self.basis[1]
        X=np.asarray(radial_grid)[:,None,None]*er[None]@R.T+center
        N=np.broadcast_to(-R@self.basis[2],X.shape).copy()
        return X,N,center
    def hard_upper(self,tau,theta,radial_grid=None):
        # Named source stations, without silently treating arbitrary old rays as material matches.
        # For registered times and native angles these reconstruct actual archived XYZ and normals.
        if self.donor is None or self.collar is None:raise ValueError("pass both frozen source archives")
        z=self.donor;theta=np.asarray(theta)
        dX=fourier(z["six"][:,:,0],theta+tau);dN=unit(fourier(z["N"],theta+tau))
        ids=np.flatnonzero(self.tau==tau)
        def take(j):
            w=self.collar[j]["W"]
            X=fourier(w[:,:,0],theta+tau-self.tau[j])
            N=unit(np.cross(fourier(w[:,:,1],theta+tau-self.tau[j]),fourier(w[:,:,2],theta+tau-self.tau[j])))
            return X,N
        if len(ids):cx,cn=take(ids[0])
        else:
            vals=[take(j) for j in range(len(self.tau))]
            cx=CubicSpline(self.tau,np.stack([v[0] for v in vals]),axis=0)(tau)
            cn=unit(CubicSpline(self.tau,np.stack([v[1] for v in vals]),axis=0)(tau))
        X=np.concatenate([dX,cx[1:]],axis=0);N=np.concatenate([dN,cn[1:]],axis=0)
        if radial_grid is None:return X,N
        stations=np.r_[z["s"],z["s"][-1]+self.collar[0]["distance"][1:]]
        idx=np.searchsorted(stations,radial_grid)
        if np.any(idx>=len(stations)) or np.max(abs(stations[idx]-radial_grid))>2e-13:
            raise ValueError("hard_upper radial_grid must select frozen physical arc stations; use hard_stations()")
        return X[idx],N[idx]
    def hard_stations(self):
        return np.r_[self.donor["s"],self.donor["s"][-1]+self.collar[0]["distance"][1:]]


def diameter(X):
    if len(X)>40:X=X[ConvexHull(X).vertices]
    return float(pdist(X).max())


def diagnostics(W,upper,lower,r):
    T=W[:,:,1];U=W[:,:,2];cross=np.cross(T,U);area=np.linalg.norm(cross,axis=-1);N=unit(cross)
    e=np.sum(T*T,axis=-1);g=np.sum(U*U,axis=-1);f=np.sum(T*U,axis=-1)
    b=np.stack([np.sum(N*W[:,:,j],axis=-1) for j in (3,4,5)],axis=-1)
    det=np.maximum(area**2,1e-18)
    h=(g*b[:,:,0]-2*f*b[:,:,1]+e*b[:,:,2])/(2*det)
    dif=np.sqrt(np.maximum(0,h*h-(b[:,:,0]*b[:,:,2]-b[:,:,1]**2)/det))
    X=np.concatenate([W[:,:,0].reshape(-1,3),upper[0].reshape(-1,3),lower[0].reshape(-1,3)])
    NN=np.concatenate([N.reshape(-1,3),upper[1].reshape(-1,3),lower[1].reshape(-1,3)])
    dis,idx=cKDTree(X-r*NN).query(X+r*NN,k=1);i=int(np.argmin(dis));j=int(idx[i])
    return dict(k=float(np.max(abs(h)+dif)),min_area=float(area.min()),D=diameter(X),
                inside_D=2*r+diameter(X-r*NN),opposite=float(dis[i]-2*r),
                contact_indices=[i,j],contact_points=X[[i,j]].tolist(),contact_normals=NN[[i,j]].tolist(),
                min_s=float(np.sqrt(e.min())),min_angle=float((area/np.maximum(1e-15,np.sqrt(e*g))).min())),np.stack([e,f,g],axis=-1)


def shared_metric(grams):
    grams=np.stack(grams);G=np.empty((*grams.shape[:-1],2,2))
    G[...,0,0]=grams[...,0];G[...,0,1]=G[...,1,0]=grams[...,1];G[...,1,1]=grams[...,2]
    avg=np.mean(G,axis=0)
    if np.min(np.linalg.eigvalsh(avg))<=1e-14:return 1e9
    c=np.linalg.cholesky(avg)
    l=np.linalg.inv(c)
    return float(np.max(abs(np.linalg.eigvalsh(l@G@l.swapaxes(-1,-2))-1)))


def main(cfg,out):
    t0=time.perf_counter();donor=read_archive("input-donor.zip",(cfg["input_size"],cfg["input_sha"]))("held-complete-twisted-donor-1.npz")
    read=read_archive("input-shoulder.zip",(cfg["shoulder_size"],cfg["shoulder_sha"]))
    shoulder=[read(f"all-real-nonradial-shoulder-{i:02d}.npz") for i in range(9)]
    tt=np.array([float(row["tau"]) for row in shoulder])
    def hard(ids,n):
        angles=TWOPI*np.arange(n)/n
        arr=[]
        for i in ids:
            row=shoulder[i]["W"][-1];v=np.stack([fourier(row[:,j],angles-tt[i]) for j in range(6)],axis=1);arr.append(v)
        return np.stack(arr)
    finite_ids=[0,4,8];smallN=64;hard0=hard(finite_ids,smallN)
    H=[]
    for i in finite_ids:
        u=TWOPI*np.arange(smallN)/smallN
        donorX=fourier(donor["six"][::8,:,0],u+tt[i]);donorN=unit(fourier(donor["N"][::8],u+tt[i]))
        q=shoulder[i]["W"][::3,::16]
        H.append((np.concatenate([donorX,q[:,:,0]]),np.concatenate([donorN,unit(np.cross(q[:,:,1],q[:,:,2]))])))
    sob=qmc.Sobol(10,scramble=True,seed=940).random_base2(cfg["search_power"])
    bounds=np.array([[5.65,7.8],[.35,1.5],[.3,1.25],[-1.20,.15],[.35,1.2],[-2.6,2.6],[-.95,.95],[-.65,1.25],[-.55,.8],[-.55,.55]])
    candidates=sob*(bounds[:,1]-bounds[:,0])+bounds[:,0]
    r=cfg["r"];scans=[]
    for p in candidates:
        C,knots,Q,cent,basis,phase=make_body(hard0,tt[finite_ids],cfg,p)
        gg=[];data=[];angle=TWOPI*np.arange(48)/48
        for it,j in enumerate(finite_ids):
            W=eval_body(C[it],knots,np.linspace(0,1,23),angle+tt[j])@Q[it].T;W[:,:,0]+=cent[it]
            er=np.cos(angle+tt[j]+phase)[:,None]*basis[0]+np.sin(angle+tt[j]+phase)[:,None]*basis[1]
            low=np.array([0.,.5,1.])[:,None,None]*cfg["radius"]*er@Q[it].T+cent[it]
            d,g=diagnostics(W,H[it],(low,np.broadcast_to(-Q[it]@basis[2],low.shape)),r);gg.append(g);data.append(d)
        mk=max(d["k"] for d in data);ball=min(d["opposite"] for d in data);D=data[0]["inside_D"]
        common=shared_metric(gg)
        ell=min(d["min_angle"] for d in data)
        score=(1.4*np.log1p(mk*r)+4*max(0,-ball)/(2*r)+5*max(0,D-8.1)/8.1
               +.7*np.log1p(common)+max(0,.28-ell)*2)
        scans.append(dict(p=list(p),score=float(score),max_curvature=mk,worst_ball=ball,initial_D=D,angle=ell,common=common))
    keep=min(scans,key=lambda d:d["score"]);p=keep["p"]
    nang=cfg["geometry_angles"];C,k,Q,cent,basis,phase=make_body(hard(range(9),nang),tt,cfg,p)
    saved=dict(controls=C,knots=k,tau=tt,rotations=Q,centers=cent,basis=basis,phase=phase,radius=cfg["radius"])
    np.savez_compressed(out/"registered-complete-nine-time-twisted-shoulder-controls.npz",**saved)
    factory=GeometryFactory(saved);factory.donor=donor;factory.collar=shoulder
    test=[];allg=[];edge=[];meshes=[]
    for ns,nu in cfg["layouts"]:
        xi=np.linspace(0,1,ns);ang=TWOPI*np.arange(nu)/nu;per=[];Gs=[]
        for i,t in enumerate(tt):
            W=factory.seed(t,xi,ang)
            hardu=factory.hard_upper(t,ang, factory.hard_stations()[::4])
            xl,nl,_=factory.hard_lower(t,ang,np.linspace(0,cfg["radius"],4))
            d,g=diagnostics(W,hardu,(xl,nl),r);per.append(d);Gs.append(g)
            e0=np.stack([fourier(shoulder[i]["W"][-1,:,j],ang) for j in range(6)],axis=1)
            W0=W[0];d0=np.max(abs(W0-e0),axis=(0,2)).tolist()
            endpos,endN,_=factory.hard_lower(t,ang,[cfg["radius"]])
            edge.append(dict(t=float(t),upper6=d0,lower_x=float(np.max(abs(endpos[0]-W[-1,:,0]))),
                             lower_N=float(np.max(abs(unit(np.cross(W[-1,:,1],W[-1,:,2]))-endN[0])))))
            if ns==cfg["layouts"][-1][0]:
                np.savez_compressed(out/f"actual-closed-shoulder-{i:02d}.npz",W=W,xi=xi,u=ang,tau=t,L=k[-1],upperX=hardu[0],upperN=hardu[1],lowerX=xl,lowerN=nl,center=cent[i])
        meshes.append(dict(layout=[ns,nu],times=per,mean_metric_peak=shared_metric(Gs)))
    result=dict(science=time.perf_counter()-t0,search=scans,selected=keep,mesh=meshes,edge=edge,
                scope="Continuous seam-matched spatial seed. Native nine times include the true donor and validated .18 source. Intervening times interpolate. Reach, diameter and a complete common metric require separate gates.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("CLOSED_TWISTED_FACTORY_SELECTION",json.dumps(keep),flush=True)
    for m in meshes:
        print("CLOSED_TWISTED_FACTORY_ACTUAL",m["layout"],m["mean_metric_peak"],json.dumps([{k:v for k,v in d.items() if k not in ("contact_points","contact_normals")} for d in m["times"]]),flush=True)
    print("CLOSED_TWISTED_FACTORY_SEAM",np.array([v["upper6"] for v in edge]).max(axis=0).tolist(),max(v["lower_N"] for v in edge),result["science"],flush=True)


if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
