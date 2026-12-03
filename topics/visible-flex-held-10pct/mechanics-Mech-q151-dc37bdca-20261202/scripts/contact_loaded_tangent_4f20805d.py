"""Loaded-state tangent of the original unilateral offset-surface contact integral."""
import hashlib
import time

import numpy as np
from q151_ritz import ORD
from contact_waist_4f20805d import SIGNS,rotate_z


def loaded_bands(contact,x,body_centers,reach):
    if hasattr(contact,'bands'):
        yield from contact.bands
    else:
        for scan in contact.scans:
            yield from scan.bands(x,body_centers,reach,contact.shell.h)


def geometry(band,x,r,u,h):
    z=x[:band.nbase].reshape(band.coeff_shape)
    factor=[]
    jets=[]
    for j,(a,b) in enumerate(ORD[:3]):
        mat=band.B[a][r]*band.H[b][u,:,None]
        factor.append(mat)
        value=np.einsum('amk,mkc->ac',mat,z,optimize=True)+band.extra[j][r,u]@x[band.nbase:]
        jets.append(band.ref[j,r,u]+value)
    center,p,q=jets
    cross=np.cross(p,q)
    jac=np.linalg.norm(cross,axis=1)
    normal=cross/np.maximum(jac[:,None],1.e-16)
    offset=band.sign[r,u]*h/2
    return factor,center+offset[:,None]*normal,p,q,normal,jac,offset


def projected_jets(band,r,u,factor,subset,W,finger,soft):
    """Per-node map from allowed coefficients to (X, X_q, X_u, d_i)."""
    n=len(subset)
    raw=np.zeros((n,3,3,band.size))
    for j in range(3):
        mat=factor[j][subset].reshape(n,-1)
        for component in range(3):
            raw[:,j,component,component:band.nbase:3]=mat
        raw[:,j,:,band.nbase:]=band.extra[j][r[subset],u[subset]]
    count=W.shape[1]
    mapped=np.zeros((n,10,count+2*soft))
    mapped[:,:9,:count]=(raw.reshape(n*9,band.size)@W).reshape(n,9,count)
    if soft:
        mapped[:,9,count+finger]=1.
    return mapped


def local_tangent(p,q,normal,jac,offset,direction,distance,overlap,kw,axis):
    """Return original weighted potential gradient and its 10x10 unsymmetrized derivative per node.

    All vectors are in the shell frame. The last coordinate moves only this finger,
    along its signed laboratory y direction transformed into the shell frame.
    """
    if np.any(jac<=1.e-16) or np.any(distance<=1.e-16):
        raise ValueError('An active/contact-boundary node reaches a production norm regularizer')
    n=normal
    f=-(kw*overlap)[:,None]*direction
    nf=np.sum(n*f,axis=1)
    c=(offset/jac)[:,None]*(f-nf[:,None]*n)
    grad=np.concatenate((f,np.cross(q,c),np.cross(c,p),-(f@axis)[:,None]),axis=1)
    # Column j is unit increment of local variable j. Each column is computed
    # from the first variation used by Band.contribution.
    dp=np.zeros((10,3));dp[3:6]=np.eye(3)
    dq=np.zeros((10,3));dq[6:9]=np.eye(3)
    dx=np.zeros((10,3));dx[:3]=np.eye(3);dx[9]=-axis
    dm=np.cross(dp[None,:,:],q[:,None,:])+np.cross(p[:,None,:],dq[None,:,:])
    dl=np.einsum('ni,nji->nj',n,dm)
    dn=(dm-dl[:,:,None]*n[:,None,:])/jac[:,None,None]
    dy=dx[None,:,:]+offset[:,None,None]*dn
    ds=np.einsum('ni,nji->nj',direction,dy)
    stress=(overlap/distance)[:,None,None]
    df=kw[:,None,None]*((1+stress)*ds[:,:,None]*direction[:,None,:]-stress*dy)
    dnf=np.einsum('nji,ni->nj',dn,f)+np.einsum('ni,nji->nj',n,df)
    dc=(offset/jac)[:,None,None]*(df-dnf[:,:,None]*n[:,None,:]-nf[:,None,None]*dn)
    dc-=c[:,None,:]*(dl/jac[:,None])[:,:,None]
    derivative=np.concatenate((df,np.cross(dq[None,:,:],c[:,None,:])+np.cross(q[:,None,:],dc),
        np.cross(dc,p[:,None,:])+np.cross(c[:,None,:],dp[None,:,:]),-(df@axis)[:,:,None]),axis=2)
    return grad,derivative.transpose(0,2,1)


def keys_for(band,r,u,finger):
    # The original and compact Band objects may tile the same ring differently.
    return [(finger,'shoulder' if band.dq[i]<0 else 'cap',int(band.side[i]),
             float(band.q[i]).hex(),float(band.u[j]).hex()) for i,j in zip(r,u)]


def signature(active):
    text='\n'.join('|'.join(map(str,key)) for key in sorted(active))
    return hashlib.sha256(text.encode()).hexdigest()


