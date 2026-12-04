"""Registered meridian and pole tests with one height for every material longitude."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from r938_eliminate_the_signed_Hopf_moments_on_one_entire_regular_polar_disk import Metric


class Receiver(Metric):
    def __init__(self,shoulder,coefficients):
        a,b,c,self.bump=coefficients
        super().__init__(shoulder.p,shoulder.v,shoulder.acc,a,b,c)
    def jet(self,x):
        q,d,dd=super().jet(x)
        y=np.maximum(0.,(np.asarray(x)-self.cut)/(1-self.cut))
        w=1-self.cut
        for k,c in enumerate((1.,-3.,3.,-1.),5):
            z=200*self.bump*c
            q=q+z*y**k;d=d+z*k*y**(k-1)/w;dd=dd+z*k*(k-1)*y**(k-2)/w**2
        return q,d,dd


def integrated(f,u):
    return cumulative_simpson(f,x=u,axis=0,initial=0.)


def vecnorm(x):return np.linalg.norm(x,axis=-1)


class Boundary:
    def __init__(self,shoulder,u):
        f=shoulder.left(u)
        self.X=f[0,0];self.original_e=f[0,1]/shoulder.p;self.original_T=-f[1,0];self.u=u
        e=self.original_e/vecnorm(self.original_e)[:,None]
        T=self.original_T-(self.original_T*e).sum(-1)[:,None]*e
        T=T/vecnorm(T)[:,None];N=np.cross(e,T)
        self.end=np.stack((e,T,N),axis=2)
        eu=np.column_stack((-np.sin(u),np.cos(u),0*u));er=np.column_stack((np.cos(u),np.sin(u),0*u))
        self.start=np.stack((eu,er,np.cross(eu,er)),axis=2)
        self.frame_projection=max(np.max(vecnorm(e-self.original_e)),np.max(vecnorm(T-self.original_T)))
        self.ell=shoulder.full(u)[:,0]


def lift(fr):
    q=Rotation.from_matrix(fr).as_quat()
    for j in range(1,len(q)):
        if np.dot(q[j],q[j-1])<0:q[j]*=-1
    return q


def pole_window(g,bd,B,S,n=384,fixed_height=None):
    """All sampled meridians share one axis pole at (0,0,H). Singular cases stay unresolved."""
    r=(np.arange(n)+.5)/n
    p,v,K=g.geometry(r)
    den=g.jet(r*r)[0];ds=1/(n*den)
    if min(den)<=0 or max(abs(K))>=B**2:return dict(admitted=False,reason='metric curvature or sign',K_min=float(min(K)),K_max=float(max(K)))
    mid=np.where(K>0,(B+K/B)/2,0.);d=np.where(K>0,(B-K/B)/2,B)
    dt=mid*ds;theta=np.cumsum(dt)-dt/2
    R=Rotation.from_rotvec([sum(dt),0.,0.]).as_matrix()
    inc=ds[:,None]*np.stack((0*r,np.cos(theta),np.sin(theta)),axis=1)
    path=np.cumsum(inc,axis=0)-inc/2
    measure=ds*d;W=sum(measure);P=sum(inc);mean=np.average(path,weights=measure,axis=0)
    V=np.average(np.sum((path-mean)**2,axis=1),weights=measure);L=sum(ds)
    F=bd.end@R.T;A=F-bd.start
    c0=bd.X-F@P+A@mean
    mat=W**2*np.eye(3)-A@A.swapaxes(1,2)
    ev,vec=np.linalg.eigh(mat)
    anchors=lift(bd.start);tips=lift(F)
    dp=np.clip(np.sum(anchors*tips,axis=1),-1,1)
    spin=min(np.max(2*np.arccos(dp)),np.max(2*np.arccos(-dp)))-W
    z=np.array([0.,0.,1.]);margin=2e-7
    rec=dict(reason='full material height intersection',K_min=K.min(),K_max=K.max(),L=L,W=W,V=V,spin_excess=spin,smallest_eigenvalue=ev.min(),samples=len(dp))
    if spin>margin or ev.min()<-margin:return dict(**rec,admitted=False)
    near=np.any(ev<margin,axis=1)
    inv=(vec/np.maximum(ev,margin)[:,None,:])@vec.swapaxes(1,2)
    x=np.einsum('njk,nk->nj',inv,c0)
    a=inv[:,2,2];b=x[:,2];c=np.sum(x*c0,axis=1)-V
    disc=b*b-a*c
    sq=L*L-np.sum(bd.X[:,:2]**2,axis=1)
    if np.min(sq)<-margin or np.any((disc<-margin)&~near):
        return dict(**rec,admitted=False,lowest_discriminant=np.min(disc),chord_radicand=np.min(sq))
    root=np.sqrt(np.maximum(0,disc));half=np.sqrt(np.maximum(0,sq))
    lo=np.maximum(bd.X[:,2]-half,np.where(near,-np.inf,(b-root)/a))
    hi=np.minimum(bd.X[:,2]+half,np.where(near,np.inf,(b+root)/a))
    # A singular station is read directly after a height is chosen. It does not discard height by pseudoinverse fiction.
    Hlow=max(S[0],float(lo.max()));Hhigh=min(S[1],float(hi.min()))
    if fixed_height is not None:
        c=c0-fixed_height*z
        exact=np.concatenate((A,c[:,:,None]/np.sqrt(V)),axis=2)
        joint=np.linalg.svd(exact,compute_uv=False)[:,0]-W
        chord=vecnorm(bd.X-fixed_height*z)-L
        rec.update(chosen_height=fixed_height,joint_excess=float(max(joint)),joint_angle=float(bd.u[np.argmax(joint)]),
                   chord_excess=float(max(chord)),chord_angle=float(bd.u[np.argmax(chord)]))
    return dict(**rec,admitted=Hlow<=Hhigh+margin,window=[Hlow,Hhigh],
        lower_angle=bd.u[np.argmax(lo)],upper_angle=bd.u[np.argmin(hi)],unresolved_semidefinite_stations=int(near.sum()))


class Axes:
    """Two actual arclength curves. Rates n=K b have the same definite sign on every K>0 ring."""
    def __init__(self,g,sh,cfg,count):
        self.g=g;self.sh=sh
        self.r=np.linspace(0,1,count);x=self.r**2
        q,_,_=g.jet(x);self.speed=1/q
        self.K=g.geometry(self.r)[2]
        bd=Boundary(sh,np.array([0.,np.pi/2]))
        self.terminal=np.arctan2(-bd.original_T[:,2],np.array([bd.original_T[0,0],bd.original_T[1,1]]))
        self.target=np.array([bd.X[0,0],bd.X[1,1]])
        self.z=bd.X[:,2]
        inside=np.array(cfg['axis_internal_knots'])
        knots=np.r_[np.zeros(4),inside,np.ones(4)]
        phi=BSpline(knots,np.eye(len(knots)-4),3)(x)[:,1:-1]
        m=phi.shape[1];cols=1+2*m;self.cols=cols
        self.M=np.zeros((len(x),2,cols))
        for i in (0,1):
            self.M[:,i,0]=(1-2*i)*(1-x)
            self.M[:,i,1+i*m:1+(i+1)*m]=phi
        self.base=(1-x[:,None])*(-.5*np.log(self.K[0]))+x[:,None]*np.log(1/bd.ell)
        self.stride=cfg['axis_penalty_stride']
    def read(self,z):
        b=np.exp(self.base+self.M@z)
        n=self.K[:,None]*b
        theta=integrated(self.speed[:,None]*n,self.r)
        dtheta=integrated((self.speed[:,None]*n)[...,None]*self.M,self.r)
        sin,cos=np.sin(theta),np.cos(theta)
        radial=integrated(self.speed[:,None]*cos,self.r)
        drop=integrated(self.speed[:,None]*sin,self.r)
        drad=integrated((-self.speed[:,None]*sin)[...,None]*dtheta,self.r)
        ddrop=integrated((self.speed[:,None]*cos)[...,None]*dtheta,self.r)
        h=drop[-1]+self.z
        res=np.r_[theta[-1]-self.terminal,radial[-1]-self.target,h[0]-h[1]]
        jac=np.r_[dtheta[-1],drad[-1],(ddrop[-1,0]-ddrop[-1,1])[None]]
        return dict(b=b,n=n,ell=1/b,theta=theta,radial=radial,drop=drop,h=h,dh=ddrop[-1],res=res,jac=jac)
    def fit(self,window,B,steps):
        s=self.stride;cached={}
        def both(z):
            if 'z' in cached and np.array_equal(cached['z'],z):return cached['v']
            v=self.read(z);b,n,h=v['b'],v['n'],v['h']
            high=np.maximum(abs(n[::s])-B,0);circ=np.maximum(1/b[::s]-B,0);M=self.M[::s]
            hs=np.r_[np.maximum(window[0]-h,0),np.maximum(h-window[1],0)]
            js=np.r_[-v['dh']*(h<window[0])[:,None],v['dh']*(h>window[1])[:,None]]
            res=np.r_[v['res'],hs,.4*high.ravel(),.4*circ.ravel(),1e-6*z]
            jac=np.r_[v['jac'],js,.4*((abs(n[::s])*(high>0))[...,None]*M).reshape(-1,self.cols),
                     -.4*((circ>0)[...,None]*M/b[::s,...,None]).reshape(-1,self.cols),1e-6*np.eye(self.cols)]
            cached.update(z=z.copy(),v=(res,jac))
            return res,jac
        o=least_squares(lambda z:both(z)[0],np.zeros(self.cols),jac=lambda z:both(z)[1],
              method='trf',bounds=(-3.4,3.4),max_nfev=steps,ftol=2e-11,gtol=2e-10,xtol=2e-11,x_scale='jac')
        return o.x,o.nfev
    def audit(self,z,window,B):
        v=self.read(z);h=float(np.mean(v['h']));R=v['radial'];Z=h-v['drop']
        rad=np.sqrt(R**2+Z**2);ii=np.unravel_index(np.argmax(rad),rad.shape)
        kap=np.maximum(abs(v['n']),1/v['b']);jj=np.unravel_index(np.argmax(kap),kap.shape)
        # For the two true planar meridians, N_out=(sin(theta)e_r,cos(theta)e_z).
        cloud=[];normals=[]
        for k in (0,1):
            for az in (-1,1):
                for up in (-1,1):
                    pos=np.zeros((len(R)-1,3));nu=pos.copy()
                    pos[:,k]=az*R[1:,k];pos[:,2]=up*Z[1:,k]
                    nu[:,k]=az*np.sin(v['theta'][1:,k]);nu[:,2]=up*np.cos(v['theta'][1:,k])
                    cloud.append(pos);normals.append(nu)
        cloud=np.vstack([*cloud,[0,0,h],[0,0,-h]])
        normals=np.vstack([*normals,[0,0,1],[0,0,-1]])
        # Only interior projections which leave the sector or cross the waist count as geometric failures.
        inner=float(min(R[1:].min(),Z.min()))
        from scipy.spatial import cKDTree
        tree=cKDTree(cloud);clear=[]
        for sign in (-1,1):
            ds,ix=tree.query(cloud+sign*normals/B,k=3);idx=np.arange(len(ds))
            dist=np.min(np.where(ix!=idx[:,None],ds,np.inf),axis=1)
            clear.append(float(dist.min()-1/B))
        return dict(height=h,endpoint_height_difference=v['h'][0]-v['h'][1],five_endpoint_errors=v['res'],
              curvature=kap[jj],curvature_r=self.r[jj[0]],axis=int(jj[1]),max_axis_radius=rad[ii],
              minimum_sector_or_vertical_coordinate=inner,minimum_sample_ball_clearance=clear,
              height_window=window,in_window=window[0]-2e-7<=h<=window[1]+2e-7,
              pole_n_product_minus_K=v['n'][0,0]*v['n'][0,1]-self.K[0])
