"""Control true tangent frames at the attained physical initial end and bound overlapping corrections there."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import positive


def setup_endpoint_patches(rows,count):
    groups=sorted([r for r in rows if r['solver_geometric_time']==1.],key=lambda r:-r['operator'])
    if not groups:raise ValueError('no restored compact initial comparison')
    seed=[]
    for row in groups:
        seed.extend((row['gram_peak'][0],row['minimum'][0],row['component'][0]))
    for row in sorted(rows,key=lambda r:-r['operator']):
        seed.extend((row['gram_peak'][0],row['minimum'][0]))
    centers=[];locations=[]
    for label in seed:
        _,mid,err=material_point(tuple(label))
        p=np.asarray(mid,dtype=float)
        if any(np.linalg.norm((p-q)/[.077,.035,.045])<.54 for q in locations):continue
        locations.append(p)
        centers.append(dict(label=list(label),center=p.tolist(),radii=[.078125,.0390625,.046875],
                            ray_root_error=str(err),source='first derivatives at the true compact endpoint and nearby measured metric peaks'))
        if len(centers)==count:break
    return centers


def maximal_box_overlaps(patches):
    # Any simultaneously active group has intersecting coordinate intervals.
    # In each axis the largest lower endpoint belongs to every such closed interval.
    axes=[]
    for axis in range(3):
        intervals=[]
        for row in patches:
            c=F(float(row['center'][axis]));r=F(float(row['radii'][axis]))
            intervals.append((c-r,c+r))
        axes.append(set(sum(1<<i for i,(lo,hi) in enumerate(intervals) if lo<=t<=hi) for t,_ in intervals))
    masks=sorted({a&b&c for a,b,c in product(*axes)}-{0},key=int.bit_count,reverse=True)
    maximal=[]
    for mask in masks:
        if not any(mask&old==mask for old in maximal):maximal.append(mask)
    return [[j for j in range(len(patches)) if mask>>j&1] for mask in maximal]


def endpoint_bounds(receipt,v,g,groups):
    # On |x|<=1, psi=(1-|x|^2)^4. Its linear, pure quadratic and
    # mixed coordinate suprema are bounded by 4096/19683, 256/3125, 128/3125.
    w=[F(1),*[F(4096,19683)]*3,F(256,3125),F(128,3125),F(128,3125),F(256,3125),F(128,3125),F(256,3125)]
    norms=[]
    for site in g[-1].reshape(-1,10,3):
        norms.append(sum(s*sum(abs(F(float(x))) for x in row) for s,row in zip(w,site,strict=True)))
    eb=max((sum(norms[i] for i in ids) for ids in groups),default=F(0))
    D=F(receipt['complete_compact_diameter_upper'])
    required=max(F(0),1-(F(4,5)-2*eb)/D)
    u=1<<34;d=F(-(-required.numerator*u//required.denominator),u)
    A=F(receipt['material_lower'])-eb-d*D;E=F(receipt['image_lower'])-eb-d*D
    upper=(1-d)*D+2*eb;m=positive(v)
    return dict(axial_jacobian_lower=str(m),extra_uniform_contraction=str(d),true_xyz_displacement_budget=str(eb),
                material_lower=str(A),image_lower=str(E),complete_compact_diameter_upper=str(upper),
                qualified_endpoints=bool(m>0 and 0<=d<1 and A>=3*upper/10 and E>0 and upper<=F(4,5)))


def repair_compact_tangent(nets,v,g,first,last,trust):
    # Solve for true Cartesian first derivatives of the new endpoint patches
    # on both actual endpoint nets, in the fixed wide metric.
    designs=[];targets=[];peaks=[];unsupported=[]
    width=last-first
    for net in nets:
        r,packet,derivative=net.observe(1.,True);Y=packet['Y'];W=packet['W']
        T=np.einsum('nij,njd->nid',W,Y[:,1:3])
        A=np.einsum('nij,njk->nik',W,derivative[1][:,1:3,first:last])
        U,s,V=np.linalg.svd(T,full_matrices=False)
        err=abs(s*s-1.).max(axis=1)
        peak=float(err.max());peaks.append(peak)
        idx=np.flatnonzero(err>=.85*peak)
        top=int(np.argmax(err));gain=float(np.linalg.norm(A[top]))
        if gain==0:unsupported.append(list(net.view.labels[top]))
        if not len(idx):continue
        w=(err[idx]/peak)**8
        target=(U[idx]@V[idx]-T[idx])*w[:,None,None]
        designs.append((A[idx]*w[:,None,None]).reshape(-1,width))
        targets.append(target.reshape(-1,3))
    if not designs:return np.zeros_like(v),np.zeros_like(g),dict(reason='empty endpoint tangent rows')
    A=np.concatenate(designs);b=np.concatenate(targets);amp=np.maximum(1.,np.linalg.norm(A,axis=0))
    N=A/amp
    z=np.linalg.solve(N.T@N+1.e-3*np.eye(width),N.T@b)/amp[:,None]
    ratio=min(1.,trust/max(float(np.max(abs(z))),1.e-14))
    dg=np.zeros_like(g)
    for k,w in enumerate((0.,.12,.55,1.)):
        dg[k,first:last]=w*ratio*z
    return np.zeros_like(v),dg,dict(strategy='two-grid actual compact-plane polar recovery',actual_before=peaks,
        unsupported_active=unsupported,design_max=float(abs(A).max()),predicted_matrix_norm_change=float(np.linalg.norm(A@(ratio*z))),
        rows=len(b),direction_scale=ratio)
