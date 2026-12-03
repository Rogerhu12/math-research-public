"""Full, source-integrated Koiter first/second variations for the original K25 fixed-amplitude fold."""
from copy import copy
import numpy as np
from scipy.linalg import eigh
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent


def wall(shell,h):
    from q151_ritz import E,NU
    shell.h=float(h)
    shell.Cm=shell.s.Cm=E*h/(2*(1-NU**2))
    shell.Cb=shell.s.Cb=E*h**3/(24*(1-NU**2))


def full_section(quadrature,x,D,lift,guard):
    """All physical coordinates and both signs; Hessian and SI conversions follow the native operator."""
    dim=len(x)
    H=np.zeros((dim,dim))
    force=np.zeros(dim)
    force_bend=np.zeros(dim)
    energy=ener_bend=0.
    minarea=np.inf
    strain_peaks=np.zeros(3)
    fixed=D.shape[1]
    v=np.arange(1,fixed+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    Z/=np.linalg.norm(Z,axis=0)
    probes=D@Z
    probe_fd=np.zeros((dim,2))
    largest=0.
    blocks=0
    for s,j0,sign in quadrature.blocks():
        guard()
        full,grad=s.energy_gradient(x)
        bend=copy(s)
        bend.Cm=0.
        eb,gb=bend.energy_gradient(x)
        energy+=full
        ener_bend+=eb
        force+=grad
        force_bend+=gb
        _,jac,eps,curv=s.forms_at(s.jets(x))
        minarea=min(minarea,float(np.min(jac/j0)))
        for i,v in enumerate((eps,eps-sign*s.h*curv/2,eps+sign*s.h*curv/2)):
            a,b,c=v
            mean=.5*(s.s.ai[0]*a+2*s.s.ai[1]*b+s.s.ai[2]*c)
            radius=np.sqrt(np.maximum(0.,mean**2-s.s.detai*(a*c-b*b)))
            strain_peaks[i]=max(strain_peaks[i],float(np.max(abs(mean)+radius)))
        local=cartesian_tangent(s,x)
        probe=probes[:,blocks%2]
        direct=s.hessian_action(x)(probe)
        err=np.linalg.norm(local@probe-direct)/max(np.linalg.norm(direct),np.finfo(float).tiny)
        if not np.isfinite(err) or err>2e-8:
            raise ValueError(f'Local analytic tangent disagrees with native HVP in block {blocks}: {err}')
        largest=max(largest,float(err))
        H+=local
        for k,vector in enumerate(probes.T):
            step=1e-4
            probe_fd[:,k]+=(s.energy_gradient(x+step*vector)[1]-s.energy_gradient(x-step*vector)[1])/(2*step)
        blocks+=1
    h=quadrature.shell.h
    gh=(force+2*force_bend)/h
    red=D.T@H@D
    skew=np.linalg.norm(red-red.T)/max(np.linalg.norm(red),1.)
    action=red@Z
    fd=np.linalg.norm(action-D.T@probe_fd,axis=0)/np.maximum(np.linalg.norm(action,axis=0),1.)
    if skew>1e-7 or np.max(fd)>2e-5 or not np.isfinite(H).all() or minarea<=0:
        raise ValueError(f'Full constrained assembly validation failed: skew={skew}, FD={fd}, minarea={minarea}')
    vals,V=eigh((red+red.T)/2)
    p=D.T@force
    H=(H+H.T)/2
    force_C=float(lift@force)
    audit=dict(energy_J=float(energy/1000),membrane_J=float((energy-ener_bend)/1000),
        bending_J=float(ener_bend/1000),projected_inf=float(np.max(abs(p))),force_N=force_C,
        fixed_section_lambda_min=float(vals[0]),fixed_section_lambda_max=float(vals[-1]),
        negative=int(np.sum(vals < -1e-7)),near_zero=int(np.sum(abs(vals)<=1e-7)),
        all_fixed_coefficients=int(fixed),physical_coefficients=int(dim),source_blocks=int(blocks),
        skew_relative=float(skew),analytic_scalar_probe_relative_max=largest,
        centered_energy_gradient_relative=fd.tolist(),min_area_ratio=minarea,
        mid_abs=float(strain_peaks[0]),exterior_abs=float(strain_peaks[1]),interior_abs=float(strain_peaks[2]))
    # A shifted inverse gives an energy descent step only. Sign and the Schur
    # complement are derived exclusively from the unshifted full section.
    dx=-D@(V@((V.T@p)/np.maximum(abs(vals),1e-7)))
    if vals[0]<=1e-7:
        return audit,dx,None
    inv=lambda z:V@((V.T@z)/vals)
    w=lift-D@inv(D.T@(H@lift))
    vh=-D@inv(D.T@gh)
    audit['k_N_per_mm']=float(w@(H@w))
    audit['direct_schur_N_per_mm']=float(lift@(H@lift)-(D.T@(H@lift))@inv(D.T@(H@lift)))
    audit['relaxed_lift_projected_H_inf']=float(np.max(abs(D.T@(H@w))))
    audit['dr_dh_N_per_mm']=float(w@gh)
    return audit,dx,(w,vh)


def curvature_derivatives(q,x,w,vh,step_C,step_h,guard):
    """Differentiate along relaxed state sensitivities. All directional operands use analytic native HVPs."""
    summed=np.zeros((2,2))
    explicit=0.
    h=q.shell.h
    for s,_,_ in q.blocks():
        guard()
        bend=copy(s)
        bend.Cm=0.
        explicit+=w@((s.hessian_action(x)(w)+2*bend.hessian_action(x)(w))/h)
        for j,(direction,step) in enumerate(((w,step_C),(vh,step_h))):
            for i,t in enumerate((step,step/2)):
                a=s.hessian_action(x+t*direction)(w)
                b=s.hessian_action(x-t*direction)(w)
                summed[i,j]+=w@(a-b)/(2*t)
    summed[:,1]+=explicit
    refined=(4*summed[1]-summed[0])/3
    return refined,dict(steps_C_h_mm=[float(step_C),float(step_h)],coarse=summed[0].tolist(),
           half=summed[1].tolist(),richardson=refined.tolist(),
           half_minus_full_abs=np.abs(summed[1]-summed[0]).tolist())
