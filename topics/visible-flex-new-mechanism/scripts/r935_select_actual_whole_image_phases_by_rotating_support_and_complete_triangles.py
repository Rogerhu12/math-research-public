"""Select whole-image phase candidates from the physical active cloud, then replay each chosen material phase."""
import numpy as np
from scipy.spatial import ConvexHull


def horizontal(cloud):
    """Extremal support directions of the projected moving mesh. The returned value is a phase hint."""
    n=(2*cloud.nr-1)*cloud.np
    active=cloud.Y[:n,0,:2];cap=cloud.Y[n:,0,:2]
    hull=ConvexHull(active)
    hs=np.linalg.norm(active,axis=1);i=int(np.argmax(hs))
    normal=hull.equations[:,:2];norm=np.linalg.norm(normal,axis=1)
    rhs=-hull.equations[:,2]/norm;f=int(np.argmin(rhs))
    unit=normal[f]/norm[f];p=active[i]/hs[i]
    # The two orders let the smaller unsigned rotation stay in [0,pi].
    ang=float(np.arctan2(abs(np.cross(np.r_[unit,0.],np.r_[p,0.])[2]),unit@p))
    return dict(beta=ang,highest=float(hs[i]),lowest=float(rhs[f]),predicted_side_gap=float(hs[i]-rhs[f]),
                static_radius=float(np.linalg.norm(cap,axis=1).max()),upper_vertex=i,
                lower_projection_edge=hull.simplices[f].tolist(),all_static_projections_inside=float(np.linalg.norm(cap,axis=1).max())<=float(rhs[f]))


def oblique(cloud,polar,angular):
    """Directional support of the rotating part and actual static caps in both macroscopic orders."""
    n=(2*cloud.nr-1)*cloud.np;active=cloud.Y[:n,0];cap=cloud.Y[n:,0]
    a=2*np.pi*np.arange(angular)/angular;cs=np.cos(a);sn=np.sin(a)
    best=None
    # Q_{-beta} is the ambient action, so the direction theta reads source support theta+beta.
    # For the two ordered tests both complete hulls include exactly the same fixed cap support at theta.
    for t in polar:
        r=np.sqrt(1.-t*t);normal=np.stack((r*cs,r*sn,np.full_like(cs,t)),axis=1)
        moving=(active@normal.T).max(axis=0);held=(cap@normal.T).max(axis=0)
        h0=np.maximum(moving,held)
        for k in range(1,angular//2+1):
            h1=np.maximum(np.roll(moving,-k),held);delta=h0-h1
            i=int(np.argmax(abs(delta)));value=float(abs(delta[i]))
            if best is None or value>best['predicted_side_gap']:
                best=dict(beta=float(2*np.pi*k/angular),predicted_side_gap=value,
                          direction=0 if delta[i]>=0 else 1,oblique_normal=normal[i].tolist())
    return best


def choose(source,zero,phase_values,make_cloud,*,old_required):
    """Rank true complete phases by actual upper distances, then read every pair which could beat the best witness."""
    from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import separation
    hp,ob=source.book.unit('continuous horizontal support hint and matched oblique hints from the true moving waist',
            [source.tag(),zero.grid.id,[-.7,-.35,0.,.35,.7],64],lambda:
            (horizontal(zero),oblique(zero,[-.7,-.35,0.,.35,.7],64)))
    available={float(C.beta):C for C in phase_values if C.beta>0}
    for info in (hp,ob):
        if info is not None and info['beta']>1e-9 and not any(abs(info['beta']-p)<1e-10 for p in available):
            available[info['beta']]=make_cloud(info['beta'])
    def vertex_bound(C):
        d0=C.tree.query(zero.Y[:,0],workers=1)[0].max()
        d1=zero.tree.query(C.Y[:,0],workers=1)[0].max()
        return max(float(d0),float(d1))
    upper={a:vertex_bound(C) for a,C in available.items()}
    # Keep the old pi result even if another angle wins. The bound covers all source vertices on either side.
    plan=[np.pi]+sorted((a for a in available if a!=np.pi),key=upper.get,reverse=True)
    best=0.;chosen=None;saved=[]
    for a in plan:
        if a!=np.pi and upper[a]<=best:
            saved.append(dict(beta=a,vertex_upper=upper[a],bounded=True));continue
        C=available[a]
        data=source.book.unit('two orders of the complete registered triangulation at one actual candidate phase',
                    [source.tag(),zero.grid.id,float(a)],lambda:separation(zero.full,C.full,np.inf))
        if data['witness'] is None:
            saved.append(dict(beta=a,vertex_upper=upper[a],distance=0.,witness=None));continue
        saved.append(dict(beta=a,vertex_upper=upper[a],distance=data['lower'],witness=data['witness']))
        if chosen is None or data['lower']>best:
            chosen=(C,data);best=data['lower']
    if chosen is None:raise ArithmeticError('no complete physical phase has a distinct sampled witness')
    return chosen,dict(horizontal_hint=hp,oblique_hint=ob,all_observed=saved,threshold=old_required,
                       maximum_over_continuous_times_certified=False)