def visit(contact,x,theta,d,penalty,boundary_mm,consumer,*,chunk=64,guard=None):
    """Test the same contact inequality on all production broad-phase candidates."""
    rotation=rotate_z(np.eye(3),theta).T
    centers=contact.rest_centers.copy();centers[:,1]+=SIGNS*d
    body=centers@rotation
    h=contact.shell.h;radius=contact.radius
    # Widen only the diagnostic broad phase; actual overlap and energy use radius.
    reach=radius+boundary_mm
    active=set()
    near_count=0
    closest=np.inf
    for band in loaded_bands(contact,x,body,reach):
        if guard:
            guard()
        ri,ui=band.candidates(x,body,reach,h)
        for first in range(0,len(ri),chunk):
            r,u=ri[first:first+chunk],ui[first:first+chunk]
            factor,surface,p,q,n,jac,offset=geometry(band,x,r,u,h)
            lab=surface@rotation.T
            for finger,ctr in enumerate(centers):
                difference=lab-ctr
                distance=np.linalg.norm(difference,axis=1)
                gap=radius-distance
                closest=min(closest,float(np.min(abs(gap))))
                used=np.flatnonzero(gap>0)
                active.update(keys_for(band,r[used],u[used],finger))
                close=np.abs(gap)<=boundary_mm
                near_count+=int(np.sum(close))
                if consumer is None:
                    continue
                take=np.flatnonzero((gap>0)|close)
                if len(take):
                    if np.any(distance[take]<=1.e-16) or np.any(jac[take]<=1.e-16):
                        raise ValueError('Degenerate active or boundary contact node')
                    direction=(difference[take]/distance[take,None])@rotation
                    consumer(band,r,u,factor,take,finger,p[take],q[take],n[take],jac[take],offset[take],
                             direction,distance[take],gap[take],penalty*band.weights[r[take],u[take]],
                             SIGNS[finger]*rotation[1],close[take])
    return active,dict(active_material_nodes=len(active),active_set_sha256=signature(active),
                       nodes_within_contact_boundary_band=near_count,boundary_band_mm=boundary_mm,
                       min_abs_overlap_among_screened_candidates_mm=None if not np.isfinite(closest) else closest)


def assemble_loaded(contact,x,theta,d,penalty,W,*,spring_stiffness=None,boundary_mm=1.e-8,guard=None):
    """Assemble directly in original admissible W, optionally appending two independent finger coordinates."""
    if W.shape[0]!=len(x) or d.shape!=(2,) or penalty<=0 or boundary_mm<0 or (spring_stiffness is not None and spring_stiffness<=0):
        raise ValueError('Invalid loaded-state model or allowed tangent')
    start=time.monotonic()
    soft=spring_stiffness is not None
    size=W.shape[1]+2*soft
    H=np.zeros((size,size));g=np.zeros(size);E=0.
    boundary=np.zeros_like(H)
    def accumulate(band,r,u,factor,take,finger,p,q,n,jac,offset,direction,distance,gap,kw,axis,near):
        nonlocal E
        J=projected_jets(band,r,u,factor,take,W,finger,soft)
        active=gap>0
        if np.any(active):
            ids=np.flatnonzero(active)
            grad,K=local_tangent(p[ids],q[ids],n[ids],jac[ids],offset[ids],direction[ids],distance[ids],gap[ids],kw[ids],axis)
            T=J[ids];flat=T.reshape(-1,size)
            g[:]+=flat.T@grad.reshape(-1)
            H[:]+=flat.T@(K@T).reshape(-1,size)
            E+=.5*np.sum(kw[ids]*gap[ids]**2)
        if np.any(near):
            # At exact touch the two one-sided quadratic forms differ by
            # kw times the outer product of the signed gap row (geometric
            # terms vanish there). This is an edge scale, not a finite-step bound.
            ids=np.flatnonzero(near);direction=direction[ids]
            _,zero=local_tangent(p[ids],q[ids],n[ids],jac[ids],offset[ids],direction,distance[ids],np.zeros(len(ids)),kw[ids],axis)
            T=J[ids];flat=T.reshape(-1,size)
            boundary[:]+=flat.T@(zero@T).reshape(-1,size)
    active,info=visit(contact,x,theta,d,penalty,boundary_mm,accumulate,guard=guard)
    contact_energy=float(E)
    if soft:
        H[-2:,-2:]+=spring_stiffness*np.eye(2)
        g[-2:]+=spring_stiffness*d
        E+=.5*spring_stiffness*(d@d)
    info.update(allowed_dimension=size,shell_directions=W.shape[1],finger_directions=2*soft,
        contact_energy_Nmm=contact_energy,potential_with_springs_Nmm=float(E),
        boundary_switch_operator_scale=float(np.linalg.norm(boundary,2)) if info['nodes_within_contact_boundary_band'] else 0.,
        full_unsymmetrized_skew_norm=float(np.linalg.norm(H-H.T,2)/2),
        geometry_seconds=time.monotonic()-start,release_pose_directions_included=False)
    return H,g,active,info

