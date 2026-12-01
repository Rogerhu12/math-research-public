"""One chord-length continuation on the complete fixed eight-hill material."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT, MARKS, s5
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import length
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import vec_jets
from r935_two_moving_material_points_and_eight_curvature_caps import TwoLabels, skew

INITIAL=2*HEIGHT
INCREMENT=np.hypot(4.,INITIAL)-INITIAL


class ChordWorld:
    def __init__(self,cfg):
        self.base=TwoLabels(cfg)
        self.terrain=cfg['terrain']
        self.local=cfg['extra_supports']
        self.rank=self.base.rank-3+len(self.local)+12
        self.dim=3*self.rank
        self.cache={}

    def bundle(self,u,p):
        key=(u.tobytes(),p.tobytes())
        if key in self.cache:return self.cache[key]
        a,X,B=self.base.fields(u,p)
        x,y,z=vec_jets(a)
        r=length(x*x+y*y,zero_ok=True)
        chi=1-s5((r-1.35)*2)
        sign=np.where(u<=2.,1.,np.where(u>=3.,-1.,0.))
        v=chi*(sign*.5)+.5
        V=np.zeros_like(X);V[:,:,2]=np.stack(v.six(),axis=1)*INCREMENT
        ell=(1+z*(1/HEIGHT))*.5
        extra=[]
        for cx,cy,cz,h in self.local:
            f=((x-cx)*(x-cx)+(y-cy)*(y-cy)+(z-cz)*(z-cz))*(1/h**2)
            rest=np.maximum(1-f.v,0.)
            mode=f.chain(rest**4,-4*rest**3,12*rest**2)
            anchors=np.maximum(1-(cx*cx+cy*cy+(np.array([HEIGHT,-HEIGHT])-cz)**2)/h**2,0.)**4
            extra.append(np.stack((mode-ell*anchors[0]-(1-ell)*anchors[1]).six(),axis=1))
        window=chi*(1-chi)
        for side in (u<=2.,u>=3.):
            for feature in (1.,x*.6,y*.6,x*y*.35,(x*x-y*y)*.35,(x*x*x-3*x*y*y)*.18):
                extra.append(np.stack((window*feature*side).six(),axis=1))
        B=np.concatenate((B,np.stack(extra,axis=-1)),axis=-1)
        if len(self.cache)>36:self.cache.clear()
        self.cache[key]=X,V,B
        return X,V,B

    def six(self,u,p,t,q,der=False):
        u,p=np.broadcast_arrays(u,p)
        X,V,B=self.bundle(u.ravel(),p.ravel())
        Y=X+t*(V+B@q.reshape(self.rank,3))
        if not der:return Y
        J=np.zeros((*Y.shape,self.dim))
        for k in range(3):J[:,:,k,k::3]=t*B
        return Y,J

    def first_flat(self,mesh,q,limit,need):
        # At each physical flat point, both coordinate directions are the actual original XY chart.
        u,p,X=mesh.u[:-2],mesh.p[:-2],mesh.X[:-2]
        # Also retain all other truly flat face points (including spaces between the eight hills).
        face=(u<2)|(u>3)
        xy=X[:,0,:2]
        planar=np.ones(len(u),dtype=bool)
        for x in (-.46,.46):
            for y in (-.52,.52):planar&=np.linalg.norm(xy-[x,y],axis=1)>.44+1e-10
        lower=u>3
        for x,y,r in [(-.84,0.,.18)]+[(x,y,r) for x,y,r,*_ in MARKS]:
            planar&=(~lower)|(np.linalg.norm(xy-[x,y],axis=1)>r+1e-10)
        ids=np.flatnonzero(face&planar)
        X,V,B=self.bundle(u[ids],p[ids]);J=X[:,1:3,:2];I=np.linalg.inv(J)
        gamma=X[:,3:,:2]@I
        def flat_h(v):
            h=v[:,3:]-gamma@v[:,1:3]
            return np.einsum('nij,njkl,nmk->niml',I,h[:,[0,1,1,2]].reshape(len(ids),2,2,-1),I)
        h0=flat_h(V[:,:,2,None]/INCREMENT)
        Hbasis=flat_h(B/INCREMENT)
        H=h0[:,:,:,0]+np.einsum('nijk,k->nij',Hbasis,q[2::3])
        det=np.linalg.det(H)
        # The used physical derivative here is d/dd rather than d/dt.
        active=np.argsort(abs(det))[-limit:][::-1]
        rows=[]
        if need:
            cof=H[active][:,::-1,::-1].copy();cof[:,0,1]*=-1;cof[:,1,0]*=-1
            grad=np.einsum('nij,nijk->nk',cof,Hbasis[active])
            for j,i in enumerate(active):
                v=np.zeros(self.dim);v[2::3]=grad[j]
                rows.append((det[i],v))
        return {'peak':float(abs(det[active[0]])), 'signed':float(det[active[0]]),
                'point':mesh.location(ids[active[0]]),'count':len(ids)},rows


def restored_direction(W,parent,par,mesh,t,cfg):
    # Read the genuine H50 terminal curve on its attained parameters in a proper common rigid frame.
    from scipy.optimize import brentq
    from r935_eight_wide_curvature_caps_on_the_rounded_stadium import witness_height
    def chord(b):return np.hypot(4*np.sin(b/2),2*witness_height(b))
    goal=INITIAL+t*INCREMENT
    beta=np.pi if t==1. else brentq(lambda b:chord(b)-goal,0.,np.pi)
    q=np.asarray(par['controls'])
    ids=np.linspace(0,mesh.n-3,min(400,mesh.n-2),dtype=int)
    u,p=mesh.u[ids],mesh.p[ids]
    hard=parent.six(np.array([1.,4.]),np.array([np.pi,0.]),beta,q)[:,0]
    d=hard[0]-hard[1];n=d/np.linalg.norm(d)
    ez=np.array([0.,0.,1.]);k=skew(np.cross(n,ez))
    if 1+n[2]<1e-8:raise ValueError('antipodal chord orientation in the parent')
    rot=np.eye(3)+k+k@k/(1+n[2])
    Y=parent.six(u,p,beta,q);Y[:,0]-=hard[1];Y=Y@rot.T;Y[:,0,2]-=HEIGHT
    X,V,B=W.bundle(u,p)
    rhs=(Y-X)/t-V;loc=mesh.inv[ids]
    ds=np.einsum('nij,njk->nik',loc,B[:,1:3])
    dr=np.einsum('nij,njk->nik',loc,rhs[:,1:3])
    M=np.concatenate((B[:,0],.18*ds.reshape(-1,W.rank)))
    y=np.concatenate((rhs[:,0],.18*dr.reshape(-1,3)))
    C=np.linalg.solve(M.T@M+cfg['projection_ridge']*np.eye(W.rank),M.T@y)
    return C.ravel(),dict(beta=float(beta),parent_chord=float(np.linalg.norm(d)),requested=float(goal),
                          projection_position_rms=float(np.sqrt(np.mean((B[:,0]@C-rhs[:,0])**2)))*t)
