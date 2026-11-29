"""R865 stationary broad bottom, source metric and remeshing of the received true R860 upper surface."""
from fractions import Fraction as Q

import numpy as np
from scipy.spatial import Delaunay, cKDTree

from r860_marked_shell_and_world_constraints import TAU, ordered, triangle_distance

BOTTOM = float(-.81)
HEIGHT, RADIUS, SHIFT = Q(1, 5), Q(3, 10), Q(73, 200)
CENTERS = ((0., -float(SHIFT)), (0., float(SHIFT)))


def graph(xy):
    """Six traces (b,b_x,b_y,b_xx,b_xy,b_yy), both true principal curvatures, outward normal and new g."""
    xy = np.asarray(xy, dtype=float)
    if xy.ndim != 2 or xy.shape[1] != 2:
        raise ValueError("bottom must be evaluated at original horizontal coordinates")
    size = len(xy)
    H, r = float(HEIGHT), float(RADIUS)
    b = np.full(size, BOTTOM)
    grad = np.zeros((size, 2))
    hess = np.zeros((size, 2, 2))
    label = np.zeros(size, dtype=np.int8)
    for sign, center in zip((-1, 1), CENTERS, strict=True):
        d = xy-center
        a = 1-np.sum(d*d, axis=1)/(r*r)
        hit = a > 0
        z = np.maximum(a, 0.)
        b -= H*z**2.5
        grad += 5*H/r**2*z[:,None]**1.5*d
        hess += 5*H/r**2*(z[:,None,None]**1.5*np.eye(2) -
                            3/r**2*np.sqrt(z)[:,None,None]*d[:,:,None]*d[:,None,:])
        label[hit] = sign
    g = np.eye(2) + grad[:,:,None]*grad[:,None,:]
    normal = np.column_stack((grad, -np.ones(size)))
    speed = np.linalg.norm(normal, axis=1)
    normal /= speed[:,None]
    chol = np.linalg.cholesky(g)
    left = np.linalg.solve(chol, -hess/speed[:,None,None])
    sym = np.linalg.solve(chol, left.transpose(0,2,1)).transpose(0,2,1)
    k = np.linalg.eigvalsh((sym+sym.transpose(0,2,1))/2)
    six = np.column_stack((b, grad, hess[:,0,0], hess[:,0,1], hess[:,1,1]))
    return dict(six=six, metric=g, normal=normal, principal=k, lobe=label)


