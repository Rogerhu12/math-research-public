"""Eight original physical witnesses and unrestricted whole-sphere displacement coefficients."""
import numpy as np
from scipy.optimize import brentq
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,DELTA,MINOR,Jet,jet,sext
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import smooth
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import vec_jets
from r935_two_moving_material_points_and_eight_curvature_caps import TwoLabels
from r935_conjugate_two_opposite_face_spins_through_the_true_stadium_side import seed

R=1.2
DIR=np.array([[1.,0.],[0.,1.],[-1.,0.],[0.,-1.]])


def labels():
    out=[]
    for c in (1.,-1.):
        for dst in R*DIR:
            def read(t,angle=False):
                w=smooth(t-1);rad=DELTA*t+(1-DELTA)*smooth(t)
                d=dst-np.array([c*(1-w),0.]);b=np.arctan2(d[1],d[0])
                if rad==0.:return b if angle else np.linalg.norm(d)
                n=np.array([np.cos(b),np.sin(b)]);j=np.array([-n[1],n[0]])
                def vector(p):
                    cp,sp=np.cos(p),np.sin(p);h=np.hypot(cp,MINOR*sp)
                    return rad*np.array([cp,sp])+w*np.array([cp,MINOR**2*sp])/h
                p=brentq(lambda a:vector(a)@j,b-np.pi/2,b+np.pi/2)
                return p if angle else np.linalg.norm(d)-n@vector(p)
            t=brentq(read,0.,2.);out.append((t if c==1 else 5.-t,read(t,True)%(2*np.pi)))
    return np.array(out).T


class Spin:
    def __init__(self,cfg):
        self.base=TwoLabels(cfg);self.cfg=cfg;self.edge=tuple(cfg['clock_ramps'][0]);self.cache={};self.space={}
        self.rank=self.base.rank-3+4
        self.dim=3*self.rank*3
        self.scales=np.full(self.dim,cfg['physical_trust']);self.leading=0
        self.Wlabels=labels();self.max_error=0.
    def basis(self,u,p):
        k=(u.tobytes(),p.tobytes())
        if k in self.space:return self.space[k]
        a,X,_=self.base.fields(u,p)
        x,y,z=vec_jets(a);v=z*(1/HEIGHT)
        f=self.base.shapes(x,y,z)+[jet(np.ones(len(u))),v,x*x*x*.3,y*y*y*.3]
        B=np.stack([np.stack(g.six(),axis=1) for g in f],axis=-1)
        if len(self.space)>36:self.space.clear()
        self.space[k]=(X,B);return X,B
    def six(self,u,p,t,q,der=False):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        X,B=self.basis(u,p)
        if t==0.:
            if der:return X,np.zeros((*X.shape,self.dim))
            return X
        k=(u.tobytes(),p.tobytes(),float(t),self.edge)
        if k not in self.cache:
            Y,err=seed(X,u,t,self.edge);self.max_error=max(err,self.max_error)
            if len(self.cache)>150:self.cache.clear()
            self.cache[k]=Y
        Y=self.cache[k];w=np.array([t,4*t*(1-t),t*t*(1-t)])
        Z=Y+B@np.tensordot(w,q.reshape(3,self.rank,3),axes=1)
        if not der:return Z
        J=np.zeros((*Z.shape,self.dim))
        for j,ww in enumerate(w):
            for i in range(3):J[:,:,i,j*3*self.rank+i:(j+1)*3*self.rank:3]=ww*B
        return Z,J

    def macro(self,q,der=False):
        u,p=self.Wlabels;zero=np.zeros(self.dim)
        X=self.six(u,p,0.,zero)[:,0];X=X-X.mean(axis=0)
        ideal=self.six(u,p,1.,zero)[:,0];ideal=ideal-ideal.mean(axis=0)
        if der:Z,J=self.six(u,p,1.,q,True)
        else:Z=self.six(u,p,1.,q)
        y=Z[:,0];y=y-y.mean(axis=0)
        cov=y.T@X/len(X)
        A,s,B=np.linalg.svd(cov);Q=A@B
        fixed=(X*X).sum()/len(X)
        exact=fixed+(y*y).sum()/len(X)-2*s.sum()
        lower=fixed+np.sum(2*ideal*y-ideal**2)/len(X)-2*s.sum()
        row=dict(exact_equal_weight_O3_rms=float(np.sqrt(max(0.,exact))),
                 finite_affine_support_squared=float(lower),upper_diameter=self.cfg['D_upper'],
                 affine_debt=float((.3*self.cfg['D_upper'])**2-lower),
                 actual_X=X.tolist(),actual_centered_Y=y.tolist(),
                 cross_singular_values=s.tolist(),active_det=float(np.linalg.det(Q)),
                 support_RMS_lower_over_Dupper=float(np.sqrt(max(0.,lower))/self.cfg['D_upper']))
        dirs=[]
        if der:
            j=J[:,0]-J[:,0].mean(axis=0)
            # A support of the convex debt is valid for every finite Cartesian proposal.
            grad=2*np.einsum('nd,ndk->k',X@Q.T-ideal,j)/len(X)
            dirs.append(('macro',row['affine_debt'],grad))
        return row,dirs

    def parent_hint(self,par,grid):
        # The old path's actual spatial correction is an optional direction, not a relabeling of the new witnesses.
        self.base.opt=tuple(par['sphere_parameters']);q=np.asarray(par['controls'])
        ids=np.linspace(0,grid.n-3,min(260,grid.n-2),dtype=int)
        u,p=grid.u[ids],grid.p[ids];mat=[];rhs=[]
        for t in (.3,.63,1.):
            old=self.base.six(u,p,np.pi*t,q)-self.base.six(u,p,np.pi*t,np.zeros_like(q))
            _,B=self.basis(u,p);w=np.array([t,4*t*(1-t),t*t*(1-t)])
            bb=np.concatenate([v*B[:,0] for v in w],axis=1)
            mat.append(bb);rhs.append(old[:,0])
        A=np.vstack(mat);b=np.vstack(rhs)
        return np.linalg.solve(A.T@A+.015*np.eye(A.shape[1]),A.T@b).ravel()
