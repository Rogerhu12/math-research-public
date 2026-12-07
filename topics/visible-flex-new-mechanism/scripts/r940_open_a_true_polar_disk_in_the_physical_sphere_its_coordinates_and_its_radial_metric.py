"""True polar F/Q freedom and radial metric modes fixing the polar two-jet.

The material mask uses the UNSATURATED stereographic radius from the original
positive-cap cache.  Its new jets vanish through order two at each actual pole.
The extra log-density modes begin at rho**4; a rho**2 mode would change the
intrinsic polar curvature despite a fixed physical polar two-jet.
"""
import os
import numpy as np
from free_hard_modulus import FreeModulusHardLockedRadial
from released_spindle_caps import _product as mul, _unary as unary

def one(a):
    v=np.zeros_like(a);v[...,0]=1.
    return v

def reciprocal(a):
    x=1/a[...,0]
    return unary(a,x,-x*x,2*x**3)

def sine(a):
    x=a[...,0]
    return unary(a,np.sin(x),np.cos(x),-np.sin(x))

def cosine(a):
    x=a[...,0]
    return unary(a,np.cos(x),-np.sin(x),-np.cos(x))

def true_polar_square(latitude,longitude,R):
    """The actual original material radius, with all six native derivatives."""
    c=cosine(latitude)
    d=2*float(R)*reciprocal(one(c)+mul(c,cosine(longitude)))
    x=mul(d,mul(c,sine(longitude)))
    z=mul(d,sine(latitude))
    return mul(x,x)+mul(z,z)

def polar_polynomials(u,powers=(2,3,4)):
    x=np.asarray(u,float)
    active=(x>=0)&(x<1)
    v=np.clip(x,0,1);w=1-v
    values=[];first=[];second=[]
    for j in powers:
        if int(j)!=j or j<2:raise ValueError("Polar curvature locking requires integral powers >=2")
        j=int(j);p=j/(j+6.)
        normalization=1/(p**j*(1-p)**6)
        a=normalization*v**j*w**6
        b=normalization*(j*v**(j-1)*w**6-6*v**j*w**5)
        c=normalization*(j*(j-1)*v**(j-2)*w**6-12*j*v**(j-1)*w**5+30*v**j*w**4)
        values.append(np.where(active,a,0.))
        first.append(np.where(active,b,0.))
        second.append(np.where(active,c,0.))
    return np.stack(values,axis=-1),np.stack(first,axis=-1),np.stack(second,axis=-1)

class PolarAtlas:
    def __init__(self,base,updates):
        self.base=base;self.updates=updates
        keys=list(base.files) if hasattr(base,"files") else list(base)
        self.files=list(dict.fromkeys(keys+list(updates)))
    def __getitem__(self,key):
        return self.updates[key] if key in self.updates else self.base[key]
    def __contains__(self,key):return key in self.files

def open_polar_atlas(atlas,cache,support_radius=.60):
    """Add only a genuine polar material freedom, retaining the old soft mask."""
    src=np.load(cache) if isinstance(cache,(str,bytes,os.PathLike)) else cache
    stations=int(src["all_station_count"])
    ids=np.asarray(src["spindle_station_ids"],dtype=np.int64)
    rr=true_polar_square(np.asarray(src["material_latitude_six"],float),
                         np.asarray(src["material_longitude_six"],float),float(src["spindle_R"]))
    radius=float(support_radius)
    if not (0<radius<.64):raise ValueError("The new free polar disk must remain inside the original .64 hard cap")
    u=rr/(radius*radius)
    value,first,second=polar_polynomials(u[:,0],(2,))
    local=unary(u,value[:,0],first[:,0],second[:,0])
    polar=np.zeros((stations,6,1));polar[ids,:,0]=local
    rho2=np.full(stations,np.inf);rho2[ids]=rr[:,0]
    raw=np.asarray(atlas["pre_polar_soft_mask_six_global_rows"]
            if "pre_polar_soft_mask_six_global_rows" in atlas
            else atlas["soft_mask_six_global_rows"],float)
    shape=np.asarray(atlas["Q_six_global_rows"]).shape[:2]
    if raw.shape==(*shape,6):raw=raw[...,None]
    if raw.shape!=(*shape,6,1):raise ValueError(("Expected the retained full two-jet soft mask",raw.shape,shape))
    old=np.concatenate([raw.reshape(-1,6,1),np.zeros((2,6,1))])
    if old.shape!=polar.shape:raise ValueError("The real cap and retained sphere station orders differ")
    combined=old+polar-mul(old[...,0],polar[...,0])[...,None]
    pole_error=float(np.max(abs(polar[-2:]),initial=0))
    outside_error=float(np.max(abs(polar[rho2>=radius*radius]),initial=0))
    if pole_error>1e-14 or outside_error!=0:
        raise ArithmeticError(("The new polar mask does not retain its literal pole/outer jets",pole_error,outside_error))
    newly_free=np.all(old==0,axis=(1,2))&np.any(polar!=0,axis=(1,2))
    if not np.any(newly_free):raise ArithmeticError("No previously hard polar material was released")
    updates=dict(soft_mask_six_global_rows=combined[:-2].reshape(*shape,6,1),
        soft_mask_pole_six=combined[-2:],
        pre_polar_soft_mask_six_global_rows=raw,
        polar_mask_support_radius=np.array(radius))
    report=dict(support_radius=radius,old_hard_stations_released=int(np.sum(newly_free)),
        actual_polar_mask_station_count=int(np.sum(np.any(polar!=0,axis=(1,2)))),
        maximum_new_pole_six_jet=pole_error,maximum_new_outer_six_jet=outside_error,
        original_unsaturated_material_radius=True,
        old_material_mask_preserved_outside_polar_disk=True)
    return PolarAtlas(atlas,updates),polar,rho2,report

