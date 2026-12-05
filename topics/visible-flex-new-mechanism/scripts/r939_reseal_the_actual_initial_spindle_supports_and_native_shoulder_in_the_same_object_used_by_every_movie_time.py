"""Install common spatial jets before any later time-dependent map is evaluated."""
from pathlib import Path
from types import MethodType
import json
import numpy as np
from scipy.interpolate import BPoly
import r939_merge_numerically_coincident_spindle_stations_and_rebuild_single_valued_exact_rational_hermite_traces as joined
import r939_replay_every_accepted_ordered_energy_change_on_the_entire_spindle_together_with_both_true_interior_time_deformations as physical
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as original

TAU=2*np.pi
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def hermite(t,k):
    # HERMITE columns correspond to value, first and second derivative at each endpoint.
    return original.root.model.parent.native.hard.HERMITE(t,k)

def quintic(left,right,t,h,order):
    """Endpoint-relative evaluation avoids cancellation between equal large endpoint positions in angular derivatives."""
    t=t.reshape((len(t),)+(1,)*(left[0].ndim-1));h=h.reshape(t.shape)
    f,m,n=left[0],h*left[1],h*h*left[2]
    d=(right[0]-f)-m-n/2;e=h*right[1]-m-n;k=h*h*right[2]-n
    a=10*d-4*e+k/2;b=-15*d+7*e-k;c=6*d-3*e+k/2
    if order==0:return f+t*(m+t*(n/2+t*(a+t*(b+t*c))))
    if order==1:return (m+t*(n+t*(3*a+t*(4*b+t*5*c))))/h
    return (n+t*(6*a+t*(12*b+t*20*c)))/(h*h)

class Native:
    """Biquintic Hermite shoulder. One 3 by 3 array at each physical station/periodic angular knot."""
    def __init__(self,source):
        self.grid=source.grid.copy();self.rad=source.rad.copy();self.first=source.first
        # Source coefficient dimensions are (radial node, descending power index, angular cell, radial derivative, XYZ).
        P=source.polys
        self.nodes=np.stack((P[:,-1],P[:,-2],2*P[:,-3]),axis=2)
        if self.nodes.shape!=(len(self.rad)-self.first,len(self.grid)-1,3,3,3):raise ValueError(('Native tensor shape',self.nodes.shape))
        if self.first!=0:raise ValueError('The material reflection requires the original waist')
        # Node axes are (angular derivative, radial derivative, Cartesian component).
        if (self.nodes[0,:,0,0,2]!=0).any() or (self.nodes[0,:,0,1,:2]!=0).any() or (self.nodes[0,:,0,2,2]!=0).any():
            raise ValueError('The saved position/velocity/acceleration contradict the exact waist reflection')
    def raw(self,s,u):
        s,u=np.broadcast_arrays(np.asarray(s),np.asarray(u));a=self.grid[0];u=a+np.mod(u-a,TAU)
        i=np.clip(np.searchsorted(self.rad,s,side='right')-1,self.first,len(self.rad)-2)
        j=np.clip(np.searchsorted(self.grid,u,side='right')-1,0,len(self.grid)-2)
        j1=(j+1)%(len(self.grid)-1);hs=self.rad[i+1]-self.rad[i];hu=self.grid[j+1]-self.grid[j]
        ts=(s-self.rad[i])/hs;tu=(u-self.grid[j])/hu
        def block(ii,jj):return np.moveaxis(self.nodes[ii-self.first,jj],1,0)
        left=[block(ii,j) for ii in (i,i+1)]
        right=[block(ii,j1) for ii in (i,i+1)]
        def angular(k):
            return [np.moveaxis(quintic(l,r,tu,hu,k),1,0) for l,r in zip(left,right)]
        parts=[angular(k) for k in range(3)]
        return np.stack([quintic(*parts[k],ts,hs,m) for m,k in ORDERS])

