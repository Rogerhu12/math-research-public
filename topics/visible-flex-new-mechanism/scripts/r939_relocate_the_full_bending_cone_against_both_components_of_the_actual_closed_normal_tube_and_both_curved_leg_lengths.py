"""Move a whole flat conical band, preserving its true arclength, against opposite-side tangent balls."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation


def tails(x,count):
    v=np.asarray(x).ravel()
    n=min(len(v),count)
    return np.maximum(0.,np.sort(np.partition(v,len(v)-n)[-n:]))


def distance(Y,A,B):
    G=B-A;delta=Y[:,None]-A
    scale=np.sum(G*G,axis=1)
    frac=np.clip(np.einsum('ijk,jk->ij',delta,G)/scale,0.,1.)
    return np.linalg.norm(delta-frac[...,None]*G,axis=-1)


class ConePose:
    def __init__(self,cone,cap,rim,shoulder,r,radius,center,n=44):
        self.c,self.r,self.radius,self.center=cone,float(r),radius,np.asarray(center)
        x,nx=cap
        a,na=shoulder
        self.hard0=(a,na);self.hard1=(x,nx);self.rim=rim
        self.n=n;u=np.arange(n)*2*np.pi/n
        ga,_,_,nu=cone.raw(cone.angle(u))
        self.original=ga@cone.R.T
        self.normal=nu@cone.R.T
        self.radii=np.linspace(cone.hi,cone.lo,7)
        self.raw=cone.apex-cone.center

    def position(self,x):
        orient=Rotation.from_rotvec(x[3:6]).as_matrix()
        center=self.c.center+x[:3]
        G=self.original@orient.T;N=self.normal@orient.T
        start=center+self.raw@orient.T
        rays=start[None,None]+self.radii[:,None,None]*G[None]
        return rays,N,start,orient

    def formula(self,x,signs,details=False):
        rays,N,apex,rot=self.position(x);r=self.r;A,B=rays[0],rays[-1]
        row=[];diagnostic=[]
        for num,((Y,Q),orient) in enumerate(zip((self.hard0,self.hard1),signs)):
            # The orientations of all parts are tied to one choice for the entire component.
            # Reflection reverses the world orientation as an ambient map; outward normals transform as vectors.
            Ys=np.concatenate((Y,Y*[1,1,-1]))
            Qs=orient*np.concatenate((Q,Q*[1,1,-1]))
            vals=[]
            for sg in (-1,1):
                hc=Ys+sg*r*Qs
                vals.append(2*r-distance(hc,A-sg*r*N,B-sg*r*N))
                vals.append(r-distance(Ys,A+sg*r*N,B+sg*r*N))
                vals.append(r-distance(hc,A,B))
            obs=np.concatenate([z.ravel() for z in vals])
            row.extend(3.2*tails(obs,5))
            if details:diagnostic.append(dict(component=num,opposite_centers=max(float(vals[k].max()) for k in (0,3)),
                  either_order=max(float(vals[k].max()) for k in (1,2,4,5))))
        mirror=np.array([1.,1.,-1.]);sample=rays[::2].reshape(-1,3)
        normals=np.tile(N,(len(rays[::2]),1))
        # The true generator is continuous in radius. The reflected source here is sampled radially.
        for sg in (-1,1):
            centers=(sample+sg*r*normals)*mirror
            row.extend(3.1*tails(2*r-distance(centers,A-sg*r*N,B-sg*r*N),3))
        cap0,cap1=self.rim
        ell=self.c.hi-self.c.lo
        leg_l=[];leg_u=[]
        for hard,edge,side in ((cap0,A,0),(cap1,B,1)):
            ds=cdist(hard,edge)
            low=max(ds.min(axis=1).max(),ds.min(axis=0).max())
            # For a retained rotational metric the common distance of these two full material circles
            # cannot exceed any short reach chord to an interior generator plus the radius change.
            # For arbitrary material labels this is only a rotational design constraint.
            radius_distance=self.radii[0]-self.radii if side==0 else self.radii-self.radii[-1]
            d=cdist(hard,rays.reshape(-1,3)).reshape(len(hard),len(rays),self.n)
            minrad=d.min(axis=(0,2));valid=minrad<2*r
            upper=(2*r*np.arcsin(minrad[valid]/(2*r))+radius_distance[valid]).min() if valid.any() else 100.
            required=2*r*np.sin(np.minimum(np.pi/2,np.maximum(0.,low-radius_distance)/(2*r*1.000002)))
            row.extend(1.8*tails(required-minrad,3));leg_l.append(float(low));leg_u.append(float(upper))
        if self.radius is not None:
            row.extend(3.2*tails(np.linalg.norm(np.concatenate((A,B))-self.center,axis=1)-self.radius,4))
        # A height slack can help a subsequent spectral graph when the two true cuffs share a frame.
        axis=self.c.R[:,2]@rot.T
        height=[float(np.min(A@axis)-np.max(cap0@axis)),float(np.min(cap1@axis)-np.max(B@axis))]
        row.extend(.08*tails(.024-np.array(height),2))
        if details:return dict(hard=diagnostic,lower=leg_l,upper=leg_u,height=height,
                    apex=apex.tolist(),rotation=rot.tolist(),score=float(max(row)))
        return np.asarray(row)

    def optimize(self,seed,signs,steps):
        seed=np.asarray(seed)
        bounds=(np.array([-1.30,-1.30,-.70,-3.3,-3.3,-3.3]),np.array([1.30,1.30,1.70,3.3,3.3,3.3]))
        def residual(x):
            return np.r_[self.formula(x,signs),.0015*(x-seed)]
        sol=least_squares(residual,seed,bounds=bounds,max_nfev=steps,ftol=1e-6,xtol=3e-6,gtol=2e-6)
        return sol.x,dict(evaluations=sol.nfev,cost=float(sol.cost),optimality=float(sol.optimality))
