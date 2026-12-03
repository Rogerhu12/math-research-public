"""Source half-grid assembly and complete angular-union fixed-section stability on a saved fold field."""
from copy import copy
import numpy as np
from scipy.linalg import eigh
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from fold_source_blocks_4f20805d import tiles
from amplitude_radial_equilibrium_4f20805d import digest


def half_section(quadrature,x,D,lift,old_w,guard):
    """All physical coordinates and both signs; Hessian and SI conversions follow the native operator."""
    dim=len(x)
    fixed=D.shape[1]
    v=np.arange(1,fixed+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    Z/=np.linalg.norm(Z,axis=0)
    probes=D@Z
    acc=dict(H=np.zeros((dim,dim)),force=np.zeros(dim),force_bend=np.zeros(dim),
             totals=np.array([0.,0.,np.inf,0.]),strain=np.zeros(3),probe_fd=np.zeros((dim,2)),old_w_action=np.zeros(dim),old_w_works=np.zeros(3))
    def update(acc,s,j0,sign,blocks):
        base=copy(s)
        y=s.jets(x)
        base.jets=lambda _:y
        full,grad=base.energy_gradient(x)
        bend=copy(base)
        bend.Cm=0.
        eb,gb=bend.energy_gradient(x)
        acc['totals'][0]+=full
        acc['totals'][1]+=eb
        acc['force']+=grad
        acc['force_bend']+=gb
        _,jac,eps,curv=base.forms_at(y)
        acc['totals'][2]=min(acc['totals'][2],float(np.min(jac/j0)))
        for i,v in enumerate((eps,eps-sign*s.h*curv/2,eps+sign*s.h*curv/2)):
            a,b,c=v
            mean=.5*(s.s.ai[0]*a+2*s.s.ai[1]*b+s.s.ai[2]*c)
            radius=np.sqrt(np.maximum(0.,mean**2-s.s.detai*(a*c-b*b)))
            acc['strain'][i]=max(acc['strain'][i],float(np.max(abs(mean)+radius)))
        local=cartesian_tangent(base,x)
        probe=probes[:,blocks%2]
        direct=base.hessian_action(x)(probe)
        err=np.linalg.norm(local@probe-direct)/max(np.linalg.norm(direct),np.finfo(float).tiny)
        if not np.isfinite(err) or err>2e-8:
            raise ValueError(f'Local analytic tangent disagrees with native HVP in block {blocks}: {err}')
        acc['totals'][3]=max(acc['totals'][3],float(err))
        acc['H']+=local
        old_action=base.hessian_action(x)(old_w)
        work=float(old_w@old_action)
        acc['old_w_action']+=old_action
        acc['old_w_works']+=np.array([max(work,0.),min(work,0.),abs(work)])
        for k,vector in enumerate(probes.T):
            step=1e-4
            acc['probe_fd'][:,k]+=(s.energy_gradient(x+step*vector)[1]-s.energy_gradient(x-step*vector)[1])/(2*step)
    return tiles(quadrature,'full_section',x,(D,lift,old_w),acc,guard,update)


def probes_for(D):
    v=np.arange(1,D.shape[1]+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    return Z/np.linalg.norm(Z,axis=0)


def directional_probes(quadrature,x,directions,steps,phase,guard,include_hvp):
    dim,n=directions.shape
    acc=dict(values=np.zeros((dim,n,len(steps))),analytic=np.zeros((dim,n)))
    def update(acc,block,j0,sign,i):
        for j,v in enumerate(directions.T):
            if include_hvp:
                acc['analytic'][:,j]+=block.hessian_action(x)(v)
            for k,t in enumerate(steps):
                acc['values'][:,j,k]+=(block.energy_gradient(x+t*v)[1]-block.energy_gradient(x-t*v)[1])/(2*t)
    return tiles(quadrature,phase,x,(directions,np.asarray(steps)),acc,guard,update)[0]


def validate(data,D,Z):
    H=data['H']
    red=D.T@H@D
    skew=float(np.linalg.norm(red-red.T)/max(1.,np.linalg.norm(red)))
    action=red@Z
    fd=np.linalg.norm(action-D.T@data['probe_fd'],axis=0)/np.maximum(np.linalg.norm(action,axis=0),1.)
    minarea=data['totals'][2]
    block_error=float(data['totals'][3])
    good=np.isfinite(H).all() and minarea>0 and skew<=1e-7 and np.max(fd)<=2e-5 and block_error<=2e-8
    return dict(complete_matrix_fd=fd.tolist(),constrained_skew=skew,maximum_block_hvp_error=block_error,
                minimum_area_ratio=float(minarea),operator_pass=bool(good))


def spectrum(data,D,lift,w0,h,lowest_probe):
    H=.5*(data['H']+data['H'].T)
    A=D.T@H@D
    values,V=eigh((A+A.T)/2)
    g=data['force']
    gh=(g+2*data['force_bend'])/h
    p=D.T@g
    Hw0=H@w0
    lo,hi=float(values[0]),float(values[-1])
    audit=dict(energy_J=float(data['totals'][0]/1000),bending_J=float(data['totals'][1]/1000),
        membrane_J=float((data['totals'][0]-data['totals'][1])/1000),mid_abs=float(data['strain'][0]),
        exterior_abs=float(data['strain'][1]),interior_abs=float(data['strain'][2]),
        maximum_surface_abs=float(max(data['strain'][1:])),min_area_ratio=float(data['totals'][2]),
        projected_inf=float(np.max(abs(p))),projected_l2=float(np.linalg.norm(p)),force_N=float(lift@g),
        old_w_quotient_N_per_mm=float(w0@Hw0),old_w_projected_H_inf=float(np.max(abs(D.T@Hw0))),
        old_w_projected_H_l2=float(np.linalg.norm(D.T@Hw0)),old_w_dot_g_N=float(w0@g),
        physical_dim=len(g),fixed_section_dim=len(values),fixed_section_lambda_min=lo,fixed_section_lambda_max=hi,
        negative=int(np.count_nonzero(values<-1e-7)),near_zero=int(np.count_nonzero(abs(values)<=1e-7)),
        fixed_section_spectrum_sha256=digest(values),lowest_margin=lo-1e-7)
    gap=abs(lo-1e-7)
    ambiguous=False
    if gap<=max(3e-7,1.e-10*max(1.,abs(hi))) or (lo>0 and hi/lo>1e10):
        z=V[:,0]
        actions=lowest_probe(D@z)
        direct=D.T@actions
        rv=z@direct
        res=np.linalg.norm(direct-lo*z[:,None],axis=0)
        error=float(max(np.max(abs(rv-lo)),np.max(res)))
        ambiguous=gap<=error
        audit['lowest_specific_test']=dict(column_labels=['analytic_HVP','centered_FD','centered_FD'],steps=[None,1e-4,5e-5],rayleigh=rv.tolist(),
            residual_l2=res.tolist(),observed_error=error,margin_resolved=not ambiguous)
    audit['fixed_section_minimum_resolved']=bool(lo>1e-7 and not ambiguous)
    absolute_gap=float(np.min(abs(values)))
    audit['fixed_section_minimum_absolute_eigenvalue']=absolute_gap
    audit['algebraic_schur_resolved']=bool(absolute_gap>1e-7 and not ambiguous)
    if not audit['algebraic_schur_resolved']:
        return audit,values,None
    inv=lambda b:V@((V.T@b)/values)
    Hlift=H@lift
    coupling=D.T@Hlift
    response=inv(coupling)
    w=lift-D@response
    Hw=H@w
    audit.update(k_N_per_mm=float(w@Hw),direct_schur_N_per_mm=float(lift@Hlift-coupling@response),
        relaxed_lift_projected_H_inf=float(np.max(abs(D.T@Hw))),relaxed_radial_force_N=float(w@g),
        finite_section_force_correction_N=float((w-lift)@g),dr_dh_N_per_mm=float(w@gh),
        old_w_minus_stationary_schur_N_per_mm=float(w0@Hw0-w@Hw),
        positive_section_old_w_schur_error_bound_N_per_mm=(float(np.linalg.norm(D.T@Hw0)**2/lo)
            if audit['fixed_section_minimum_resolved'] else None),
        correction_direction_sha256=digest(w))
    return audit,values,w