class Periodic:
    """One common normalized angular Hermite jet per knot, copied from the right endpoint values."""
    def __init__(self,source):
        self.grid=source.x.copy();c=source.c;n=len(self.grid)-1;h=np.diff(self.grid)
        self.nodes=np.stack((c[0],5*(c[1]-c[0])/h,20*((c[2]-c[1])-(c[1]-c[0]))/(h*h)),axis=1)
        if self.nodes.shape!=(n,3):raise ValueError('Periodic scalar source')
    def __call__(self,u,nu=0):
        u=np.mod(np.asarray(u),TAU);j=np.clip(np.searchsorted(self.grid,u,side='right')-1,0,len(self.grid)-2)
        d=self.grid[j+1]-self.grid[j];t=(u-self.grid[j])/d;scale=np.stack((1+0*d,d,d*d),axis=-1)
        a=self.nodes[j].reshape(-1,3).T;b=self.nodes[(j+1)%len(self.nodes)].reshape(-1,3).T
        return quintic(a,b,t.ravel(),d.ravel(),nu).reshape(t.shape)

def attach(initial,definition):
    outer=initial.world.body
    w=outer.body.s.w;inner=w.inner
    native=w.p.raw.left;shoulder=Native(native)
    native.raw=shoulder.raw
    released=w.support.__self__
    if released.w is not w or len(released.arms)!=4:raise ValueError('Unexpected physical donor topology')
    base=inner.base;base.poly=joined.Shared(definition['meridians'],False)
    # The two raw physical endpoints are supplied by the actual donor evaluators. A positive-width blend makes
    # identity literal on both sides even when a sampled raw endpoint differs slightly from the true donor.
    old=base.support
    left,right=map(float,[base.raw_breaks[0],base.raw_breaks[-1]])
    def corrected(this,z,u):
        H=old(z,u);z=np.asarray(z);u=np.asarray(u)
        for edge,sg,donor in ((left,1,this.p.left),(right,-1,this.p.right)):
            span=2e-4;dist=sg*(z-edge);mask=(dist>0)&(dist<span)
            if not np.any(mask):continue
            D=donor.section(z[mask],u[mask]);t=dist[mask]/span
            eta=t**3*(10+t*(-15+6*t));q=sg*30*t*t*(1-t)**2/span;qq=60*t*(1-t)*(1-2*t)/(span*span)
            v=H[:,mask]-D
            H[:,mask]=D+np.stack((eta*v[0],eta*v[1]+q*v[0],eta*v[2]+2*q*v[1]+qq*v[0],
                                     eta*v[3],eta*v[4]+q*v[3],eta*v[5]))
        return H
    base.support=MethodType(corrected,base)
    for j,f in enumerate(inner.freeze):
        f.poly=joined.Shared(definition[f'angular_{j}'],True)
        f.axes=f.poly(np.array([0.,np.pi/2]))
    for arm in released.arms:
        f=arm.freeze[0];f.poly=Periodic(f.poly);f.axes=f.poly(np.array([0.,np.pi/2]))
        if arm.freeze[1] is not inner.freeze[1] or arm.base is not base:raise ArithmeticError('Shared actual donor lost')
    return w,shoulder

def hard_samples(initial,support,na=192,nr=29):
    """Reevaluate the two true hard material disks; every reported point belongs to its physical disk."""
    p=support.p;u=TAU*np.arange(na)/na;cap=p.raw.right
    z0,a0=np.meshgrid(np.linspace(0,p.lower_material,nr),u,indexing='ij')
    z1,a1=np.meshgrid(np.linspace(0,cap.S*cap.alpha,nr,endpoint=False),u,indexing='ij')
    X=[];N=[]
    for v in (p.raw.left.raw(z0.ravel(),a0.ravel()),cap.intrinsic(z1.ravel(),a1.ravel())):
        norm=np.cross(v[2],v[1]);norm/=np.linalg.norm(norm,axis=1)[:,None]
        X.append(v[0]);N.append(norm)
    X=np.vstack((*X,[0.,0.,cap.H]));N=np.vstack((*N,[0.,0.,1.]))
    layer=initial.world.body
    prior=original.movie.restored.prior
    rigid=prior.phys.hard_transform(X,N,layer.height,layer.post,layer.phase)
    return prior.hard_change(rigid,layer.profile,layer.cap['controls'])

class Movie(physical.Movie):
    def __init__(self,cfg,folder):
        super().__init__(cfg,folder)
        self.definition_path=Path(folder)/cfg['shared_actual_spindle_definition']
        self.support,self.shoulder=attach(self.initial,json.loads(self.definition_path.read_text()))
        H=hard_samples(self.initial,self.support)
        self.initial.hard=H;self.initial.world.hard=H;self.initial.world.body.hard=H
