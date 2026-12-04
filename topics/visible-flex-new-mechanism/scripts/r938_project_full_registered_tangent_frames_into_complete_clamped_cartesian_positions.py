"""Full Cartesian Ritz projections of a registered Gauss frame on one fixed material annulus."""
import json,time,math
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import brentq
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import GlobalForcingField
from r938_integrate_paid_nodal_second_derivatives_into_one_exact_clamped_cartesian_primitive import (
    metric_speed_bounds,physical_bounds,upward)
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import archive,norm,TAU

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

class RitzProfile:
    def __init__(self,knots,coefficients,radial_degree=5):
        self.knots=np.asarray(knots);self.c=np.asarray(coefficients);self.radial_degree=int(radial_degree)
        self.spline=BSpline(self.knots,self.c,self.radial_degree,extrapolate=False)
        self.degree=self.c.shape[-2]-1;self.x=np.unique(self.knots)
        if np.max(abs(self.c[:3]))!=0 or np.max(abs(self.c[-3:]))!=0:
            raise ValueError('The full homogeneous end two-jets were not clamped')
    def __call__(self,r,nu=0):return self.spline(r,nu=nu)
    @classmethod
    def load(cls,path):
        with np.load(path,allow_pickle=False) as f:return cls(f['knots'],f['coefficients'],int(f['radial_degree']))

def exact_direction_bounds(profile,g,groups):
    """Global exact dyadic B-spline/Fourier bounds for every full physical search column."""
    nm=profile.degree+1;bound=[[F(0) for _ in range(nm)] for _ in range(3)]
    for mode in range(nm):
        for dim in range(3):
            for imaginary in (False,True):
                knots=list(map(lambda x:F(float(x)),profile.knots));degree=profile.radial_degree
                v=[F(float(z.imag if imaginary else z.real)) for z in profile.c[:,mode,dim]]
                for derivative in range(3):
                    bound[derivative][mode]+=max(map(abs,v))
                    if derivative==2:break
                    new=[]
                    for i in range(len(v)-1):
                        h=knots[i+degree+1]-knots[i+1]
                        if h<=0:raise ValueError('Nonpositive derivative knot interval')
                        new.append(degree*(v[i+1]-v[i])/h)
                    v=new;degree-=1;knots=knots[1:-1]
    speed,mread=metric_speed_bounds(g);columns=[]
    for modes in groups:
        raw=[sum((F(1 if k==0 else 2)*F(k**a if a else 1)*bound[d][k] for k in modes),F(0)) for d,a in ORD]
        physical=physical_bounds(raw,speed)
        columns.append(dict(modes=list(modes),raw_exact=list(map(str,raw)),physical_exact=list(map(str,physical)),
            physical_upper=list(map(upward,physical))))
    return np.array([row['physical_upper'] for row in columns]).T,dict(columns=columns,metric=mread,
        scope='Exact complete displacement bounds from the dyadic B-spline coefficients and knots, with full Fourier phases. They do not bound the incoming whole surface or certify its actual principal curvature.')

def radial_space(g,cfg):
    a=float(np.sqrt(g.cut));regular=np.linspace(a,1.,cfg['ritz_radial_break_count'])
    breaks=np.unique(np.r_[regular,g.knots]);breaks=breaks[(breaks>=a)&(breaks<=1.)]
    if np.min(np.diff(breaks))<cfg['ritz_minimum_basis_interval']:
        raise ValueError('The proposed independent radial basis has an unresolved short interval')
    degree=5;knots=np.r_[[a]*(degree+1),breaks[1:-1],[1.]*(degree+1)]
    n=len(knots)-degree-1
    return knots,BSpline(knots,np.eye(n),degree,extrapolate=False),breaks

