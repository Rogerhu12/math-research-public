"""True nonlinear material coframes and sparse Cartesian variations on retained raw surface labels."""
import numpy as np
from scipy import sparse as sp
from r935_actual_broad_shoulder_and_shared_closed_material import A,CENTRAL,WAIST,Z0,step,step1
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import Chart,height
from r935_finite_cartesian_and_two_material_coordinate_coframe_bounds import Grid
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import canonical


def inv2(T):
    det=T[:,0,0]*T[:,1,1]-T[:,0,1]*T[:,1,0]
    if not np.isfinite(det).all() or np.any(det<=0.):
        raise ValueError('nonpositive finite material Jacobian in raw coframe')
    out=np.empty_like(T)
    out[:,0,0]=T[:,1,1];out[:,1,1]=T[:,0,0]
    out[:,0,1]=-T[:,0,1];out[:,1,0]=-T[:,1,0]
    return out/det[:,None,None]


def upper_rows(C):
    return np.r_[C[:,0,0],np.sqrt(2.)*C[:,0,1],C[:,1,1]]


def stack(s,r,p):
    return np.r_[s.T.ravel(),r.ravel(),p.ravel()]


def unstack(x,basis,rad,angle):
    ns=3*basis.size;nr=rad.size
    return x[:ns].reshape(3,-1).T,x[ns:ns+nr].reshape(rad.shape),canonical(x[ns+nr:].reshape(angle.q.shape))


