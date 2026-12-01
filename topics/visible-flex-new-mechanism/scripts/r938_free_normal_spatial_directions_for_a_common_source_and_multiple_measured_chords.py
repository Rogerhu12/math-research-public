"""Joint physical tangent, metric and spatial chord directions with a free normal at each measured source."""
from itertools import combinations,product
import numpy as np
from scipy.optimize import linprog
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock
from r938_unregistered_whole_image_chords_for_the_true_strong_sphere_and_its_ellipsoidal_corrections import stencil


def append_overlapping_sites(patches,labels,radii):
    # These fields only multiply the two interior cubic Bernstein controls.
    # Their time-zero and time-one coefficients stay identically zero.
    from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
    out=list(patches)
    seen=set()
    for label in labels:
        label=tuple(label)
        if label in seen:continue
        seen.add(label)
        _,mid,err=material_point(label)
        for radius in radii:
            out.append(dict(label=list(label),center=list(map(float,mid)),radii=list(radius),ray_root_error=str(err),
                            source='independent interior-time physical field at a returned surface partner'))
    return out


def sampled_free_normal(d,rad,actual):
    # Numerical proposal only. The companion rational kernel decides a strict position exclusion.
    scale=(d*d).sum(axis=1)/(2*rad)
    if np.any(scale<=0):raise ArithmeticError('indistinguishable physical partners in the free-normal search')
    H=d/scale[:,None]
    combinations3=np.array(list(combinations(range(len(d)),3)),dtype=int)
    triples=H[combinations3]
    lengths=np.linalg.norm(triples,axis=2)
    ok=abs(np.linalg.det(triples))>1.e-12*np.prod(lengths,axis=1)
    vertices=[]
    if np.any(ok):
        A=triples[ok]
        for b,c in product((-1.,1.),repeat=2):
            rhs=np.broadcast_to([1.,b,c],(len(A),3))
            x=np.linalg.solve(A,rhs[...,None])[...,0]
            good=np.max(abs(x@H.T),axis=1)<=1.+1.e-7
            vertices.extend(x[good])
    if vertices:
        n=max(vertices,key=lambda x:float(x@x)).copy()
        n/=np.linalg.norm(n)
        if n@actual<0:n=-n
    else:n=actual.copy()
    return n,float(np.max(abs(H@n)))


def measurement(motion,v,g,contraction,pair,t,rad,derivatives):
    labels=stencil(*pair)
    motion.select(np.zeros_like(v),g,contraction)
    try:
        d=[];db=[];source_normal=None
        for label in labels:
            info=motion.setup_pair(tuple(pair[0]),tuple(label),8)
            if info is None or info['one_material_point']:raise ArithmeticError('duplicate stencil partner')
            Y=motion.field(info['line_seeds'],t)
            d.append(info['length']*(info['weights']@Y[:,1]))
            if derivatives:
                B=motion.shape_basis(info['line_seeds'],t)
                db.append(info['length']*(info['weights']@B[:,1]))
            if source_normal is None:
                from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import cofactor
                Z=motion.field(info['source_seeds'],t)
                normal=cofactor(Z[:,1].T)@info['nu']
                source_normal=normal/np.linalg.norm(normal)
        d=np.asarray(d);unit,score=sampled_free_normal(d,rad,source_normal)
        sq=(d*d).sum(axis=1);raw=2*rad*(d@unit)/sq
        rows=[]
        if derivatives:
            for k in np.argsort(-abs(raw))[:8]:
                for sign in (-1.,1.):
                    j=sign*np.outer(db[k],(2*rad*unit-2*raw[k]*d[k])/sq[k])
                    rows.append((3,float(sign*raw[k]),clock(t,3)[1:],np.zeros(v.shape[1]),j))
        return dict(source=pair[0],time=t,normal=unit.tolist(),actual_normal=source_normal.tolist(),
                    sampled_minimax=float(score),partners=labels,signed_values=raw.tolist()),rows
    finally:
        motion.select(v,g,contraction)


def fit(rows,v,g,width,peaks,trust_v,trust_g,visit):
    nv,ng=v[1:].size,g[1:].size
    active=[]
    for k,val,w,vr,gr in rows:
        if val<.53*peaks[k]:continue
        a=np.r_[(w[:,None]*vr).ravel(),(w[:,None,None]*gr).ravel()]/peaks[k]
        ep=np.zeros(4);ep[k]=-1.
        active.append((np.r_[a,ep],-val/peaks[k]))
    if not active:return None,None,dict(reason='no active rows')
    A,b=map(np.asarray,zip(*active,strict=True));n=nv+ng
    amp=np.maximum(1.,abs(A[:,:n]).max(axis=0))
    A[:,:n]/=amp
    G=np.column_stack((A[:,:n],-A[:,:n],A[:,n:]))
    bounds=np.full_like(g[1:],trust_g)
    bounds[-1,width:]=0.
    limits=[(0.,trust_v)]*nv+[(0.,float(x)) for x in bounds.ravel()]
    wt=((1.,.40,.48,.35),(.95,.6,.55,.25),(1.,.35,.5,.7))[visit%3]
    sol=linprog(np.r_[np.full(2*n,.00032),wt],A_ub=G,b_ub=b,
        bounds=limits+limits+[(0.,1.05)]*4,method='highs')
    meta=dict(success=bool(sol.success),message=sol.message,rows=len(b))
    if not sol.success:return None,None,meta
    d=(sol.x[:n]-sol.x[n:2*n])/amp
    dv=np.zeros_like(v);dg=np.zeros_like(g)
    dv[1:]=d[:nv].reshape(v[1:].shape);dg[1:]=d[nv:].reshape(g[1:].shape)
    return dv,dg,dict(meta,predicted=(peaks*sol.x[-4:]).tolist(),
                      spatial_nonzero=int(np.count_nonzero(dg)),registration_nonzero=int(np.count_nonzero(dv)))
