"""Conditional bounds for directed image distance when the target shell has the required reach."""
import numpy as np
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist

from r935_ordered_ball_and_reference_diameter_convex_cuts import diameter_pair


def normal_sign(cloud):
    start=(2*cloud.nr-1)*cloud.np
    top_count=len(cloud.full['caps'][0]['six'])
    sign=np.ones(len(cloud.Y))
    sign[cloud.nr*cloud.np:start]=-1.
    sign[start:start+top_count]=-1.
    return sign


def extent(cloud,gradient):
    x=cloud.Y[:,0]
    diameter,pair=diameter_pair(x)
    i,j=pair
    if not diameter>0:
        raise ValueError('degenerate diameter')
    if gradient:
        change=cloud.columns(pair)[:,:,0]
        derivative=(change[0]-change[1])@((x[i]-x[j])/diameter)
    else:
        derivative=None
    return float(diameter),[int(i),int(j)],derivative


def farthest(x,y):
    # Farthest points of a finite cloud are attained on its convex hull.
    hull=ConvexHull(y).vertices
    vertices=np.empty(len(x),dtype=int)
    distance=np.empty(len(x))
    block=max(1,500000//len(hull))
    for first in range(0,len(x),block):
        pts=x[first:first+block]
        edges=cdist(pts,y[hull],'sqeuclidean')
        chosen=np.argmax(edges,axis=1)
        stop=first+len(pts)
        vertices[first:stop]=hull[chosen]
        distance[first:stop]=np.sqrt(edges[np.arange(len(pts)),chosen])
    return distance,vertices


def bounds(source,target,D0,target_diameter,*,radius_fraction=.1):
    p=source.Y[:,0];q=target.Y[:,0];tau=radius_fraction*D0
    signs=normal_sign(target);normal=signs[:,None]*target.normal
    centers=q+tau*normal
    near,j=target.tree.query(p,workers=1)
    far,k=farthest(p,q)
    inner,l=cKDTree(centers).query(p,workers=1)
    outer,m=cKDTree(q-tau*normal).query(p,workers=1)
    span=target_diameter-far
    outer_clearance=outer-tau
    inner_plus=inner+tau;outer_plus=outer+tau
    inside=np.minimum(np.minimum(span,outer_clearance),inner_plus)
    outside=np.minimum(inner-tau,outer_plus)
    combined=np.minimum(near,np.maximum(inside,outside))
    if not np.isfinite(combined).all():
        raise ValueError('nonfinite witness bound')
    return dict(near=near,far=far,inner=inner,j=j,k=k,l=l,inside=inside,outside=outside,
                combined=combined,normal=normal,signs=signs,tau=tau,span=span,
                outer=outer,m=m,outer_clearance=outer_clearance,inner_clearance=inner-tau,
                inner_plus=inner_plus,outer_plus=outer_plus)


def score_at(source,target,tables,i,reference,target_extent,grad,radius_fraction=.1,motion_fraction=.3,
             *,fix_case=None,fix_partner=None):
    """Differentiate one chosen source, target feature and inside/outside branch at a fixed material label."""
    D0,pair0,dD0=reference;Db,pairb,dDb=target_extent;P=source.Y[i,0]
    X=target.Y[:,0];t=tables
    case=('inside' if t['inside'][i]>=t['outside'][i] else 'outside') if fix_case is None else fix_case
    if case not in ('inside','outside'):
        raise ValueError('unexpected component choice')
    options=('near','span','outer_clearance','inner_plus') if case=='inside' else ('near','inner_clearance','outer_plus')
    partner=min(options,key=lambda key:t[key][i]) if fix_partner is None else fix_partner
    if partner not in options:
        raise ValueError('invalid active branch')
    j=int(t['j'][i]);k=int(t['k'][i]);l=int(t['l'][i]);m=int(t['m'][i])
    val=float(t[partner][i]);H=motion_fraction*D0
    loc=dict(phase=source.beta,target_phase=target.beta,source=source.labels(i),near=target.labels(j),
             far=target.labels(k),inner=target.labels(l),outer=target.labels(m),target_inward_normal=t['normal'][l].tolist(),
             target_outward_normal=(-t['normal'][m]).tolist(),
             reference_diameter=D0,reference_diameter_pair=pair0,target_diameter=Db,target_diameter_pair=pairb,
             actual_near=float(t['near'][i]),actual_far=float(t['far'][i]),actual_inner=float(t['inner'][i]),
             actual_outer=float(t['outer'][i]),inside_diameter_bound=float(t['span'][i]),
             inside_threshold=float(t['inside'][i]),outside_threshold=float(t['outside'][i]),case=case,
             partner=partner,selected_bound=val,required=H)
    if not grad:
        return 1-val/H,None,loc
    Jp=source.columns([i])[0,:,0]
    if partner in ('inner_clearance','outer_clearance','inner_plus','outer_plus'):
        sign=1. if partner.startswith('inner') else -1.
        index=l if sign==1. else m
        J=target.columns([index])
        n=sign*t['normal'][index]
        dn=sign*t['signs'][index]*target.normal_jac([index],J)[0]
        offset=P-X[index]-t['tau']*n
        dpoint=Jp-J[0,:,0]-t['tau']*dn-radius_fraction*dD0[:,None]*n
        diameter_part=(1. if partner.endswith('plus') else -1.)*radius_fraction*dD0
    else:
        index=j if partner=='near' else k
        offset=P-X[index]
        dpoint=Jp-target.columns([index])[0,:,0]
        diameter_part=np.zeros_like(dD0) if partner=='near' else dDb
        if partner=='span':
            dpoint=-dpoint
    length=np.linalg.norm(offset)
    if length<=1e-13:
        raise ArithmeticError('selected witness distance has no unique differentiable direction')
    derivative=diameter_part+dpoint@(offset/length)
    return 1-val/H,-derivative/H+val*dD0/(H*D0),loc


def envelope(source,target,reference,opposite,gradient=False,*,max_options=5):
    """The best finite necessity over both orders. Each alternative is a separate sufficient trial objective."""
    candidates=[];summaries=[]
    for direction,(first,second,extentB) in enumerate(((source,target,opposite),(target,source,reference))):
        t=bounds(first,second,reference[0],extentB[0])
        i=int(np.argmax(t['combined']))
        try:
            value,jac,loc=score_at(first,second,t,i,reference,extentB,gradient)
        except ArithmeticError:
            value,jac,loc=score_at(first,second,t,i,reference,extentB,False)
            loc['derivative_unavailable']='zero selected offset'
        loc.update(direction=direction)
        summaries.append((float(value),jac,loc))
        # Each alternative corresponds to a particular material source and side, never all witnesses simultaneously.
        for case in ('inside','outside'):
            upper=np.minimum(t['near'],t[case])
            count=min(max_options,len(upper))
            active=np.argsort(upper,kind='stable')[-count:][::-1]
            for ix in active:
                ix=int(ix);cuts=[]
                partners=('near','span','outer_clearance','inner_plus') if case=='inside' else ('near','inner_clearance','outer_plus')
                for partner in partners:
                    try:
                        row=score_at(first,second,t,ix,reference,extentB,gradient,fix_case=case,fix_partner=partner)
                    except ArithmeticError:
                        # A zero distance is still represented in the finite bound. Its norm has no single gradient.
                        row=score_at(first,second,t,ix,reference,extentB,False,fix_case=case,fix_partner=partner)
                    row[2]['direction']=direction
                    cuts.append(row)
                candidates.append(dict(direction=direction,source=ix,case=case,score=max(x[0] for x in cuts),cuts=cuts))
    best=min(summaries,key=lambda z:z[0])
    candidates.sort(key=lambda z:z['score'])
    return best,summaries,candidates


def fixed_feature(clouds,loc):
    """Replay the same labeled partner, sign and diameter extremal pair on a changed true shell."""
    source,target=(clouds[0],clouds[1]) if loc['direction']==0 else (clouds[1],clouds[0])
    i,j=loc['reference_diameter_pair'];x=clouds[0].Y[:,0]
    D=np.linalg.norm(x[i]-x[j]);a,b=loc['target_diameter_pair'];v=target.Y[:,0]
    DB=np.linalg.norm(v[a]-v[b]);p=source.Y[loc['source']['vertex'],0];tau=.1*D;key=loc['partner']
    if key=='near':
        d=np.linalg.norm(p-v[loc['near']['vertex']])
    elif key=='span':
        d=DB-np.linalg.norm(p-v[loc['far']['vertex']])
    else:
        inner=key.startswith('inner');j=loc['inner' if inner else 'outer']['vertex']
        n=normal_sign(target)[j]*target.normal[j]*(1. if inner else -1.)
        d=np.linalg.norm(p-v[j]-tau*n)+(tau if key.endswith('plus') else -tau)
    return 1.-d/(.3*D)