class PolarFreeModulusRadial:
    """Composition preserves the old modulus column as the FINAL coefficient.

    Coefficients: [old internal spline increments, new polar increments, alpha].
    Stored polar coefficients are absolute; restarting from a real saved sphere
    does not erase previous polar metric changes.
    """
    def __init__(self,period,atlas,support_radius=.60,powers=(2,3,4)):
        self.inner=FreeModulusHardLockedRadial(period,atlas)
        self.internal_count=self.inner.internal_count
        self.powers=tuple(int(j) for j in powers);self.polar_count=len(self.powers)
        self.count=self.inner.count+self.polar_count
        self.support_radius=float(support_radius)
        if not (0<self.support_radius<.64):raise ValueError("Invalid true polar radius")
        self.polar_base=np.asarray(atlas["polar_density_coefficients"] if "polar_density_coefficients" in atlas
                                  else np.zeros(self.polar_count),float)
        if self.polar_base.shape!=(self.polar_count,):raise ValueError("The actual polar coefficient count changed")
        if "polar_density_powers" in atlas and tuple(np.asarray(atlas["polar_density_powers"],int))!=self.powers:
            raise ValueError("Cannot silently change the stored polar density basis")
        if "polar_density_support_radius" in atlas and float(atlas["polar_density_support_radius"])!=self.support_radius:
            raise ValueError("Cannot silently change the stored polar density radius")
    def __getattr__(self,name):return getattr(self.inner,name)
    def split(self,coeff):
        a=np.asarray(coeff,float)
        if a.shape!=(self.count,):raise ValueError("Incorrect complete polar/internal/modulus coefficient vector")
        old=np.r_[a[:self.internal_count],a[-1]]
        polar=self.polar_base+a[self.internal_count:-1]
        return old,polar
    def snapshot(self,coeff):
        old,polar=self.split(coeff);result=self.inner.snapshot(old)
        result.update(polar_density_coefficients=polar.copy(),
                      polar_density_powers=np.array(self.powers,dtype=np.int64),
                      polar_density_support_radius=self.support_radius)
        return result
    def _values(self,z,coeff,second):
        old,polar=self.split(coeff)
        base=self.inner.evaluate_second(z,old) if second else self.inner.evaluate(z,old)
        h,hz,design=base[:3]
        signed=np.asarray(z,float);r=np.clip(abs(signed),0,1);sg=np.sign(signed)
        c=self.reference_c*np.exp(old[-1])
        factor=c*c/(self.support_radius*self.support_radius)
        u=factor*(1-r)/(1+r)
        uz=-sg*2*factor/(1+r)**2
        uzz=4*factor/(1+r)**3
        B,Bu,Buu=polar_polynomials(u,self.powers)
        # B=0 on an open equatorial neighborhood: the abs(z) seam contributes
        # no hidden distributional derivative.
        h=h+B@polar;hz=hz+(Bu@polar)*uz
        D=np.concatenate([design[...,:-1],B,
             (design[...,-1]+2*u*(Bu@polar))[...,None]],axis=-1)
        result=(h,hz,D)
        if second:
            hzz=base[3]+(Buu@polar)*uz*uz+(Bu@polar)*uzz
            return result+(hzz,)
        return result
    def evaluate(self,z,coeff=None):
        if coeff is None:coeff=np.zeros(self.count)
        return self._values(z,coeff,False)
    def evaluate_second(self,z,coeff=None):
        if coeff is None:coeff=np.zeros(self.count)
        return self._values(z,coeff,True)

