"""Refit paid whole-frame Fourier data with one physical covariant-Hessian cost and optional open hard collars."""
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from r938_project_full_registered_tangent_frames_into_complete_clamped_cartesian_positions import RitzProfile,RitzField
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import archive,TAU

class CachedPosition:
    def __init__(self,current):
        self.current=current;self.posed=current.posed
        for name in ('g','sh','r0','pole','pole_normal','height','w','width'):
            setattr(self,name,getattr(current,name))
        self.cache={}
    def base(self,r,u):
        r=np.asarray(r);u=np.asarray(u);key=(r.tobytes(),u.tobytes())
        if key not in self.cache:self.cache[key]=self.current.base(r,u)
        return self.cache[key]

class MultiRitzField(RitzField):
    def __init__(self,current,profiles,cfg):
        super().__init__(current,profiles[0],cfg)
        self.profiles=profiles
        if any(not np.array_equal(q.knots,profiles[0].knots) for q in profiles):
            raise ValueError('Different position bases cannot be mixed by the stored coefficients')
        self.n=len(self.groups)*len(profiles)

def combine(profiles,groups,control):
    control=np.asarray(control).reshape(len(profiles),len(groups))
    c=np.zeros_like(profiles[0].c)
    for i,p in enumerate(profiles):
        for j,group in enumerate(groups):
            c[:,group,:]+=control[i,j]*p.c[:,group,:]
    return RitzProfile(profiles[0].knots,c)

