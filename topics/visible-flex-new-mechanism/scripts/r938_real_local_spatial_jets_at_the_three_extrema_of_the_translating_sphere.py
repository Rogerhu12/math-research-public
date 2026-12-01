"""Independent local spatial two-jets based on all three actual translating-sphere extrema."""
import numpy as np
from r938_bound_all_ordered_contacts_of_the_translating_sphere_by_a_true_witness_radius import BoundedContacts
from r938_all_labelled_pairs_and_four_independent_geometry_bounds_on_the_translating_sphere import FreeRolling
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import chart,prod,compose

def sites(donor,maximum):
    rows=[r for r in donor['selected']+donor['independent'] if r['time']>0.]
    first=[max(rows,key=lambda r:r['operator']),max(rows,key=lambda r:r['curvature'][0]),max(rows,key=lambda r:r['balls'][0])]
    result=[];points=[]
    labels=[first[0]['gram_peak'][0],first[1]['curvature'][1],*first[2]['balls'][1:3]]
    for r in first+sorted(rows,key=lambda r:max(r['operator'],r['curvature'][0],r['balls'][0]),reverse=True):
        labels.extend((r['minimum'][0],r['curvature'][1],*r['balls'][1:3],r['gram_peak'][0]))
    for label in labels:
        p=chart([label])[0,0]
        if all(np.linalg.norm(a-p)>.025 for a in points):
            result.append(tuple(label));points.append(p)
            if len(result)>=maximum:break
    return result

def insert(mesh,labels,radius):
    columns=[]
    for frame in chart(labels):
        e=frame[1]/np.linalg.norm(frame[1]);v=frame[2]-frame[2].dot(e)*e;v/=np.linalg.norm(v)
        d=mesh.material.copy();d[:,0]-=frame[0]
        x=d@e/radius;y=d@v/radius
        squared=sum(prod(z,z) for z in np.moveaxis(d,2,0))/radius**2
        t=np.maximum(0.,1.-squared[:,0])
        w=compose(squared,t**4,-4*t**3,12*t**2)
        columns.extend((w,prod(w,x),prod(w,y),.5*prod(w,prod(x,x)),prod(w,prod(x,y)),.5*prod(w,prod(y,y))))
    start=mesh.nvar
    mesh.extra=np.concatenate((mesh.extra,np.stack(columns,axis=2)),axis=2)
    mesh.nvar=mesh.old_n+mesh.extra.shape[2]
    mesh.new_cartesian_indices=np.arange(start,mesh.nvar,dtype=int)
    mesh.phase=None;mesh.cache=None;mesh.packets={};mesh.reg_key=None
    return start

class LocalRolling(FreeRolling):
    def attach_contacts(self):self.short=BoundedContacts(self)

def attach(meshes,centers,newcenters,peaks,strength,amplitude,active,radius):
    union=set()
    for mesh in meshes:
        mesh.attach_contacts()
        for quad in mesh.short.tables:union.update(quad.labels)
    if not union:return 0
    companion=FourMobile(2,union,centers,newcenters,peaks,[],independent=False)
    insert(companion,active,radius)
    companion.choose(strength);companion.choose_section(amplitude)
    if any(companion.nvar!=m.nvar for m in meshes):
        raise ArithmeticError('short-path spatial basis differs from its physical surface')
    for mesh in meshes:mesh.short.attach(companion)
    return len(union)