def audit_new_polar_kernel(radial):
    """Independent real-coordinate and nonzero-parameter tests of the NEW kernel."""
    from released_darboux_caps import sphere_angles
    r=radial.support_radius
    points=np.array([[0.,0.],[.13,.17],[.31,-.19],[r,0.],
                     [r/np.sqrt(2),r/np.sqrt(2)],[r+.02,0.]])
    x=np.zeros((len(points),6));z=x.copy()
    x[:,0]=points[:,0];x[:,1]=1.;z[:,0]=points[:,1];z[:,2]=1.
    la,th=sphere_angles(x,z)
    actual=true_polar_square(la,th,radial.R)
    want=mul(x,x)+mul(z,z)
    radius_error=float(np.max(abs(actual-want)))
    u=actual/(r*r);B,B1,B2=polar_polynomials(u[:,0],(2,))
    six=unary(u,B[:,0],B1[:,0],B2[:,0])
    def raw_value(p):
        uu=np.sum(p*p,axis=-1)/(r*r)
        pp=2/8
        return np.where(uu<1,uu**2*(1-uu)**6/(pp**2*(1-pp)**6),0.)
    fd=[]
    for step in (2e-4,7e-5,2e-5):
        e1=np.array([step,0.]);e2=np.array([0.,step])
        center=raw_value(points)
        direct=np.stack([center,
            (raw_value(points+e1)-raw_value(points-e1))/(2*step),
            (raw_value(points+e2)-raw_value(points-e2))/(2*step),
            (raw_value(points+e1)-2*center+raw_value(points-e1))/step**2,
            (raw_value(points+e1+e2)-raw_value(points+e1-e2)-raw_value(points-e1+e2)+raw_value(points-e1-e2))/(4*step**2),
            (raw_value(points+e2)-2*center+raw_value(points-e2))/step**2],axis=1)
        fd.append(dict(step=step,maximum_absolute_six_error=float(np.max(abs(direct-six)))))
    a=np.zeros(radial.count);a[radial.internal_count:-1]=np.array([.02,-.015,.007])[:radial.polar_count];a[-1]=.023
    rho=np.r_[0.,np.linspace(.05,.58,37),.60,.64,.75]
    c=radial.reference_c*np.exp(a[-1])
    zz=(c*c-rho*rho)/(c*c+rho*rho)
    zz=np.r_[zz,-zz]
    h,hz,D,hzz=radial.evaluate_second(zz,a)
    direction=np.sin(np.arange(radial.count)+.41)/np.sqrt(radial.count)
    fd_parameter=[]
    for step in (2e-5,5e-6):
        hp=radial.evaluate(zz,a+step*direction)[0]
        hm=radial.evaluate(zz,a-step*direction)[0]
        fd_parameter.append(dict(step=step,maximum_absolute_error=float(np.max(abs((hp-hm)/(2*step)-D@direction)))))
    at_pole=np.isclose(abs(zz),1.,atol=0.,rtol=0.)
    polar_pole=float(np.max(abs(D[at_pole,radial.internal_count:-1]),initial=0))
    old,_=radial.split(a);base=radial.inner.evaluate_second(zz,old)
    polar_hz=float(np.max(abs(hz[at_pole]-base[1][at_pole]),initial=0))
    if radius_error>1e-12 or min(v["maximum_absolute_six_error"] for v in fd)>2e-4:
        raise ArithmeticError(("The true polar spatial kernel audit failed",radius_error,fd))
    if min(v["maximum_absolute_error"] for v in fd_parameter)>2e-7 or polar_pole!=0 or polar_hz!=0:
        raise ArithmeticError(("The new radial/modulus derivative or polar curvature lock failed",fd_parameter,polar_pole,polar_hz))
    return dict(true_unsaturated_radius_six_error=radius_error,spatial_centered_differences=fd,
                nonzero_polar_and_modulus_parameter_differences=fd_parameter,
                polar_metric_value_and_latitude_derivative_unchanged=True,
                old_harmonic_and_cap_solves_repeated=False)