def project_frame(current,frame,cfg,out,label,quadrature,angles):
    start=time.perf_counter_ns();g=current.g;knots,basis,radial_breaks=radial_space(g,cfg)
    # Integration breaks resolve the actual N/U definition, including short scalar turns.
    # They need not become tiny B-spline intervals of the physical position.
    if not hasattr(frame,'_ritz_extra_breaks'):
        extra=[]
        if hasattr(frame,'ranges'):
            for section,a,b in frame.ranges:
                s=frame.base.segments[int(section)]
                rr=frame.F.r_of_y(frame.base.turn[int(section):int(section)+2])
                for q in (a,b):
                    target=s.ta+s.d*q
                    root=brentq(lambda radius:float(g.geometry(np.array([radius]))[1][0])-target,rr[1],rr[0],xtol=5e-15)
                    extra.append(root)
        frame._ritz_extra_breaks=frame.C.coordinate(np.asarray(extra)) if extra else np.array([])
    all_y=np.unique(np.r_[frame.breaks,frame._ritz_extra_breaks,frame.C.coordinate(radial_breaks),0.,frame.T])
    if min(all_y)<-1e-12 or max(all_y)>frame.T+1e-12:raise ValueError('Frame quadrature leaves its material')
    all_y=np.clip(all_y,0,frame.T);all_y=np.unique(all_y)
    z,w=np.polynomial.legendre.leggauss(quadrature)
    half=np.diff(all_y)/2;y=((all_y[:-1]+all_y[1:])[:,None]/2+half[:,None]*z).ravel()
    weight=(half[:,None]*w).ravel()
    r=frame.F.r_of_y(y);P=g.geometry(r)[0];j=g.jjet(r*r)[0]
    B=basis(r)[:,3:-3];By=-r[:,None]*np.sqrt(j)[:,None]*basis(r,nu=1)[:,3:-3]
    modes=cfg['ritz_modes'];nm=modes+1;u=TAU*np.arange(angles)/angles
    if 2*modes+2>=angles:raise ValueError('The new material transform does not resolve retained modes')
    ay=np.empty((len(y),nm,3),complex);bu=np.empty_like(ay);full_energy=0.;mean_period=0.
    for first in range(0,len(y),cfg['ritz_radial_batch']):
        sel=slice(first,min(first+cfg['ritz_radial_batch'],len(y)))
        source=frame.evaluate(y[sel,None],u[None,:]);base=current.base(r[sel],u)
        A=source['Uy']-P[sel,None,None]*base[1];D=source['Uu']-base[2]
        ay[sel]=np.fft.rfft(A,axis=1)[:,:nm]/angles
        bu[sel]=np.fft.rfft(D,axis=1)[:,:nm]/angles
        full_energy+=TAU*float(np.sum(weight[sel]*np.mean(np.sum(A*A+D*D,axis=-1),axis=1)))
        mean_period=max(mean_period,TAU*float(np.max(norm(np.mean(source['Uu'],axis=1)))))
    K0=By.T@(weight[:,None]*By);M=B.T@(weight[:,None]*B)
    ra=By.T@(weight[:,None]*ay.reshape(len(y),-1))
    rb=B.T@(weight[:,None]*bu.reshape(len(y),-1))
    ra=ra.reshape(B.shape[1],nm,3);rb=rb.reshape(B.shape[1],nm,3)
    coeff=np.zeros((len(knots)-6,nm,3),complex);reads=[];retained_energy=0.;projected_energy=0.;max_stationarity=0.
    for k in range(nm):
        H=K0+k*k*M;d=np.sqrt(np.diag(H))
        small=H/d[:,None]/d[None,:];chol=cho_factor(small,lower=True,check_finite=True)
        rhs=ra[:,k]-1j*k*rb[:,k]
        q=(cho_solve(chol,rhs.real/d[:,None])+1j*cho_solve(chol,rhs.imag/d[:,None]))/d[:,None]
        if k==0:q=q.real.astype(complex)
        coeff[3:-3,k]=q
        residual=H@q-rhs;relative=float(np.max(abs(residual))/(1+np.max(abs(rhs))))
        max_stationarity=max(max_stationarity,relative)
        ey=By@q-ay[:,k];eu=1j*k*(B@q)-bu[:,k];mult=TAU*(1 if k==0 else 2)
        before=mult*float(np.sum(weight*np.sum(abs(ay[:,k])**2+abs(bu[:,k])**2,axis=-1)))
        after=mult*float(np.sum(weight*np.sum(abs(ey)**2+abs(eu)**2,axis=-1)))
        retained_energy+=before;projected_energy+=after
        reads.append(dict(mode=k,stationarity_relative=relative,source_energy=before,residual_energy=after,
            minimum_scaled_cholesky_diagonal=float(np.min(np.diag(chol[0])))))
    if max_stationarity>cfg['ritz_stationarity_tolerance']:raise ValueError('The new full Cartesian Ritz projection is unresolved')
    profile=RitzProfile(knots,coeff)
    end=np.stack([profile(radial_breaks[[0,-1]],nu=i) for i in range(3)])
    if np.max(abs(end))!=0:raise ValueError('Nonzero homogeneous complete end jet')
    obj=archive(out,label,knots=knots,coefficients=coeff,radial_degree=np.array(5),
        quadrature_y=y,quadrature_r=r,quadrature_weight=weight,source_y_modes=ay,source_u_modes=bu,
        radial_stiffness=K0,radial_mass=M,integration_breaks=all_y,
        metric_sha256=np.array(cfg['selected_state']['sha256']))
    return profile,dict(object=obj,elapsed_ns=time.perf_counter_ns()-start,radial_basis_functions=B.shape[1],
        quadrature_order=quadrature,angular_count=angles,radial_quadrature_points=len(y),integration_cells=len(all_y)-1,
        new_material_transform_batches=int(np.ceil(len(y)/cfg['ritz_radial_batch'])),
        distinct_positive_definite_radial_systems=nm,complex_Cartesian_right_sides=3*nm,
        full_sampled_source_energy=full_energy,retained_source_energy=retained_energy,
        projected_retained_energy=projected_energy,
        unresolved_sampled_angular_energy=max(0.,full_energy-retained_energy),
        sampled_total_residual_energy=projected_energy+max(0.,full_energy-retained_energy),
        source_maximum_angular_period=mean_period,maximum_stationarity_relative=max_stationarity,
        exact_numeric_end_jet_max=float(np.max(abs(end))),mode_reads=reads,
        scope='This is the finite clamped Cartesian minimizer of the newly computed frame derivative energy in one fixed radial/Fourier space. Every source transform uses the new U minus the actual original full spatial columns. Original higher angular modes and all hard pieces remain in the base. Neither this energy nor its algebraic stationarity asserts isometry, bounded curvature or reach.')

class RitzField(GlobalForcingField):
    def __init__(self,current,profile,cfg):
        self.current=current;self.posed=current.posed
        for key in ('g','sh','r0','pole','pole_normal','height','w','width'):setattr(self,key,getattr(current,key))
        self.degree=profile.degree;self.profiles=[profile]
        self.groups=[tuple(k for k in group if k<=self.degree) for group in cfg['ritz_mode_groups']]
        self.groups=[g for g in self.groups if g]
        if sorted(k for group in self.groups for k in group)!=list(range(self.degree+1)):
            raise ValueError('The actual Ritz angular groups do not form a partition')
        self.n=len(self.groups);self.traces=None;self.cfg=cfg;self.breaks=profile.x
    def base(self,r,u):return self.current.base(r,u)
