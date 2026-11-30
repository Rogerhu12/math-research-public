"""Three-chart finite C2 sphere, using derivatives of its stored Cartesian polynomial/Fourier field."""
from collections import OrderedDict
import jax
import numpy as np
from r1070_clamped_spatial_ray_model import RayEngine,all_rays
import r1067_rigid_mast_and_fixed_housing as cap
from r1070_poisson_clock_and_bishop_frame import A,B,WIDTH,TAU,zrot

COMPILED=jax.jit(all_rays)
FACTS=("endpoint_cartesian_norm","least_physical_covariance","minimum_density","max_multiplier",
       "native_clock_correction","initial_clock_correction","positive_reference_density",
       "actual_mean_residual","radial_speed_relative","inverse_primitive_residual","max_endpoint_hermite_coefficient","finite_anchor_margin","full_direction_freedom","fallback_covariance_radius")

def native_jets(donor,r,q,alpha):
    r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float))
    un,ind=np.unique(r,return_inverse=True);ind=ind.reshape(r.shape)
    s,v,b=(t[ind] for t in donor.frame(un))
    pp=q-alpha
    e=np.stack((np.cos(pp),np.sin(pp),np.zeros_like(pp)),-1)
    es=np.stack((-np.sin(pp),np.cos(pp),np.zeros_like(pp)),-1)
    def act(m,x):return np.einsum("...ij,...j->...i",m,x)
    rr=r[...,None]
    p=rr*act(s,e);f=act(s,e)+rr*act(v,e);fq=rr*act(s,es)
    ff=2*act(v,e)+rr*act(b,e);ffq=act(s,es)+rr*act(v,es)
    return np.einsum("ij,...kj->...ki",zrot(alpha),np.stack((p,f,fq,ff,ffq,-p),axis=-2))

class PeriodicField:
    def __init__(self,ray_jet):
        # ray_jet uses normalized radial y and genuine Cartesian position/two radial jets.
        t=np.asarray(ray_jet)[:,:,[0,1,3],:]
        self.n=len(t);self.nr=t.shape[1]-1
        a=np.fft.rfft(t,axis=0)/self.n
        h=1/self.nr
        c0=a[:,:-1,0];c1=h*a[:,:-1,1];c2=.5*h*h*a[:,:-1,2]
        aa=a[:,1:,0]-c0-c1-c2
        bb=h*a[:,1:,1]-c1-2*c2;cc=h*h*a[:,1:,2]-2*c2
        self.c=np.stack((c0,c1,c2,10*aa-4*bb+.5*cc,-15*aa+7*bb-cc,6*aa-3*bb+.5*cc),axis=0)
        self.k=np.arange(a.shape[0])
        self.weight=np.full(a.shape[0],2.);self.weight[0]=1.
        if self.n%2==0:self.weight[-1]=1.
    def read(self,y,q):
        y,q=np.broadcast_arrays(np.asarray(y,float),np.asarray(q,float));shape=y.shape
        y=np.clip(y.ravel(),0,1);q=q.ravel()
        ix=np.clip(np.floor(y*self.nr).astype(int),0,self.nr-1)
        z=y*self.nr-ix
        coeff=self.c[:,:,ix,:]
        expo=np.exp(1j*q[:,None]*self.k[None,:])*self.weight
        result=[]
        for dr,ds in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            power=np.stack([np.zeros_like(z) if k<dr else
                (1 if dr==0 else k if dr==1 else k*(k-1))*z**(k-dr)*self.nr**dr
                for k in range(6)],axis=0)
            freq=expo*(1j*self.k)**ds
            cart=np.einsum("dn,dfni,nf->ni",power,coeff,freq,optimize=True).real
            result.append(cart)
        return np.stack(result,axis=-2).reshape(shape+(6,3))


