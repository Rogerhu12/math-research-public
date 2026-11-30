"""The union of the two real stationary grips and full two-direction registered mesh separation."""
import numpy as np
from scipy.spatial import cKDTree
from r885_complete_named_scientific_operands import aid
from r935_full_shape_and_material_search_on_the_circumference_reference import geometric as previous
from r935_closed_r937_core_and_two_true_wings import assembly
from r935_postregistered_shell_and_clamped_spatial_jets import point_mesh_distance

H_DIAMETER_LOWER=47/20


def separation(X,Z,stop):
    best=0.;witness=None;examined=0;largest_vertex_upper=0.
    for direction,A,B in ((0,X,Z),(1,Z,X)):
        p=A['V'][:,0];target=B['V'][:,0];tri=target[B['faces']]
        upper=cKDTree(target).query(p,k=1,workers=1)[0]
        centers=tri.mean(axis=1);rad=np.linalg.norm(tri-centers[:,None,:],axis=2).max(axis=1)
        tree=cKDTree(centers);maximum=float(np.max(rad))
        largest_vertex_upper=max(largest_vertex_upper,float(np.max(upper)))
        for i in np.argsort(-upper):
            if upper[i]<=best:break
            # Any triangle that can improve on the nearest vertex is included.
            indices=tree.query_ball_point(p[i],float(upper[i])+maximum+1e-12)
            if not indices:raise ArithmeticError('empty closest-triangle candidate set')
            tri1=tri[indices]
            box=np.maximum(np.maximum(tri1.min(axis=1)-p[i],p[i]-tri1.max(axis=1)),0.)
            keep=np.linalg.norm(box,axis=1)<=upper[i]+1e-12
            distance=point_mesh_distance(p[i],tri1[keep]);examined+=1
            if distance>best:
                best=distance;witness=dict(direction=direction,index=int(i),source=p[i].tolist(),distance=distance)
            if best>=stop:
                return dict(lower=best,witness=witness,reviewed_vertices=examined,all_vertex_maxima_requested=False)
    return dict(lower=best,witness=witness,reviewed_vertices=examined,all_vertex_maxima_requested=True,
                maximum_nearest_vertex_upper=largest_vertex_upper)


def geometric(S,observers,phases):
    results=previous(S,observers,phases)
    for o,row in zip(observers,results,strict=True):
        n=max(4,o.order+3);D=row['phases'][0]['diameter']
        # (0,.29,+/-47/40) belongs to the unmarked horizontal region on both
        # immutable caps, beyond the radius .265 containing all marked supports.
        target=.30*D;held=0.;winner=None
        ordered=sorted(enumerate(phases),key=lambda p:-abs(p[1]))
        for k,beta in ordered:
            if not beta or held>=target:continue
            def read():
                x=assembly(S,o.y,o.p,0.,n);z=assembly(S,o.y,o.p,beta,n)
                return separation(x,z,target)
            h=S.book.unit('two-way whole registered marked mesh separation at real phase',
                           [S.tag(),aid(o.y),aid(o.p),o.order,beta],read)
            row['phases'][k]['whole_body_separation']=h
            if h['lower']>held:held=h['lower'];winner=dict(beta=beta,witness=h['witness'])
        for phase in row['phases']:
            tau=.03*D
            phase['single_disk_diameter']=phase['grip'];phase['grip']=H_DIAMETER_LOWER
            phase['single_waist_witness']=phase['antipodal_actual_PL_distance']
            phase['maximum_physical_violation']=max(0.,phase['curvature_radius_product']-1.,
                .20*D-H_DIAMETER_LOWER,*[max(0.,-w['squared_clearance']/tau**2) for w in phase['both_ordered_balls']],
                *[float(np.max(abs(a))) for a in phase['hard_norm']])
        row.update(same_stationary_two_grips=True,grip_lower=H_DIAMETER_LOWER,
                   whole_body_hold_lower=held,maximizing_observed=winner,hold_required=target,
                   max_violation=max(0.,target-held,*[x['maximum_physical_violation'] for x in row['phases']]))
    return results
