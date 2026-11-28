"""A nested R779 position. Its old part retains the exact R775 finite tensor representative."""
import numpy as np

import r775_periodic_material_controls as controls
import r775_same_position_primitive as old
import r775_true_annulus_data as native


FIRST=216
forced_mask=old.forced_mask
gram=old.gram
gram_columns=old.gram_columns


def project(q):
    if len(q) not in (218,1082):
        raise ValueError('R779 needs all original columns and two true axis columns')
    return np.concatenate((q[:FIRST],q[FIRST+2:]),axis=0),q[FIRST:FIRST+2]


def node_delta(newnode,degree,qo,theta):
    grid=newnode['source']
    _,s0=old.field_at_nodes(newnode,degree,qo)
    du=newnode['axes'][2]@theta
    xs=s0['xs']+du
    vsq=s0['vsq'];c0=s0['length_ratio'];v=s0['rotated']
    # Difference of squared speeds uses products of the actually differing axial components.
    r=-(2*s0['xs']+du)*du/vsq
    square=c0*c0+r
    risky=np.real(square)<.25*np.real(c0*c0)
    square=np.where(risky,(grid['h']-xs)*(grid['h']+xs)/vsq,square)
    if not np.isfinite(square).all() or np.min(np.real(square))<=0.:
        raise ValueError('R775 real projected angular chart margin failed')
    c=np.sqrt(square)
    dc=r/(c+c0)
    return dc[...,None]*v,dict(xs=xs,c=c,dc=dc,du=du,s0=s0,
                             minimum_relative_squared_speed=float(np.min(np.real(square))))


def delta_columns(node,degree,qcols,theta,state):
    s0=state['s0']
    ax,beta=old.split(qcols)
    dx0=controls.scalar_bundle(node['source'],degree,ax,False)[2]
    db=controls.scalar_bundle(node['source'],degree,beta,False)[0]
    du=node['axes'][2]@theta
    c=state['c'];xn=state['xs'];dc=state['dc']
    c0=s0['length_ratio'];x0=s0['xs'];v=s0['rotated']
    diff=(state['du']-x0*dc/c0)/c
    dscale=-(diff[...,None]*dx0+(xn/c)[...,None]*du)/s0['vsq'][...,None]
    return v[...,None]*dscale[...,None,:]+native.turn90(v)[...,None]*(dc[...,None]*db)[...,None,:]


def evaluate(node,sample,degree,q,want_second=True,state=None,variations=None):
    qo,theta=project(q)
    n0=node['original']
    n1=node['refined']
    if variations is None:
        original,base=old.evaluate(n0,sample,degree,qo,want_second)
        dy,inner=node_delta(n1,degree,qo,theta)
        outer=dict(original=base,refined=inner)
        if not np.any(theta):
            return original,outer
        amps=theta
    else:
        if state is None:
            raise ValueError('R779 complete variation requires its original residual state')
        deriv,amps=project(variations)
        original,_=old.evaluate(n0,sample,degree,qo,want_second,state['original'],deriv)
        inner=state['refined']
        dy=delta_columns(n1,degree,deriv,amps,inner)
        outer=state
    result=[]
    for i,(ld,sd) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[:len(original)]):
        yz=old.pull(sample['R1'][ld],sample['A1'][sd],dy)
        ax=sample['axes'][i]@amps
        additional=np.concatenate((np.expand_dims(ax,axis=2),yz),axis=2)
        result.append(original[i]+additional)
    return result,outer


def continuous_difference(grid,axes,degree,q):
    qo,theta=project(q)
    node=dict(source=grid,axes=axes)
    first=old.field_at_nodes(node,degree,qo)[0]
    if not np.any(theta):
        return first
    return first+node_delta(node,degree,qo,theta)[0]