def refit_hessian(paid,g,case,cfg,out,label):
    started=time.perf_counter_ns()
    with np.load(paid,allow_pickle=False) as d:
        knots=d['knots'].copy();r=d['quadrature_r'].copy();y=d['quadrature_y'].copy()
        weight=d['quadrature_weight'].copy();ay=d['source_y_modes'].copy();bu=d['source_u_modes'].copy()
        K0=d['radial_stiffness'].copy();M=d['radial_mass'].copy()
        identity=str(d['metric_sha256']);old=d['coefficients'].copy()
    if identity!=cfg['selected_state']['sha256']:raise ValueError('Paid field uses a different target')
    n=len(knots)-6;basis=BSpline(knots,np.eye(n),5,extrapolate=False)
    free=np.arange(3,n-3);B=basis(r)[:,free];Br=basis(r,nu=1)[:,free];Brr=basis(r,nu=2)[:,free]
    q,qx,_=g.jet(r*r);j,jx,_=g.jjet(r*r)
    P,t,_=g.geometry(r);v=q*np.sqrt(j);vr=2*r*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
    Bs=-v[:,None]*Br;Bss=v[:,None]**2*Brr+(v*vr)[:,None]*Br
    By=P[:,None]*Bs
    # g=ds^2+P^2 du^2, P_s=-t. All three columns are derivatives of this one position.
    # Hess_su=(i*k/P)(Bs+t*B/P), Hess_uu=-k^2*B/P^2-t*Bs/P.
    mixed=Bs+(t/P)[:,None]*B;az=B/P[:,None];connection=t[:,None]*Bs
    def mass(a,b,w=weight):return a.T@(w[:,None]*b)
    Q0=mass(Bss,Bss,weight*P*P)+mass(connection,connection)
    Q2=2*mass(mixed,mixed)+mass(az,connection)+mass(connection,az)
    Q4=mass(az,az)
    quadrature_check=max(float(np.max(abs(mass(By,By)-K0))),float(np.max(abs(mass(B,B)-M))))
    if quadrature_check>1e-8*(1+float(np.max(abs(K0)))):raise ValueError('The archived radial measure changed')
    a,b=case['support']
    if a is None:a=float(np.sqrt(g.cut))
    if b is None:b=1.
    active=np.flatnonzero((knots[free]>=a-2e-15)&(knots[free+6]<=b+2e-15))
    if len(active)<6:raise ValueError('The proposed open hard collars leave insufficient free radial basis')
    actual_support=[float(min(knots[free[active]])),float(max(knots[free[active]+6]))]
    ra=By.T@(weight[:,None]*ay.reshape(len(r),-1));rb=B.T@(weight[:,None]*bu.reshape(len(r),-1))
    nm=ay.shape[1];ra=ra.reshape(len(free),nm,3);rb=rb.reshape(len(free),nm,3)
    alpha=case['angular_weight'];lam=case['hessian_weight']
    if min(alpha,lam)<=0:raise ValueError('Only new positive Hessian-regularized problems are permitted')
    coeff=np.zeros_like(old);rows=[];source_energy=0.;fit_energy=0.;hessian_energy=0.;stationarity=0.
    for k in range(nm):
        Q=Q0+k*k*Q2+k**4*Q4
        H=K0+alpha*k*k*M+lam*Q
        A=H[np.ix_(active,active)];rhs=(ra[:,k]-1j*alpha*k*rb[:,k])[active]
        d=np.sqrt(np.diag(A));factor=cho_factor(A/d[:,None]/d[None,:],lower=True)
        c=(cho_solve(factor,rhs.real/d[:,None])+1j*cho_solve(factor,rhs.imag/d[:,None]))/d[:,None]
        if k==0:c=c.real.astype(complex)
        coeff[free[active],k]=c
        residual=float(np.max(abs(A@c-rhs))/(1+np.max(abs(rhs))))
        stationarity=max(stationarity,residual)
        full=coeff[free,k];dy=By@full-ay[:,k];du=1j*k*(B@full)-bu[:,k]
        mult=TAU*(1 if k==0 else 2)
        before=mult*float(np.sum(weight*np.sum(abs(ay[:,k])**2+alpha*abs(bu[:,k])**2,axis=-1)))
        after=mult*float(np.sum(weight*np.sum(abs(dy)**2+alpha*abs(du)**2,axis=-1)))
        penalty=mult*float(np.vdot(full,Q@full).real)
        if penalty<-1e-8:raise ValueError('The computed full Hessian energy is negative')
        source_energy+=before;fit_energy+=after;hessian_energy+=max(0.,penalty)
        rows.append(dict(mode=k,stationarity=residual,retained_source_energy=before,
                         retained_fit_energy=after,physical_hessian_energy=max(0.,penalty)))
    if stationarity>cfg['ritz_stationarity_tolerance']:raise ValueError('New regularized system did not resolve')
    profile=RitzProfile(knots,coeff)
    # For open collars, support endpoints are simple interior knots and all derivatives through order four vanish there.
    test=np.unique(np.r_[float(np.sqrt(g.cut)),1.,actual_support])
    ends=np.stack([profile(test,nu=k) for k in range(3)])
    endpoint_error=float(np.max(abs(ends)))
    if endpoint_error>2e-10:raise ValueError('The complete open-collar two-jets were not clamped')
    obj=archive(out,label,knots=knots,coefficients=coeff,radial_degree=np.array(5),
        active_basis=free[active],support=np.array(actual_support),angular_weight=np.array(alpha),
        hessian_weight=np.array(lam),hessian_Q0=Q0,hessian_Q2=Q2,hessian_Q4=Q4,
        metric_sha256=np.array(identity),source_object_sha256=np.array(case['source_object_sha256']))
    return profile,dict(object=obj,elapsed_ns=time.perf_counter_ns()-started,source_radial_points=len(r),
        source_angular_count=case['source_angles'],active_radial_basis=len(active),actual_support=actual_support,
        angular_weight=alpha,hessian_weight=lam,old_angular_transforms=0,old_radial_solves=0,
        distinct_new_radial_systems=nm,new_complex_Cartesian_right_sides=3*nm,
        archived_radial_measure_difference=quadrature_check,maximum_stationarity=stationarity,
        complete_support_end_two_jet_error=endpoint_error,retained_source_energy=source_energy,
        retained_fit_energy=fit_energy,physical_hessian_energy=hessian_energy,
        regularized_objective=fit_energy+lam*hessian_energy,mode_reads=rows,
        scope='The stored full material Fourier data are reused without any old angular transform or old solve. '
              'This is one actual clamped position with a full physical covariant-Hessian penalty on its displacement. '
              'The integral energy is sampled; it does not certify actual curvature or the omitted angular tail.')
