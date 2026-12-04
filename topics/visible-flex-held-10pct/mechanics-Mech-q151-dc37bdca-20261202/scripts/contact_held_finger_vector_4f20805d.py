"""Resultant on each spherical finger from the actual unilateral, weighted pressure vectors."""
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw

def finger_vectors(contact,x,theta,d,penalty,stats,guard):
    from contact_loaded_tangent_4f20805d import visit
    from contact_waist_4f20805d import rotate_z,SIGNS
    rot=rotate_z(np.eye(3),theta).T
    sums=np.zeros((2,3));integrated=np.zeros(2);nodes=np.zeros(2,dtype=int)
    def consume(band,r,u,factor,take,finger,p,q,n,jac,offset,direction,distance,gap,kw,axis,near):
        active=gap>0
        load=kw[active]*gap[active]
        lab=direction[active]@rot.T
        sums[finger]-=np.sum(load[:,None]*lab,axis=0)
        integrated[finger]+=np.sum(load);nodes[finger]+=len(load)
    _,activity=visit(contact,x,theta,d,penalty,0.,consume,guard=guard)
    check(np.allclose(sums.sum(axis=0),stats['pose_force_N'],atol=2e-8,rtol=2e-7),'Different whole world force')
    fingers=[]
    for i,f in enumerate(stats['fingers']):
        outward=SIGNS[i]*sums[i,1]
        check(nodes[i]==f['active_nodes'] and np.isclose(outward,f['outward_center_force_N'],atol=2e-8,rtol=2e-7) and
              np.isclose(integrated[i],f['pressure_normal_force_N'],atol=2e-8,rtol=2e-7),'Different force on finger '+str(i))
        fingers.append(dict(label='plus' if SIGNS[i]>0 else 'minus',resultant_on_finger_world_N=sums[i].tolist(),
                   magnitude_N=float(np.linalg.norm(sums[i])),opening_axis_reaction_N=float(outward),
                   integrated_normal_pressure_N=float(integrated[i]),active_nodes=int(nodes[i])))
    return dict(x_sha256=raw(x),d_sha256=raw(d),theta_radians=float(theta),penalty_N_per_mm3=penalty,
              world_axes='laboratory x,y,z; the two finger opening axes are +y and -y',
              force_on_both_fingers_world_N=sums.sum(axis=0).tolist(),fingers=fingers,activity=activity,
              scope='Forces exerted by the shell on each spherical pad. The total on the shell has opposite sign.')

def optional_vectors(contact,x,theta,d,penalty,stats,guard):
    try:
        return dict(checked=True,actual=finger_vectors(contact,x,theta,d,penalty,stats,guard))
    except (ValueError,RuntimeError,AssertionError,KeyError) as error:
        return dict(checked=False,error=type(error).__name__,message=str(error)[:500],x_sha256=raw(x),d_sha256=raw(d))