class World:
    def __init__(self,donor,d,z,level,precision):
        self.donor=donor;self.d=d;self.z=np.asarray(z,dtype=float).copy();self.level=level
        self.z.flags.writeable=False
        self.precision=dict(precision);self.cache=OrderedDict()
        self.y=np.linspace(0,1,int(precision["profile"])+1)
        self.engine=RayEngine(donor,d,int(precision["density"]),int(precision["angular"]),
                              self.y,int(precision["anchors"]))
    def phase(self,alpha):
        key=float(alpha)
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        c,r,a,y,w,l,h=self.engine.inputs
        raw,f=COMPILED(c,self.z,r,a,key,y,w,l,h)
        raw=np.asarray(raw);f=dict(zip(FACTS,map(float,np.asarray(f))))
        if not np.all(np.isfinite(raw)) or not np.all(np.isfinite(list(f.values()))):
            raise ArithmeticError("nonfinite actual closed-density ray field")
        if f["least_physical_covariance"]<=0 or f["minimum_density"]<=0 or f["endpoint_cartesian_norm"]>5e-8:
            raise ArithmeticError("actual three-vector entropy domain failed: "+str(f))
        ang=TAU*np.arange(self.engine.nq)/self.engine.nq
        init=native_jets(self.donor,A+WIDTH*self.y[None,:],ang[:,None],key)
        init[...,[1,4],:]*=WIDTH;init[...,3,:]*=WIDTH**2
        rem=raw-init
        # Only the spatial correction is interpolated. The base at phase zero and the
        # rotation of its native two-jet are the identical finite continuous donor at every level.
        if key==0:rem.fill(0.)
        rem[:,[0,-1],:,:]=0.
        value=(PeriodicField(rem),f)
        self.cache[key]=value
        while len(self.cache)>75:self.cache.popitem(last=False)
        return value
    def active(self,r,q,alpha):
        if float(alpha)==0.:return native_jets(self.donor,r,q,0.)
        r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float));sh=r.shape
        f=self.phase(alpha)[0];rv=r.ravel();qv=q.ravel()
        chunks=[f.read((rv[i:i+448]-A)/WIDTH,qv[i:i+448]) for i in range(0,len(rv),448)]
        j=np.concatenate(chunks).reshape(sh+(6,3))
        j[...,1,:]/=WIDTH;j[...,3,:]/=WIDTH**2;j[...,4,:]/=WIDTH
        return j+native_jets(self.donor,r,q,alpha)
    def top(self,u,q,alpha):
        u,q=np.broadcast_arrays(np.asarray(u,float),np.asarray(q,float));sh=u.shape
        u=u.ravel();q=q.ravel();j=np.empty((len(q),6,3))
        inside=u<cap.TOP_JOIN
        if np.any(inside):j[inside]=cap.mast(u[inside],q[inside],self.donor.inner_frame(alpha))
        if np.any(~inside):
            v=self.active(cap.active_radius(u[~inside]),q[~inside],alpha)
            v[:,1]*=cap.TOP_SCALE;v[:,3]*=cap.TOP_SCALE**2;v[:,4]*=cap.TOP_SCALE
            j[~inside]=v
        return j.reshape(sh+(6,3))
    def side(self,u,q,alpha):
        return cap.side(u,q)
    def bottom(self,u,q,alpha):
        return cap.bottom(u,q)
    def landmark_parameters(self):
        return cap.landmarks()
    def grip_pair(self,alpha):
        return cap.grip_pair()
    def tip(self,alpha):
        return cap.tip(self.donor.inner_frame(alpha))
    def joins(self,q,alpha):
        q=np.atleast_1d(q);inner=self.active(np.full_like(q,A),q,alpha)
        outer=self.active(np.full_like(q,B),q,alpha)
        mast=cap.mast(np.full_like(q,cap.TOP_JOIN),q,self.donor.inner_frame(alpha))
        mast[:,1]/=cap.TOP_SCALE;mast[:,3]/=cap.TOP_SCALE**2;mast[:,4]/=cap.TOP_SCALE
        # The housing roof starts with its true radial straight extension. Compare at the common
        # physical distance coordinate independently of the fixed side's fractional coordinate.
        j=np.zeros_like(outer);e=np.stack((np.cos(q),np.sin(q),q*0),-1)
        es=np.stack((-np.sin(q),np.cos(q),q*0),-1)
        j[:,0]=B*e;j[:,1]=e;j[:,2]=B*es;j[:,4]=es;j[:,5]=-B*e
        low=cap.side(np.ones_like(q),q);fl=cap.bottom(np.ones_like(q),q)
        return dict(inner_mast_all_six=np.max(np.linalg.norm(inner-mast,axis=-1),axis=0).tolist(),
                    outer_roof_all_six=np.max(np.linalg.norm(outer-j,axis=-1),axis=0).tolist(),
                    side_floor_shared_position=float(np.max(np.linalg.norm(low[:,0]-fl[:,0],axis=-1))),
                    actual_moment=self.phase(alpha)[1])
    def continuous_bounds(self,alpha=None):
        source=self.donor
        if not hasattr(source,"mast_support"):
            bern=source.coeff;dx=WIDTH/bern.shape[1]
            low=np.min(np.linalg.norm(bern[0],axis=-1)-np.max(np.linalg.norm(bern-bern[:1],axis=-1),axis=0))
            if low<=0:raise ArithmeticError("actual quaternion Bernstein interval includes zero")
            der=np.max(np.linalg.norm(5*np.diff(bern,axis=0)/dx,axis=-1))
            rr=np.linspace(A,B,4097);rot=source.frame(rr)[0]
            height=np.max(rr*np.linalg.norm(rot[:,2,:2],axis=1))+(1+2*B*der/low)*(rr[1]-rr[0])/2
            rad=5.21;vh=max(2.002,float(height));sine=np.linalg.norm(source.inner[:2,2])
            cosine=source.inner[2,2];H=10.8
            diam=max(2*np.hypot(rad,vh),np.sqrt(H*H+rad*rad+vh*vh+2*H*(rad*sine+vh*cosine))+.55)
            held=min(H*2*sine*cosine-.009,H*cosine-.55-vh)
            source.mast_support=dict(initial_active_height_upper=float(height),quaternion_norm_lower=float(low),
                quaternion_derivative_upper=float(der),actual_initial_diameter_upper=float(diam),
                crown_to_entire_initial_image_lower=float(held),held_ratio_lower=float(held/diam),
                grip_ratio_lower=float(np.linalg.norm(np.diff(cap.grip_pair(),axis=0))/diam))
        return dict(**source.mast_support,zero_change=bool(np.all(self.z==0)),
            rigorous_analytic_reference="R1067",unchanged_F0_and_mast=True,
            certified_nonzero_word_reach=None,global_finite_field_embedding=None,
            scope="Continuum geometry inequalities evaluated in binary64 for the fixed represented initial frame and rigid crown. Nonzero-word geometry and signed balls are paid separately.")
