"""Full, source-integrated Koiter first/second variations for the original K25 fixed-amplitude fold."""
from copy import copy
import numpy as np
from scipy.linalg import eigh
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from fold_source_blocks_4f20805d import tiles


def wall(shell,h):
    from q151_ritz import E,NU
    shell.h=float(h)
    shell.Cm=shell.s.Cm=E*h/(2*(1-NU**2))
    shell.Cb=shell.s.Cb=E*h**3/(24*(1-NU**2))


def full_section(quadrature,x,D,lift,guard):
    """All physical coordinates and both signs; Hessian and SI conversions follow the native operator."""
    dim=len(x)
    fixed=D.shape[1]
    v=np.arange(1,fixed+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    Z/=np.linalg.norm(Z,axis=0)
    probes=D@Z
    acc=dict(H=np.zeros((dim,dim)),force=np.zeros(dim),force_bend=np.zeros(dim),
             totals=np.array([0.,0.,np.inf,0.]),strain=np.zeros(3),probe_fd=np.zeros((dim,2)))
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
        for k,vector in enumerate(probes.T):
            step=1e-4
            acc['probe_fd'][:,k]+=(s.energy_gradient(x+step*vector)[1]-s.energy_gradient(x-step*vector)[1])/(2*step)
    data,blocks=tiles(quadrature,'full_section',x,(D,lift),acc,guard,update)
    H,force,force_bend,probe_fd=(data[k] for k in ('H','force','force_bend','probe_fd'))
    energy,ener_bend,minarea,largest=data['totals']
    strain_peaks=data['strain']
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
        bending_J=float(ener_bend/1000),projected_inf=float(np.max(abs(p))),projected_l2=float(np.linalg.norm(p)),force_N=force_C,
        fixed_section_lambda_min=float(vals[0]),fixed_section_lambda_max=float(vals[-1]),
        negative=int(np.sum(vals < -1e-7)),near_zero=int(np.sum(abs(vals)<=1e-7)),
        all_fixed_coefficients=int(fixed),physical_coefficients=int(dim),source_blocks=int(blocks),
        skew_relative=float(skew),analytic_scalar_probe_relative_max=largest,
        centered_energy_gradient_relative=fd.tolist(),min_area_ratio=minarea,
        mid_abs=float(strain_peaks[0]),exterior_abs=float(strain_peaks[1]),interior_abs=float(strain_peaks[2]))
    # A shifted inverse gives an energy descent step only. Sign and the Schur
    # complement are derived exclusively from the unshifted full section.
    dx=-D@(V@((V.T@p)/np.maximum(abs(vals),1e-7)))
    gap=abs(vals[0]-1e-7)
    ambiguous=False
    audit['lowest_mode_margin_from_native_gate']=float(vals[0]-1e-7)
    if gap<=max(3e-7,1e-10*max(1.,abs(vals[-1]))) or (vals[0]>0 and vals[-1]/vals[0]>1e10):
        z=V[:,0]
        physical=D@z
        def probe_lowest(acc,block,j0,sign,index):
            acc['analytic']+=block.hessian_action(x)(physical)
            for i,step in enumerate((1e-4,5e-5)):
                acc['fd'][:,i]+=(block.energy_gradient(x+step*physical)[1]-block.energy_gradient(x-step*physical)[1])/(2*step)
        test,_=tiles(quadrature,'lowest_mode',x,(physical,),dict(analytic=np.zeros(dim),fd=np.zeros((dim,2))),guard,probe_lowest)
        grad_checks=D.T@np.column_stack((test['analytic'],test['fd']))
        ritz=z@grad_checks
        residual=np.linalg.norm(grad_checks-vals[0]*z[:,None],axis=0)
        error=float(max(np.max(abs(ritz-vals[0])),np.max(residual)))
        ambiguous=gap<=error
        audit['lowest_specific_test']=dict(steps=[1e-4,5e-5],rayleigh=ritz.tolist(),residual_l2=residual.tolist(),
             observed_error=error,margin_resolved=bool(not ambiguous))
    audit['fixed_section_minimum_resolved']=bool(vals[0]>1e-7 and not ambiguous)
    if not audit['fixed_section_minimum_resolved']:
        return audit,dx,None
    inv=lambda z:V@((V.T@z)/vals)
    Hlift=H@lift
    coupling=D.T@Hlift
    response=inv(coupling)
    w=lift-D@response
    Hw=H@w
    vh=-D@inv(D.T@gh)
    audit['k_N_per_mm']=float(w@Hw)
    audit['direct_schur_N_per_mm']=float(lift@Hlift-coupling@response)
    audit['relaxed_lift_projected_H_inf']=float(np.max(abs(D.T@Hw)))
    audit['relaxed_radial_force_N']=float(w@force)
    audit['finite_section_force_correction_N']=float((w-lift)@force)
    audit['dr_dh_N_per_mm']=float(w@gh)
    return audit,dx,(w,vh)


def curvature_derivatives(q,x,w,vh,lift,base_k,step_C,step_h,guard):
    """Differentiate along relaxed state sensitivities. All directional operands use analytic native HVPs."""
    h=q.shell.h
    acc=dict(summed=np.zeros((2,2)),transverse=np.zeros(2),explicit=np.zeros(1))
    def update(acc,s,j0,sign,block_index):
        bend=copy(s)
        bend.Cm=0.
        acc['explicit'][0]+=2*(w@bend.hessian_action(x)(w))/h
        for i,t in enumerate((step_h,step_h/2)):
            plus,minus=copy(s),copy(s)
            plus.Cm=s.Cm*((h+t)/h)
            plus.Cb=s.Cb*((h+t)/h)**3
            minus.Cm=s.Cm*((h-t)/h)
            minus.Cb=s.Cb*((h-t)/h)**3
            acc['transverse'][i]+=lift@(plus.energy_gradient(x+t*vh)[1]-minus.energy_gradient(x-t*vh)[1])/(2*t)
        for j,(direction,step) in enumerate(((w,step_C),(vh,step_h))):
            for i,t in enumerate((step,step/2)):
                a=s.hessian_action(x+t*direction)(w)
                b=s.hessian_action(x-t*direction)(w)
                acc['summed'][i,j]+=w@(a-b)/(2*t)
    data,_=tiles(q,'directional_derivatives',x,(w,vh,lift,np.array([step_C,step_h,base_k])),acc,guard,update)
    summed=data['summed'].copy()
    transverse=data['transverse']
    summed[:,1]+=data['explicit'][0]+base_k/h
    refined=(4*summed[1]-summed[0])/3
    return refined,dict(steps_C_h_mm=[float(step_C),float(step_h)],coarse=summed[0].tolist(),
           half=summed[1].tolist(),richardson=refined.tolist(),
           half_minus_full_abs=np.abs(summed[1]-summed[0]).tolist(),
           relaxed_dr_dh_secants=transverse.tolist())