def native_gradient(contact,x,theta,d,penalty,W,spring_stiffness):
    value,g,gd,_,stats=contact.value(x,theta,d,penalty)
    gradient=W.T@g
    if spring_stiffness is not None:
        value+=.5*spring_stiffness*(d@d)
        gradient=np.r_[gradient,gd+spring_stiffness*d]
    return float(value),gradient,[int(f['active_nodes']) for f in stats['fingers']]


def validate_loaded(contact,x,theta,d,penalty,W,H,g,active,assembly,step,*,
                    spring_stiffness=None,directions=(),guard=None):
    """Use frozen producer's actual contact gradient; retain both sides and both step sizes."""
    if not np.isfinite(step) or step<=0:
        raise ValueError('Expected a positive contact finite-difference radius')
    start=time.monotonic()
    base,ref,counts=native_gradient(contact,x,theta,d,penalty,W,spring_stiffness)
    discrepancy=float(np.linalg.norm(ref-g))
    value_error=abs(base-assembly['potential_with_springs_Nmm'])
    count_by_finger=[sum(k[0]==i for k in active) for i in range(2)]
    gradient_pass=discrepancy<=1.e-8+1.e-7*np.linalg.norm(ref)
    value_pass=value_error<=1.e-10+1.e-8*abs(base)
    map_pass=counts==count_by_finger
    N=len(ref);nx=W.shape[1]
    rng=np.random.default_rng(151883)
    probes=[('random_'+str(i),rng.standard_normal(N)) for i in range(2)]
    if spring_stiffness is not None:
        probes.extend([('finger_'+str(i),np.eye(1,N,nx+i).ravel()) for i in range(2)])
    probes.extend(directions)
    details=[]
    for label,direction in probes:
        vec=np.asarray(direction,dtype=float)
        norm=np.linalg.norm(vec)
        if vec.shape!=(N,) or not np.isfinite(norm) or norm==0:
            raise ValueError('Invalid independent tangent calibration vector')
        vec=vec/norm
        action=H@vec
        dx=W@vec[:nx]
        dd=vec[nx:] if spring_stiffness is not None else np.zeros(2)
        tests=[]
        fds=[]
        for h in (step,step/2):
            sides=[]
            for sign in (1,-1):
                if guard:
                    guard()
                xv=x+sign*h*dx;dv=d+sign*h*dd
                _,gv,official=native_gradient(contact,xv,theta,dv,penalty,W,spring_stiffness)
                new,probed=visit(contact,xv,theta,dv,penalty,0.,None,guard=guard)
                correct_counts=official==[sum(k[0]==i for k in new) for i in range(2)]
                map_pass=map_pass and correct_counts
                sides.append((gv,dict(official_active_counts=official,material_counts_match=correct_counts,
                    material_active_set_sha256=probed['active_set_sha256'],
                    added_relative_to_center=len(new-active),removed_relative_to_center=len(active-new))))
            plus,minus=sides[0][0],sides[1][0]
            fwd=(plus-ref)/h;back=(ref-minus)/h
            fd=(plus-minus)/(2*h)
            fds.append(fd)
            err=float(np.linalg.norm(fd-action))
            tests.append(dict(step=h,centered_error_l2=err,action_l2=float(np.linalg.norm(action)),
                    centered_error_relative=err/max(np.linalg.norm(action),1.e-30),
                    forward_error_l2=float(np.linalg.norm(fwd-action)),backward_error_l2=float(np.linalg.norm(back-action)),
                    one_sided_difference_l2=float(np.linalg.norm(fwd-back)),plus=sides[0][1],minus=sides[1][1],
                    floating_floor=float(96*np.finfo(float).eps*(np.linalg.norm(plus)+np.linalg.norm(minus)+np.linalg.norm(ref))/h)))
        change=float(np.linalg.norm(fds[0]-fds[1]))
        observed_tolerance=max(1.e-8+1.e-7*np.linalg.norm(action),4*change+tests[1]['floating_floor'])
        no_switch=all(t[side]['added_relative_to_center']==0 and t[side]['removed_relative_to_center']==0
                      for t in tests for side in ('plus','minus'))
        details.append(dict(direction=label,coarse_to_half_l2=change,tests=tests,
            half_step_consistent=bool(tests[-1]['centered_error_l2']<=observed_tolerance),
            comparison_tolerance=float(observed_tolerance),active_set_unchanged_at_both_steps=no_switch))
    return dict(original_gradient_l2_difference=discrepancy,original_gradient_l2=float(np.linalg.norm(ref)),
                original_potential_abs_difference_Nmm=float(value_error),original_active_counts=counts,
                base_and_perturbed_active_counts_match=map_pass,base_energy_matches=value_pass,base_gradient_matches=bool(gradient_pass),
                probes=details,all_probed_HVPs_consistent=bool(value_pass and gradient_pass and map_pass and
                    all(row['half_step_consistent'] for row in details)),
                all_probed_active_sets_unchanged=all(row['active_set_unchanged_at_both_steps'] for row in details),
                calibration_seconds=time.monotonic()-start)
