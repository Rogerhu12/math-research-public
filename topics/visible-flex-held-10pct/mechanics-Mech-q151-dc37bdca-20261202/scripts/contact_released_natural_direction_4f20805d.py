"""Evaluate a signed descent trial from the actual relaxed material shift to the natural embedding."""
import numpy as np
from scipy.spatial.transform import Rotation

from contact_F15_30deg_fine_4f20805d import check


def path_read(ctrl,rule,z0,e0,reference,guard):
    from q151_ritz import dot
    from contact_cycle_4f20805d import left_jacobian
    fractions=np.linspace(0.,1.,17)
    n=len(fractions)
    sums=np.zeros((n,3));min_area=np.full(n,np.inf)
    stream=rule.stream
    for i in range(len(stream.schedule)):
        guard();block,ref=stream.block(i)
        y0=block.grid.y0
        dv=block.basis.apply(z0)
        for j,t in enumerate(fractions):
            y=y0+(1-t)*dv
            normal,jac,e,k=block.forms_at(y)
            if not np.isfinite(jac).all() or np.min(jac)<=0:
                return None,dict(admitted=False,reason='degenerate material-point path',fraction=float(t))
            Um,S=block.s.invariant(e,block.Cm);Ub,B=block.s.invariant(k,block.Cb)
            _,p,q,r,s,v=y
            _,dp,dq,dr,ds,dv2=-dv
            m=np.cross(dp,q)+np.cross(p,dq)
            dn=(m-normal*dot(normal,m)[...,None])/jac[...,None]
            de=(dot(p,dp),(dot(p,dq)+dot(q,dp))/2,dot(q,dq))
            dk=[dot(dn,yij)+dot(normal,vij) for yij,vij in zip((r,s,v),(dr,ds,dv2))]
            derivative=sum(mult*(sig*ei+moment*ki) for mult,sig,ei,moment,ki in zip((1,2,1),S,de,B,dk))
            sums[j]+=[Um.sum(),Ub.sum(),derivative.sum()]
            min_area[j]=min(min_area[j],float(np.min(jac/ref)))
    report=[]
    valid=True
    for j,t in enumerate(fractions):
        guard();x=(1-t)*z0;tail=(1-t)*e0
        _,rot,shift=ctrl.split(tail)
        ec,gc,_,_,st=ctrl.cp.value(x,0.,np.zeros(2),ctrl.p.penalty,Rotation.from_rotvec(rot).as_matrix(),shift)
        extra_gradient=np.r_[left_jacobian(rot).T@st['pose_moment_Nmm']/30.,st['pose_force_N']]
        total=(sums[j,0]+sums[j,1]+ec)/1000.
        derivative=(sums[j,2]-gc@z0-extra_gradient@e0)/1000.
        pose=ctrl.ex.pose_branch(x,False)
        residual=float(np.max(np.abs(ctrl.rows@x)))
        active,m=ctrl.active(x,tail,0.)
        counts=[sum(node[0]==ii for node in active) for ii in (0,1)]
        check(counts==[f['active_nodes'] for f in st['fingers']],'Inconsistent actual contact points during free-pose descent')
        row=dict(fraction=float(t),membrane_J=float(sums[j,0]/1000.),bending_J=float(sums[j,1]/1000.),
                 contact_J=float(ec/1000.),potential_J=float(total),directional_work_J_per_unit_fraction=float(derivative),
                 world_pose_rotvec_rad=rot.tolist(),translation_mm=shift.tolist(),current_active_nodes=counts,
                 finger_force_N=[f['outward_center_force_N'] for f in st['fingers']],min_area_ratio=float(min_area[j]),
                 upper_pose_is_proper=bool(pose['proper_pose']),normalized_body_gauge_residual=residual)
        finite=bool(np.isfinite(total) and np.isfinite(derivative) and np.isfinite(min_area[j]))
        valid=valid and finite and pose['proper_pose'] and residual<1.e-7 and min_area[j]>0
        if j:
            previous=report[-1];dt=t-previous['fraction']
            row['delta_J']=float(total-previous['potential_J'])
            row['armijo_bound_J']=float(dt*1.e-4*previous['directional_work_J_per_unit_fraction'])
            row['step_admissible']=bool(previous['directional_work_J_per_unit_fraction']<0. and row['delta_J']<=row['armijo_bound_J'])
            valid=valid and row['step_admissible']
        report.append(row)
    # Independent signed full-coordinate checks at the actual seed, midpoint and natural endpoint.
    readings=[]
    for j in (0,8,16):
        t=fractions[j];x=(1-t)*z0;tail=(1-t)*e0
        full=reference if j==0 else ctrl.read(rule,x,tail)
        gs=rule(x)[1]
        _,rot,shift=ctrl.split(tail)
        cp, gc,_,_,_=ctrl.cp.value(x,0.,np.zeros(2),ctrl.p.penalty,Rotation.from_rotvec(rot).as_matrix(),shift)
        deriv=float((-(gs+gc)@z0-full[1][-6:]@e0)/1000.)
        row=report[j]
        ok=bool(np.isclose(full[0]/1000.,row['potential_J'],rtol=3.e-7,atol=2.e-11) and
                np.isclose(deriv,row['directional_work_J_per_unit_fraction'],rtol=3.e-7,atol=2.e-11))
        readings.append(dict(fraction=float(t),energy_J=full[0]/1000.,direction_from_full_shell_and_pose_gradient_J=deriv,
                             projected_inf=full[2]['projected_inf'],proper_pose=full[2]['proper_pose'],matched=ok))
        valid=valid and ok
    out=dict(admitted=bool(valid),source=rule.name,points=report,independent_full_gradient=readings,
             terminal_stationary=ctrl.allowed(full[2]),endpoint_x_sha256=full[2]['x_sha256'],endpoint_pose_sha256=full[2]['extra_sha256'],
             scope='Sixteen successive downhill numerical trial steps in the released shape and world-pose coordinates. Directional work and energy use the actual source and the original two fixed spherical pads. This is a sampled descent path; laboratory relaxation time and unsampled intermediate points are not determined.')
    return ((np.zeros_like(z0),np.zeros_like(e0),full) if valid else None),out
