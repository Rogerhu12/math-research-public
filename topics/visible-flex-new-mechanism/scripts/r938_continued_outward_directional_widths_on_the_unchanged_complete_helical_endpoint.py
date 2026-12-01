"""Continue the retained terminal-image boxes at the unchanged helical endpoint."""
from collections import deque
from fractions import Fraction
import time
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,down
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    R,dot,packed,cylindrical,unit_directions)


def continue_cover(model, coefficients, old, maximum, seconds, fallback, checkpoint):
    d,dl,cos=unit_directions(16)
    center=np.asarray(old['slab_centers'])
    exact=Fraction(old['target'])
    fallback=Fraction(fallback)
    if not (0 < exact < fallback < model.l0) or len(center)!=len(d):
        raise ValueError('terminal directions, old capture target or initial diameter differ')
    data=old['frontier']
    if len(data)!=old['pending'] or any(len(c)!=5 for c in data):
        raise ValueError('missing original unresolved boxes')
    def thresholds(value):
        limit=Box(float(value)) if Fraction(float(value))==value else Box(down(float(value)))
        half=limit*Box(dl)*float(cos)/2
        return up(center-half.lo),down(center+half.lo)
    left,right=thresholds(exact)
    wide_left,wide_right=thresholds(fallback)
    low,high=np.minimum(d,0.),np.maximum(d,0.)
    queue=deque([*v,False] for v in data)
    visited=passed=0;depth=old['depth']
    start=time.monotonic()
    def receipt():
        remaining_wide=sum(not v[5] for v in queue)
        upper=exact if not queue else fallback if not remaining_wide else None
        delta=(model.l0-upper)/2 if upper is not None else Fraction(0)
        return dict(target=str(exact),fallback_target=str(fallback),visited=visited,contained=passed,
                    inherited_visited=old['visited'],inherited_contained=old['contained'],
                    original_pending=len(data),pending=len(queue),pending_wider=remaining_wide,
                    depth=depth,slab_centers=old['slab_centers'],frontier=[v[:5] for v in queue],
                    fallback_certified_on_frontier=[bool(v[5]) for v in queue],
                    terminal_upper=None if upper is None else str(upper),
                    initial_lower=str(model.l0),image_lower=str(delta),image_proved=delta>0)
    while queue and visited<maximum and time.monotonic()-start<seconds:
        n=min(len(queue),96,maximum-visited)
        batch=[queue.popleft() for _ in range(n)]
        boxes=np.asarray(batch)
        material=cylindrical(Box(boxes[:,0],boxes[:,1]),Box(boxes[:,2],boxes[:,3]))
        _,end,b=model.values(material)
        X=packed([z+dot(b,coefficients[:,i]) for i,z in enumerate(end)])
        size=np.maximum(abs(X.lo),abs(X.hi)).sum(axis=1)
        pad=up(32*np.finfo(float).eps*size+1.e-280)
        pmax=up(X.hi@high.T+X.lo@low.T+pad[:,None])
        pmin=down(X.lo@high.T+X.hi@low.T-pad[:,None])
        inside=np.all((pmax<=right)&(pmin>=left),axis=1)
        wide=np.all((pmax<=wide_right)&(pmin>=wide_left),axis=1)
        for ok,success,(l,r,a,b,k,already_wide) in zip(inside,wide,batch,strict=True):
            depth=max(depth,k)
            if ok:
                passed+=1
                continue
            mark=bool(already_wide or success)
            if r-l>=R*(b-a):
                m=(l+r)/2
                splittable=l<m<r
                children=((l,m,a,b,k+1,mark),(m,r,a,b,k+1,mark))
            else:
                m=(a+b)/2
                splittable=a<m<b
                children=((l,r,a,m,k+1,mark),(l,r,m,b,k+1,mark))
            if splittable:queue.extend(children)
            else:queue.append((l,r,a,b,k,mark))
        visited+=n
        if (visited//12000)!=((visited-n)//12000):
            checkpoint(receipt())
    return receipt()