class FiniteGrid(Grid):
    def __init__(self,S,d,rad,chart,D,cutoff):
        super().__init__(S,d,rad,chart,D,cutoff)
        y=d.grid.y
        self.h0,self.hy,_=height(self.F,y)
        self.central=y<A
        self.parent_raw_height_speed=self.ly/self.hy
        self.parent_radius=self.lp

    def read(self,shape,radial,angular,need_jac=False):
        F=self.F
        S=self.h0+self.value@radial.ravel()
        sy=self.hy+self.uy@radial.ravel();sp0=self.up@radial.ravel()
        py=self.py@angular.ravel();pp=1.+self.pp@angular.ravel()
        t=np.clip((S-Z0)/F.dz,0.,1.);v=step1(t)
        k=CENTRAL/F.dz
        aa=np.hypot(1.,k*v)
        dA=np.where(self.central,k*k*v*(60*t*(1-t)*(1-2*t))/(F.dz*aa),0.)
        dD=np.where(self.central,(F.r1-WAIST)*v/F.dz,0.)
        aa=np.where(self.central,aa,self.parent_raw_height_speed)
        D=np.where(self.central,WAIST+(F.r1-WAIST)*step(t),self.parent_radius)
        T=np.stack((aa*sy/self.ly,D*py/self.ly,aa*sp0/self.lp,D*pp/self.lp),axis=1).reshape(-1,2,2)
        K=inv2(T)
        B=self.d.grid.B+np.stack([m@shape for m in self.d.units],1)
        W=K@B;G=W@W.swapaxes(1,2)
        residual=upper_rows(G-np.eye(2))
        if not need_jac:return G,residual
        rows=[]
        for L in (np.diag([1.,0.]),np.array([[0.,np.sqrt(.5)],[np.sqrt(.5),0.]]),np.diag([0.,1.])):
            Wgrad=2.*K.swapaxes(1,2)@L
            db=Wgrad@W
            dt=-Wgrad@G
            xyz=component_columns(self.d.units,(db[:,0],db[:,1]))
            # The height is a physical variable. Both target speeds vary at the moved height.
            coeff=(dt[:,0,0]*dA*sy+dt[:,0,1]*dD*py)/self.ly
            coeff+=(dt[:,1,0]*dA*sp0+dt[:,1,1]*dD*pp)/self.lp
            r=(scaled(self.uy,dt[:,0,0]*aa/self.ly)+scaled(self.up,dt[:,1,0]*aa/self.lp)
                +scaled(self.value,coeff))
            p=scaled(self.py,dt[:,0,1]*D/self.ly)+scaled(self.pp,dt[:,1,1]*D/self.lp)
            rows.append(sp.hstack((xyz,r,p),format='csr'))
        return G,residual,sp.vstack(rows,format='csr')

    def exact_curvature(self,shape,diameter,diam_row,near,need_jac):
        d=self.d;H=d.h
        z=d.six+np.stack([a@shape for a in H],axis=1)
        T=z[:,1:3];h=z[:,3:];normal=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(normal,axis=1)
        if not np.isfinite(area).all() or min(area)<=0.:raise ValueError('nonregular raw fitted surface')
        normal/=area[:,None]
        metric=T@T.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(metric))
        ii=np.sum(normal[:,None,:]*h,axis=2)[:,[0,1,1,2]].reshape(-1,2,2)
        vals,Q=np.linalg.eigh(inv@ii@inv.swapaxes(1,2))
        tau=.03*diameter;k=tau*vals
        ids,branches=np.nonzero(abs(k)>near)
        if len(ids)>64:
            take=np.argsort(abs(k[ids,branches]))[-64:];ids,branches=ids[take],branches[take]
        result=dict(peak=float(np.max(abs(k))),minimum_area=float(np.min(area)),
                    max_location=[float(v) for v in (d.grid.y[np.argmax(abs(k))//2],d.grid.p[np.argmax(abs(k))//2])])
        if not need_jac or not len(ids):return result,[],[]
        t=T[ids];v=np.einsum('ni,nij->nj',Q[ids,:,branches],inv[ids])
        v0,v1=v.T
        hess=scaled(H[3][ids],v0*v0)+scaled(H[4][ids],2*v0*v1)+scaled(H[5][ids],v1*v1)
        delta=scaled(H[1][ids],v0)+scaled(H[2][ids],v1)
        tv=np.einsum('ni,niv->nv',v,t)
        hv=h[ids,0]*(v0*v0)[:,None]+h[ids,1]*(2*v0*v1)[:,None]+h[ids,2]*(v1*v1)[:,None]
        Ginv=inv[ids].swapaxes(1,2)@inv[ids]
        ga=(Ginv@(t@hv[:,:,None]))[:,:,0]
        cov=hess-scaled(H[1][ids],ga[:,0])-scaled(H[2][ids],ga[:,1])
        cur=vals[ids,branches]
        derivative=tau*component_columns((cov,delta),(normal[ids],-2*cur[:,None]*tv))
        derivative+=sp.csr_matrix((.03*cur)[:,None])@diam_row
        sign=np.sign(cur)
        return result,[scaled(derivative,sign)],[abs(k[ids,branches])-near]


def check_material_columns(S,system,basis,rad,angle,seed):
    rng=np.random.default_rng(seed)
    def draw(magnitude):
        def block(shape,q):
            v=rng.normal(size=shape)
            return magnitude*q*v/max(1.,np.max(abs(v)))
        return stack(block((basis.size,3),.008),block(rad.shape,.002),canonical(block(angle.q.shape,.08)))
    x=draw(.5)
    for _ in range(25):
        _,r,p=unstack(x,basis,rad,angle)
        try:
            ch=Chart(S.base,basis,rad,angle.n,r,p);break
        except ValueError:x*=.5
    else:raise ArithmeticError('nonzero derivative check has no positive chart')
    out=[]
    for d in system:
        G,r,J=d.read(*unstack(x,basis,rad,angle),True)
        for j in range(2):
            b=draw(1.);pred=J@b
            h=2.**-15
            plus=d.read(*unstack(x+h*b,basis,rad,angle))[1]
            minus=d.read(*unstack(x-h*b,basis,rad,angle))[1]
            actual=(plus-minus)/(2*h)
            rel=np.linalg.norm(actual-pred)/max(1e-12,np.linalg.norm(actual))
            absmax=np.max(abs(actual-pred))
            out.append(dict(grid=d.d.grid.observer.id,direction=j,relative=float(rel),max_error=float(absmax)))
            if not np.isfinite([rel,absmax]).all() or rel>4.e-6 or absmax>1.e-4:
                raise ArithmeticError('nonzero raw material and geometry derivative failed: '+repr(out[-1]))
    return dict(seed=seed,nonzero_center_max=float(np.max(abs(x))),positive_chart=ch.degrees,errors=out)
