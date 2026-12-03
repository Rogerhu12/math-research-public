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

def full_loaded_spectrum(shell_allowed,shell_gradient,contact,x,theta,d,penalty,W,step,gtol,proper,
                         *,spring_stiffness=None,guard=None):
    """Combine the current complete shell tangent in W with loaded contact and optional finger springs."""
    if shell_allowed.shape!=(W.shape[1],W.shape[1]):
        raise ValueError('Full shell tangent must be expressed in all constrained shell directions')
    local_model_check=single_band_calibration()
    H,contact_g,active,assembled=assemble_loaded(contact,x,theta,d,penalty,W,
                          spring_stiffness=spring_stiffness,guard=guard)
    total=H.copy()
    n=W.shape[1]
    total[:n,:n]+=shell_allowed
    symmetric=(total+total.T)/2
    eigen,vec=np.linalg.eigh(symmetric)
    v=vec[:,0]
    checked=validate_loaded(contact,x,theta,d,penalty,W,H,contact_g,active,assembled,step,
              spring_stiffness=spring_stiffness,directions=[('lowest_total_mode',v)],guard=guard)
    def actual(xv,dv):
        if guard:
            guard()
        _,g,_=native_gradient(contact,xv,theta,dv,penalty,W,spring_stiffness)
        g[:n]+=W.T@shell_gradient(xv)
        return g
    g0=actual(x,d)
    projected_inf=float(np.max(abs(g0)))
    dx=W@v[:n]
    dd=v[n:] if spring_stiffness is not None else np.zeros(2)
    fd=[]
    for h in (step,step/2):
        fwd=(actual(x+h*dx,d+h*dd)-g0)/h
        back=(g0-actual(x-h*dx,d-h*dd))/h
        centered=(fwd+back)/2
        fd.append(dict(step=h,central_error_l2=float(np.linalg.norm(centered-eigen[0]*v)),
                       forward_error_l2=float(np.linalg.norm(fwd-eigen[0]*v)),
                       backward_error_l2=float(np.linalg.norm(back-eigen[0]*v)),
                       centered_rayleigh=float(v@centered)))
    skew=float(np.linalg.norm(total-total.T,2)/2)
    residual=float(np.linalg.norm(total@v-eigen[0]*v))
    edge=assembled['boundary_switch_operator_scale']
    cut=max(2.e-4,5*skew,5*residual,5*max(item['central_error_l2'] for item in fd),edge)
    if not proper or projected_inf>gtol:
        classification='inconclusive_nonstationary_or_improper'
    elif not checked['all_probed_HVPs_consistent']:
        classification='inconclusive_contact_tangent_calibration'
    elif not checked['all_probed_active_sets_unchanged']:
        classification='inconclusive_active_set_switch_at_probe'
    elif eigen[0]<-cut:
        classification='resolved_negative'
    elif eigen[0]>cut:
        classification='resolved_positive'
    else:
        classification='unresolved'
    return dict(method='analytic offset-surface loaded-state Hessian; current active side at unilateral boundaries',
                dimension=len(eigen),sorted_eigenvalues=eigen.tolist(),projected_inf=projected_inf,proper_pose=bool(proper),
                tolerance=cut,classification=classification,active_side_lowest=float(eigen[0]),half_skew_norm=skew,
                lowest_unsymmetrized_eigen_residual=residual,weakest_original_full_gradient=fd,
                original_single_band_calibration=local_model_check,contact_assembly=assembled,original_contact_gradient_validation=checked,
                scope='Direct full matrix at this finite model. Finite-difference probes test selected directions only.')

