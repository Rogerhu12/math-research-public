"""A positive radial material map fitted to true meridian lengths at fixed material angles."""
from fractions import Fraction
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import BSpline
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh
from r937_global_cartesian_and_retained_peak_columns_at_one_material_state import Registered


def angular(p,freq,sine,order):
    phase=p[:,None]*freq+order*(np.pi/2)
    return np.where(sine,np.sin(phase),np.cos(phase))*freq**order


class Meridian:
    """The map sends a new material label into the old material domain on the same angular ray."""
    def __init__(self,left,right,knots,co):
        self.left,self.right=float(left),float(right)
        self.span=self.right-self.left
        self.knots=np.asarray(knots,float); self.co=np.asarray(co,float)
        self.sp=BSpline(self.knots,np.pad(self.co,((4,4),(0,0))),3,extrapolate=False)
        n=self.co.shape[1]//2
        if self.co.shape!=(len(self.knots)-12,2*n+1) or not np.isfinite(self.co).all():
            raise ValueError('invalid meridian coefficients')
        self.freq=np.r_[0,np.repeat(np.arange(1,n+1),2)]
        self.sine=np.r_[False,np.tile([False,True],n)]
        q=Fraction.from_float
        knots=[q(float(x)) for x in self.knots]
        ctrl=[[q(float(x)) for x in v] for v in np.pad(self.co,((4,4),(0,0)))]
        bounds=[Fraction(1)]
        for i in range(len(ctrl)-1):
            h=knots[i+4]-knots[i+1]
            if h<=0:raise ValueError('unsupported knot multiplicity')
            row=[3*(v-u)/h for u,v in zip(ctrl[i],ctrl[i+1],strict=True)]
            bounds.append(1+row[0]-sum(abs(z) for z in row[1:]))
        self.floor=min(bounds)
        if self.floor<=0:raise ValueError('full angular derivative controls do not certify a positive radial map')
        self.moving=bool(np.any(self.co))

    def at(self,t,p):
        t,p=np.broadcast_arrays(t,p);t=t.ravel();p=p.ravel()
        coord=np.column_stack((t,p));J=np.broadcast_to(np.eye(2),(len(t),2,2)).copy()
        H=np.zeros((len(t),2,2,2))
        inner=(t>self.left)&(t<self.right)
        if self.moving and np.any(inner):
            x=(t[inner]-self.left)/self.span
            r=[self.sp(x,nu=i) for i in range(3)]
            v=[angular(p[inner],self.freq,self.sine,j) for j in range(3)]
            d=lambda i,j:np.einsum('nm,nm->n',r[i],v[j])*self.span**(1-i)
            coord[inner,0]+=d(0,0)
            J[inner,0,0]+=d(1,0);J[inner,0,1]=d(0,1)
            H[inner,0,0,0]=d(2,0);H[inner,0,0,1]=H[inner,0,1,0]=d(1,1);H[inner,0,1,1]=d(0,2)
        return coord,J,H

    def scaled(self,s):
        return Meridian(self.left,self.right,self.knots,self.co*s)


class Family:
    def __init__(self,space,original,warp):
        self.reader=Registered(space,original);self.w=space.w;self.cap=space.cap;self.warp=warp
    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape
        dst,J,H=self.warp.at(t,p);Z=self.reader.field(*dst.T)
        return push(Z,J,H,0.).reshape(*shape,6,3)


def fit(space,C,M,fraction,modes=5,points=32):
    left=LEFT;right=LEFT+SPAN*fraction;reader=Registered(space,C);width=right-left
    tags=np.asarray([float(z) for z in mesh() if left<float(z)<right])
    x=np.unique(np.clip(np.r_[0.,1.,np.linspace(0,1,81),np.geomspace(.001,1,37),
                        (tags-left)/width,(.051875-left)/width],0.,1.))
    # Only the numerical starting curve uses these arclength integrals. The actual
    # registered field is the globally positive spline below, with exact hard jets.
    x=np.r_[x[0],x[1:-1][(np.diff(x)[:-1]>1.e-11)&(1-x[1:-1]>1.e-11)],x[-1]]
    t=left+width*x;angles=2*np.pi*np.arange(points)/points
    tt,pp=np.meshgrid(t,angles,indexing='ij')
    speed=np.linalg.norm(reader.field(tt,pp)[:,:,1],axis=-1)
    want=np.sqrt(M.matrix(t,True)[0][:,0,0])
    B=cumulative_trapezoid(speed,t,axis=0,initial=0.)
    A=cumulative_trapezoid(want,t,initial=0.)
    if not np.isfinite(B).all() or np.any(np.diff(B,axis=0)<=0) or np.any(np.diff(A)<=0):
        raise ArithmeticError('unresolved sampled meridian speed')
    target=np.column_stack([np.interp(A*B[-1,j]/A[-1],B[:,j],x)-x for j in range(points)])
    breaks=np.unique(np.r_[np.linspace(0,1,15),.0015,.004,.009,.016,.026,.04,.064,.1,.15,.22,.88,.94,.975,.99,.997])
    knots=np.r_[[0.]*3,breaks,[1.]*3];n=len(knots)-4
    radial=BSpline(knots,np.eye(n)[:,4:-4],3)(x)
    freq=np.r_[0,np.repeat(np.arange(1,modes+1),2)]
    sine=np.r_[False,np.tile([False,True],modes)]
    fourier=angular(angles,freq,sine,0)
    harmonics=np.linalg.lstsq(fourier,target.T,rcond=1.e-11)[0].T
    co=np.linalg.lstsq(radial,harmonics,rcond=1.e-9)[0]
    return left,right,knots,co,dict(physical_lengths=B[-1].tolist(),original_fixed_length=float(A[-1]),
                                    flattening_only_the_radial_diagonal=True,fitted_radius_interval=[left,right])


def map_check(space,C,warp):
    reader=Family(space,C,warp)
    t=warp.left+warp.span*np.array([.0027,.0082,.0173,.0381,.0703,.16,.34,.58,.81,.942,.989])
    p=2*np.pi*np.array([.04,.67,.18,.42,.81,.09,.32,.66,.843,.147,.53])
    Z=reader.field(t,p);results=[]
    for seed in (9374301,9374307):
        v=np.random.default_rng(seed).normal(size=(len(t),2));v[:,0]*=warp.span
        first=np.einsum('ni,nic->nc',v,Z[:,1:3])
        second=v[:,:1]**2*Z[:,3]+2*v[:,:1]*v[:,1:]*Z[:,4]+v[:,1:]**2*Z[:,5]
        rows=[]
        for h in (1.e-5,2.e-6,5.e-7):
            l=reader.field(t-h*v[:,0],p-h*v[:,1]);r=reader.field(t+h*v[:,0],p+h*v[:,1])
            d=(r[:,0]-l[:,0])/(2*h);dd=np.einsum('ni,nic->nc',v,r[:,1:3]-l[:,1:3])/(2*h)
            rows.append([float(np.linalg.norm(z-y)/max(1.,np.linalg.norm(y))) for z,y in ((d,first),(dd,second))])
        results.append(dict(seed=seed,errors=rows,passed=min(max(z) for z in rows)<3.e-4))
    return results
