"""Finite physical qualification of the same R775 position and all original components."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree

import r732_disk_qualification as physics
import r775_same_position_primitive as primitive
import r775_true_annulus_data as native


def copy_half(jets, origin):
    sign=np.array([1.,-1.,-1.])
    answer=[]
    for i,v in enumerate(jets):
        a=v[:,:-1]
        other=a*sign
        if i==0:
            other[...,1:]+=2.*origin
        answer.append(np.concatenate((a,other),axis=1))
    return answer


def complete_shell(build,phase,j,j0,half_sigma):
    target=build.target(phase)
    actual=copy_half(j,target.origin)
    source=copy_half(j0,build.ring.origin)
    normal,g0,defect,k=physics.geometry(actual,source)
    s=np.r_[half_sigma[:-1],half_sigma[:-1]+build.ring.length/2.]/build.ring.length
    # Include the entire remaining rigid core, the original Cartesian centre, and both reflected caps.
    ra=build.radius_at(np.array([native.ANCHOR]))[0]
    r=np.unique(np.r_[np.linspace(.02,ra,36),native.weak.physical.R0*np.array([.25,.5,.75,1.])])
    core0=build.geometry(r[:,None],s[None,:])[0]
    Q=native.old.turn(phase)
    core=[native.old.prescribed(build,phase,core0[0]),*[v@Q.T for v in core0[1:]]]
    nc,cg,ce,ck=physics.geometry(core,core0)
    centre0=np.r_[build.profile.endx,build.ring.origin][None,:]
    centre=native.old.prescribed(build,phase,centre0)
    plane=np.array([[1.,0.,0.]])
    right=np.concatenate((actual[0].reshape(-1,3),core[0].reshape(-1,3),centre))
    nr=np.concatenate((normal.reshape(-1,3),nc.reshape(-1,3),plane))
    orig=np.concatenate((source[0].reshape(-1,3),core0[0].reshape(-1,3),centre0))
    ring,T,N,kc,_=target.jets(s)
    ring0,_,_,_,_=build.ring.jets(s)
    phys=native.weak.physical
    x=np.linspace(-phys.W,phys.W,17)[1:-1]
    cyl=lambda yz:np.column_stack((np.repeat(x,len(yz)),np.tile(yz,(len(x),1))))
    ncyl=np.tile(np.column_stack((np.zeros(len(N)),N)),(len(x),1))
    flip=np.array([-1.,1.,1.])
    P=np.concatenate((right,right*flip,cyl(ring)))
    Ns=np.concatenate((nr,nr*flip,ncyl))
    X0=np.concatenate((orig,orig*flip,cyl(ring0)))
    hull=P[ConvexHull(P).vertices];source_hull=X0[ConvexHull(X0).vertices]
    e=np.array([[0.,phys.EPS/phys.R0,0.],[0.,0.,phys.EPS/phys.R0]])
    return dict(P=P,N=Ns,annulus_jets=np.asarray(actual),source_annulus_jets=np.asarray(source),
                source_g=g0,annulus_metric=defect,annulus_curvature=k,core_jets=np.asarray(core),
                source_core_jets=np.array(core0),source_core_g=cg,core_metric=ce,core_curvature=ck,
                centre_jets=np.concatenate((centre,e@Q.T,np.zeros((3,3)))),
                source_centre_jets=np.concatenate((centre0,e,np.zeros((3,3)))),half_sigma=half_sigma,
                hull=hull,source_hull=source_hull,disk_metric_max=float(max(defect.max(),ce.max())),
                max_abs_curvature=float(max(abs(k).max(),abs(ck).max(),abs(kc).max())),
                union_with_source_diameter=float(physics.diameter(np.vstack((hull,source_hull)))),
                zmax=float(P[:,2].max()),source_zmax_sample=float(X0[:,2].max()),
                given_far_z=float(target.line.position(np.asarray(1.))[1]+.2))


def chords_chunk(tree,P,N,tau,lo,hi):
    count=bad=0;worst=0.;witness=None
    for i in range(lo,hi):
        js=np.asarray(tree.query_ball_point(P[i],2*tau+1.e-10),dtype=int)
        js=js[js>i]
        if not len(js):
            continue
        d=P[js]-P[i]
        e=2*tau*np.maximum(abs(d@N[i]),abs(np.einsum('ij,ij->i',d,N[js])))-np.einsum('ij,ij->i',d,d)
        count+=len(js);bad+=int(np.count_nonzero(e>5.e-12));m=int(np.argmax(e))
        if e[m]>worst:
            worst=float(e[m]);witness=(i,int(js[m]))
    return dict(pairs=count,bad=bad,worst=worst,witness=witness)


def period_check(build,phase,degree,q,true,order):
    if phase==0. and not np.any(q):
        return dict(order=order,known_zero_source_increment=True,maximum_position_increment_difference=0.)
    # Independent integrals of the continuous target speed, measured against the actual
    # finite representative. The two Gauss orders have distinct identities in the ledger.
    from r775_periodic_material_controls import actual_cuts
    e=true['ell'][::5];s=true['sigma'][::6]
    half=build.ring.length/2.
    s=np.unique(np.r_[0.,s,half])
    cuts=np.unique(np.r_[actual_cuts(build,degree)[1],s])
    x,w=native.weak.physical.quadrature(order)
    dh=np.diff(cuts)/2.
    points=(cuts[:-1,None]+dh[:,None]*(1.+x)).ravel()
    fre=np.flatnonzero((e>native.HC)&(e<native.FREE))
    delta=np.zeros((len(e),len(s),2));indices=np.searchsorted(cuts,s)
    for i in range(0,len(fre),4):
        rows=fre[i:i+4]
        field=native.native(build,phase,e[rows],points)
        integrand=primitive.field_at_nodes(dict(source=field),degree,q)[0]
        pieces=np.einsum('rsqi,q,s->rsi',integrand.reshape(len(rows),len(dh),order,2),w,dh)
        prefix=np.concatenate((np.zeros((len(rows),1,2)),np.cumsum(pieces,axis=1)),axis=1)
        delta[rows]=prefix[:,indices]-.5*prefix[:,-1:]
    ref=native.native(build,phase,e,s)['ref'][0,...,1:]
    col=np.searchsorted(true['sigma'],s)
    real=true['jets'][0,::5][:,col,1:]
    return dict(order=order,ell=e,sigma=s,continuous_increment_quadrature=delta,
                actual_representative_increment=real-ref,
                maximum_position_increment_difference=float(np.linalg.norm(real-(ref+delta),axis=-1).max()))

def qualify(paid,build,phase,degree,q,key,fields,prior_hulls):
    # The independent, refined representative is evaluated on exactly the same physical points.
    raw=[]
    for ref in (1,2):
        node,sample=fields('qualification',ref)
        sk=key+[ref]
        def jets():
            j,_=primitive.evaluate(node,sample,degree,q,True)
            data=sample['source']
            given=(data['ell']<=native.HC)|(data['ell']>=native.FREE)
            sleeve=primitive.forced_mask(sample)
            return dict(jets=np.asarray(j),source=data['source'],sigma=data['sigma'],ell=data['ell'],
                        forced_errors=[float(np.linalg.norm((a-b)[sleeve],axis=-1).max(initial=0.))
                                       for a,b in zip(j,data['ref'],strict=True)],
                        given_errors=[float(np.linalg.norm((a-b)[given],axis=-1).max(initial=0.))
                                      for a,b in zip(j,data['ref'],strict=True)])
        true=paid.get('r775_six_same_representative_jets',sk,jets)
        raw.append(true)
    diffs=np.linalg.norm(raw[0]['jets']-raw[1]['jets'],axis=-1).max(axis=(1,2))
    integrals=[paid.get('r775_independent_angular_primitive',key+[n],lambda n=n:period_check(build,phase,degree,q,raw[0],n)) for n in (6,10)]
    period_error=0. if integrals[0].get('known_zero_source_increment') else float(np.linalg.norm(
        integrals[0]['continuous_increment_quadrature']-integrals[1]['continuous_increment_quadrature'],axis=-1).max())
    reports=[]
    for ref,true in zip((1,2),raw,strict=True):
        sk=key+[ref];j=true['jets']
        shell=paid.get('r775_complete_two_disks_cylinder',sk,
                       lambda:complete_shell(build,phase,j,true['source'],true['sigma']))
        P,N=shell['P'],shell['N'];tree=cKDTree(P)
        parts=[]
        for lo in range(0,len(P),256):
            hi=min(lo+256,len(P))
            parts.append(paid.get('r775_ordered_normal_pairs',sk+[lo,hi],
                                  lambda:chords_chunk(tree,P,N,1/10.4,lo,hi)))
        worst=max(parts,key=lambda p:p['worst'])
        hulls=[shell['source_hull'],shell['hull']]
        for previous in prior_hulls:
            hulls.append(paid.get('r775_accepted_physical_hull',previous+[ref],None))
        vertices=paid.get('r775_accepted_physical_hull',sk,lambda:shell['hull'])
        D=paid.get('r775_scanned_all_pose_diameter',sk+[prior_hulls],
                   lambda:float(physics.diameter(np.vstack(hulls))))
        held_ok=.67>.2*D
        support_ok=phase!=1. or shell['given_far_z']-.251>.3*D
        sampled_gates=(shell['disk_metric_max']<=1.e-6 and shell['max_abs_curvature']<=10.4
                       and not any(part['bad'] for part in parts) and 1/10.4>=.03*D
                       and held_ok and support_ok and max(true['forced_errors'])<=1.e-6
                       and max(true['given_errors'])<=1.e-6)
        reports.append(dict(finite_sample_gates=sampled_gates,refinement=ref,metric=shell['disk_metric_max'],curvature=shell['max_abs_curvature'],
                            pose_union_diameter=D,given_far_z=shell['given_far_z'],actual_hull_vertices=len(vertices),
                            source_zmax_sample=shell['source_zmax_sample'],source_zmax_bound=.251,
                            original_held_diameter_lower=.67,halfturn_materialized=True,
                            lower_visible_end_support=shell['given_far_z']-.251 if phase==1 else None,
                            tested_ordered_signs='both at both endpoints',normal_ball_radius=1/10.4,
                            sampled_pairs=sum(p['pairs'] for p in parts),bad_pairs=sum(p['bad'] for p in parts),
                            maximum_squared_excess=worst['worst'],witness=worst['witness'],
                            forced_six_errors=true['forced_errors'],prescribed_six_errors=true['given_errors']))
    return dict(physical=reports,two_representative_six_jet_maxima=diffs,
                independent_angular_primitive_position_errors=[x['maximum_position_increment_difference'] for x in integrals],
                independent_angular_quadrature_difference=period_error,
                single_representative_curl='zero by equality of its actual mixed derivative',
                continuous_all_material_time_reach_and_refinement='open',README_complete=False)