def replace_bottom(old, rings=12, circle_nodes=64):
    """Keep every original upper triangle and its registered point; the two broad graphs use new nodes."""
    if rings < 4 or circle_nodes < 16:
        raise ValueError("at least four radial levels and sixteen azimuths required")
    label = np.asarray(old['label'])
    split = int(np.flatnonzero(label >= 3)[0])
    if np.any(label[:split] > 2) or np.any(label[split:] < 3):
        raise ValueError("unrecognized received R860 bottom layout")
    n = len(old['material_phi'])
    last = np.arange(split-n, split)
    if not np.all(label[last] == 2):
        raise ValueError("received true circular end row is absent")
    last_xy = np.asarray(old['points'])[last,:2]
    rb = float(old['profile']['radial'][-1])
    if rb <= .829 or not np.allclose(np.linalg.norm(last_xy,axis=1), rb, atol=3e-13, rtol=0):
        raise ValueError("wrong original stationary side endpoint circle")
    phi = 2*np.pi*np.arange(circle_nodes)/circle_nodes
    unit = np.stack((np.cos(phi), np.sin(phi)), axis=1)
    cloud = [np.zeros((1,2))]
    for rad in rb*np.arange(1,rings)/rings:
        cloud.append(rad*unit)
    for center in CENTERS:
        cloud.append(np.asarray([center]))
        for frac in np.arange(1, rings+1)/rings:
            cloud.append(center+float(RADIUS)*frac*unit)
    xy = np.unique(np.vstack(cloud),axis=0)
    # On a coarse n-gon an interior node near a side can lie outside its last
    # chord. Reject it, preserving the literal cyclic stitching of the two meshes.
    a = last_xy
    e = np.roll(a,-1,axis=0)-a
    tests = ((xy[:,None,1]-a[:,1])*e[:,0]-(xy[:,None,0]-a[:,0])*e[:,1])
    xy = xy[np.all(tests>1.e-13,axis=1)]
    points2 = np.vstack((last_xy,xy))
    fac = Delaunay(points2).simplices.copy()
    d = points2[fac[:,1]]-points2[fac[:,0]]
    b = points2[fac[:,2]]-points2[fac[:,0]]
    plus = d[:,0]*b[:,1]-d[:,1]*b[:,0]>0
    fac[plus] = fac[plus,::-1]
    real = np.r_[last,np.arange(split,split+len(xy))]
    # The old triangulated bottom may contain an ear with all three vertices
    # on last. Discard every triangle wholly contained in the old bottom.
    original_faces = np.asarray(old['faces'])
    keep = original_faces[np.any(original_faces<last[0],axis=1)]
    if np.any(keep>=split):
        raise ValueError("an old marked vertex was used outside its bottom")
    G = graph(xy)
    out = dict(old)
    out.update(points=np.vstack((old['points'][:split],np.column_stack((xy,G['six'][:,0])))),
               normals=np.vstack((old['normals'][:split],G['normal'])),
               curvature=np.r_[old['curvature'][:split],np.max(abs(G['principal']),axis=1)],
               label=np.r_[label[:split],np.where(G['lobe']!=0,4,3)],
               faces=np.vstack((keep,real[fac])), bottom_row=last, bottom_first=split,
               new_bottom_physical=G)
    edges = np.sort(np.vstack((out['faces'][:,[0,1]],out['faces'][:,[1,2]],out['faces'][:,[2,0]])),axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    if np.any(counts != 2):
        raise ArithmeticError("stitched bottom is not a closed triangle complex")
    return out


def recapped_pair(parent_record,rings=12,circle_nodes=64):
    """Both endpoint images use exactly the same new physical bottom and its marked labels."""
    first = replace_bottom(parent_record['mesh'],rings,circle_nodes)
    second = dict(first)
    source = parent_record['opposite_mesh']
    end = first['bottom_first']
    if not np.array_equal(source['points'][source['label']==2],first['points'][first['label']==2]):
        raise ValueError("the original endpoint phases do not share the stationary side")
    for item in ('points','normals','curvature'):
        second[item] = first[item].copy()
        second[item][:end] = source[item][:end]
    second['phase'] = source['phase']
    return first,second


def changed_pairs(mesh):
    p=mesh['points'];normals=mesh['normals'];first=mesh['bottom_first']
    tree=cKDTree(p[:first]);peak=[None,None]
    count=0;worst=[0,0]
    for i in range(first,len(p)):
        for j in tree.query_ball_point(p[i],2*TAU*(1+1.e-12)):
            d=p[j]-p[i];d2=d@d
            if d2<=0:raise ValueError('different broad and retained labels coincide')
            for a,b,ratio in ((i,j,2*TAU*(d@normals[i])/d2),(j,i,-2*TAU*(d@normals[j])/d2)):
                for k,sg in enumerate((1.,-1.)):
                    score=sg*ratio
                    if score>1:worst[k]+=1
                    if peak[k] is None or score>peak[k][0]:peak[k]=[float(score),int(a),int(b),sg]
            count+=2
    return dict(peaks=peak,ordered_candidates=count,violations=worst,
                both_bottom_analytic_ratio_upper=TAU/.09)


def geometry(mesh,original):
    from scipy.spatial import ConvexHull
    from scipy.spatial.distance import cdist
    xyz=mesh['points'];live=mesh['label']<=1
    lo,hi=xyz[live,2].min(),xyz[live,2].max()
    rho=np.linalg.norm(xyz[live,:2],axis=1).max()
    revolved={k:v for k,v in original['revolved'].items()
              if k.startswith(('active_to_circle','circle_to_active','active_top','top_active'))}
    # These unchanged full circles include every azimuth. The original bottom rings do not.
    def diameter_pair(a,b):
        aa=a[ConvexHull(a).vertices];bb=b[ConvexHull(b).vertices]
        best=(-1.,0,0)
        for i in range(0,len(aa),256):
            row=cdist(aa[i:i+256],bb);j,k=np.unravel_index(row.argmax(),row.shape)
            if row[j,k]>best[0]:best=(float(row[j,k]),i+int(j),int(k))
        return dict(length=best[0],first=aa[best[1]],second=bb[best[2]])
    a,b=xyz[live],xyz[~live]
    ar=np.column_stack((np.linalg.norm(a[:,:2],axis=1),a[:,2]))
    br=np.column_stack((-np.linalg.norm(b[:,:2],axis=1),b[:,2]))
    diameter_classes=dict(active=original['diameter']['active'],stationary=diameter_pair(b,b),
                          mixed_all_azimuth=diameter_pair(ar,br))
    old=original['ordered_nodes']
    different_native_azimuth=float(mesh['phase'])!=float(original['mesh']['phase'])
    if different_native_azimuth:
        end=mesh['bottom_first']
        old=ordered(dict(points=xyz[:end],normals=mesh['normals'][:end]),TAU)
    # Every retained native pair remains below the OLD complete maximum, even
    # when its extremal site was a removed micro-mark. Record that possible slack.
    boundary=mesh['bottom_first']
    proof=[dict(bound=p[0],witness_retained=p[1]<boundary and p[2]<boundary,
                original_site_pair=p[1:3]) if p is not None else None for p in old['peak']]
    return dict(new_to_retained=changed_pairs(mesh),original_retained_nodal_bound=proof,
                received_retained_circles_all_azimuth=revolved,received_circular_witnesses_in_phase=original['mesh']['phase'],
                retained_node_bound_remeasured_at_unpaid_opposite_azimuth=different_native_azimuth,
                finite_three_diameter_classes=diameter_classes,abs_curvature=float(mesh['curvature'].max()),
                samples=dict(zmin=float(lo),zmax=float(hi),rmax=float(rho)),
                new_bottom_global_normal_ball=.09,new_bottom_side_minimum_horizontal_separation=.164,
                sampled_bottom_active_gap=float(lo-BOTTOM),bottom_samples=int(np.sum(mesh['label']>=3)),
                whole_surface_continuous_reach=False)


def two_directions(first,second):
    rows = []
    for m,other in ((first,second),(second,first)):
        active = np.flatnonzero(m['label']<=1)
        p = m['points'][active]
        preliminary = cKDTree(other['points']).query(p)[0]
        candidates = np.unique(np.r_[active[np.argsort(preliminary)[-12:]],
                                     active[np.argmax(p[:,2])],active[np.argmin(p[:,2])]])
        for i in candidates:
            l,u,face,bary = triangle_distance(m['points'][i],other['points'][other['faces']])
            rows.append(dict(phase=float(m['phase']),source_vertex=int(i),point=m['points'][i],
                             lower=l,upper=u,face=face,barycentric=bary))
    return rows