def single_band_calibration():
    """Check every analytic column against the unchanged producer Band on two signed, rotated elements."""
    from types import SimpleNamespace
    from contact_waist_4f20805d import Band,Contact
    results=[]
    for sign,angle,finger in ((-1,.37,0),(1,-.81,1)):
        ref=np.zeros((6,1,1,3))
        ref[:3,0,0]=[[.52,-1.37,2.41],[.67,2.1,-.95],[-1.7,.44,2.2]]
        extra=[]
        for i in range(6):
            v=np.zeros_like(ref)
            v[1+i//3,0,0,i%3]=1.
            extra.append(v)
        field=SimpleNamespace(size=9,basis=SimpleNamespace(shape=(1,1,3),size=3,
            B=[np.ones((1,1,1)),np.zeros((1,1,1))],H=[np.ones((1,1)),np.zeros((1,1))],extra=extra),
            grid=SimpleNamespace(y0=ref,q=np.array([.21]),u=np.array([.39]),side=np.array([1]),dq=np.array([-1])))
        band=Band(field,sign,np.array([[.078]]))
        cp=Contact.__new__(Contact)
        cp.bands=[band];cp.shell=SimpleNamespace(h=.6);cp.radius=10.
        cp.rest_centers=np.full((2,3),50.)
        cp.rest_centers[finger]=[2.19,2.13,-2.04]
        x=np.array([.06,-.04,.09,.14,-.22,.11,-.08,.19,.12])
        d=np.array([.17,.13])
        W=np.linalg.qr(np.random.default_rng(151).normal(size=(9,9)))[0]
        H,g,active,info=assemble_loaded(cp,x,angle,d,8.,W,spring_stiffness=.73)
        expected=[0,0];expected[finger]=1
        checked=validate_loaded(cp,x,angle,d,8.,W,H,g,active,info,2.e-5,spring_stiffness=.73,
                                directions=[('coordinate_'+str(j),v) for j,v in enumerate(np.eye(11))])
        # One node is active, so embedding into the physical tangent is tested
        # across the full nine local jets and both independent spring coordinates.
        passed=(checked['original_active_counts']==expected and checked['all_probed_HVPs_consistent']
                  and checked['all_probed_active_sets_unchanged'] and info['full_unsymmetrized_skew_norm']<1.e-10)
        results.append(dict(exterior_sign=sign,angle_rad=angle,finger=finger,passed=bool(passed),
            original_active_counts=checked['original_active_counts'],gradient_l2_error=checked['original_gradient_l2_difference'],
            energy_abs_error=checked['original_potential_abs_difference_Nmm'],skew=info['full_unsymmetrized_skew_norm'],
            max_column_halfstep_error=max(v['tests'][1]['centered_error_l2'] for v in checked['probes'])))
    # A node exactly at first touch contributes zero to the open active-side
    # matrix; along its closing displacement the one-sided tangent has finite stiffness.
    ref[:3,0,0]=[[0,0,0],[1,0,0],[0,1,0]]
    cp.shell.h=.6;cp.rest_centers=np.array([[0.,10.,.3],[50.,50.,50.]])
    cp.bands=[Band(field,1.,np.array([[.078]]))]
    H,_,active,info=assemble_loaded(cp,np.zeros(9),0.,np.zeros(2),8.,np.eye(9))
    close=1.e-5
    direction=np.zeros(9);direction[1]=1.
    _,positive,_=native_gradient(cp,close*direction,0.,np.zeros(2),8.,np.eye(9),None)
    _,negative,_=native_gradient(cp,-close*direction,0.,np.zeros(2),8.,np.eye(9),None)
    exact=8.*.078
    passed=(not active and np.max(abs(H))==0. and info['nodes_within_contact_boundary_band']==1 and
            info['boundary_switch_operator_scale']>=exact*(1-1.e-10) and
            abs(positive[1]/close-exact)<1.e-7 and abs(negative[1]/close)<1.e-12)
    results.append(dict(exact_touch=True,passed=bool(passed),active_side_stiffness=float(H[1,1]),
                        closing_stiffness=float(positive[1]/close),opening_stiffness=float(-negative[1]/close),
                        boundary_switch_operator_scale=info['boundary_switch_operator_scale']))
    if not all(row['passed'] for row in results):
        raise ValueError('Single-band loaded contact calibration failed: '+repr(results))
    return results

def native_shell_allowed(shell,x,W,*,tile_rings=4,guard=None):
    """Exact native Koiter tangent for the original Cartesian/harmonic FreeShell and all its enrichment fields."""
    from copy import copy
    from types import SimpleNamespace
    from q151_ritz import Basis
    from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
    if not isinstance(shell.basis,Basis) or tile_rings<1 or W.shape[0]!=shell.size:
        raise ValueError('Use the stream-rule tangent for compact Fourier bases; native path expects the original Basis')
    start=time.monotonic()
    raw=np.zeros((shell.size,shell.size))
    direction=np.random.default_rng(151022).standard_normal(W.shape[1]);direction/=np.linalg.norm(direction)
    witness=W@direction
    direct=np.zeros(W.shape[1]);worst=0.
    for first in range(0,len(shell.grid.q),tile_rings):
        if guard:
            guard()
        chosen=slice(first,first+tile_rings)
        part=copy(shell)
        part.grid=SimpleNamespace(y0=shell.grid.y0[:,chosen],q=shell.grid.q[chosen],u=shell.grid.u)
        b=Basis.__new__(Basis)
        b.shape,b.size=shell.basis.shape,shell.basis.size
        b.B=[m[chosen] for m in shell.basis.B]
        b.H=shell.basis.H
        b.extra=[field[:,chosen] for field in shell.basis.extra]
        part.basis=b
        part.s=copy(shell.s)
        part.s.basis=b
        for name in ('a','b','ai'):
            setattr(part.s,name,[v[chosen] for v in getattr(shell.s,name)])
        part.s.detai=shell.s.detai[chosen]
        part.s.weights=shell.s.weights[chosen]
        matrix=cartesian_tangent(part,x)
        action=part.hessian_action(x)(witness)
        delta=np.linalg.norm(matrix@witness-action)
        error=float(delta/max(np.linalg.norm(action),1.e-30))
        if not np.isfinite(error) or (error>2.e-8 and delta>1.e-10):
            raise ValueError('Native shell tangent block fails its independent analytic HVP')
        worst=max(worst,error)
        raw+=matrix
        direct+=W.T@action
    H=W.T@raw@W
    delta=np.linalg.norm(H@direction-direct)
    check=float(delta/max(np.linalg.norm(direct),1.e-30))
    if not np.isfinite(check) or (check>2.e-8 and delta>1.e-10):
        raise ValueError('Complete native allowed shell tangent fails its independent HVP')
    return H,dict(native_radial_rings=len(shell.grid.q),tile_rings=tile_rings,max_block_HVP_relative=worst,
                  summed_allowed_HVP_relative=check,seconds=time.monotonic()-start)


def original_loaded_spectrum(ex,x,theta,d,*,tile_rings=4,guard=None):
    """Native free/sync and fixed/compliant controls of a genuine original loaded state."""
    p=ex.args
    if p.gap not in ('fixed','compliant') or p.end not in ('free','sync'):
        raise ValueError('Unsupported loaded controls')
    if p.gap=='fixed' and np.any(d!=0):
        raise ValueError('Fixed finger travels must be zero')
    A=ex.constraint_rows
    pose=float(max(abs((A/np.linalg.norm(A,axis=1)[:,None])@x)))
    proper=pose<1.e-7 and ex.pose_branch(x,p.end=='sync')['proper_pose']
    H,check=native_shell_allowed(ex.shell,x,ex.W,tile_rings=tile_rings,guard=guard)
    report=full_loaded_spectrum(H,lambda z:ex.shell.energy_gradient(z)[1],ex.contact,x,theta,d,p.penalty,
        ex.W,p.hessian_step,p.gtol,proper,spring_stiffness=p.finger_stiffness if p.gap=='compliant' else None,guard=guard)
    report.update(native_material_check=check,normalized_fixture_residual=pose,
                  model_controls=dict(h_mm=p.h,gap=p.gap,end=p.end,theta_rad=theta,kp_N_mm3=p.penalty))
    return report
