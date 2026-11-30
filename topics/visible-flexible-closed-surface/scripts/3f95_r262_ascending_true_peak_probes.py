"""Find material radii to test with the independent outward-rounded complete parent verifier."""
import numpy as np


def select(candidates,limit):
    selected=[]
    for value,t,u in sorted(candidates,reverse=True):
        if any(abs(t-v[1])<3e-3 and abs(u-v[2])<5e-3 for v in selected):
            continue
        selected.append((float(value),float(t),float(u)))
        if len(selected)>=limit:break
    return selected


def find(fixed,build,x,original):
    # Folding proposes search points. Every reported value comes from reevaluating
    # the complete physical position on the resulting material points.
    points=[]
    for row in original:
        t,u=row["gram_at"]
        fold=np.arccos(np.clip(np.cos(3*u),-1.,1.))/3
        points.append((row["gram"],t,fold))
    seeds=select(points,12)
    proposed=set()
    history=[]
    for rt,ru in ((.007,.018),(.00175,.0045),(.0004375,.001125)):
        offsets=np.linspace(-1.,1.,9)
        ts=np.unique(np.clip(np.concatenate([t+rt*offsets for _,t,u in seeds]),0.,1.))
        us=np.unique(np.clip(np.concatenate([u+ru*offsets for _,t,u in seeds]),0.,np.pi/3))
        model=build(ts,us)
        forms=fixed.forms(model,fixed.physical(model,x))
        peak=fixed.op(forms)
        if peak.shape!=(len(ts),len(us)) or not np.isfinite(peak).all():
            raise ArithmeticError("Different physical crown grid or nonfinite absolute peak")
        indices=np.argsort(-peak.max(axis=1),kind="stable")
        candidates=[]
        for i in indices:
            for k in np.argsort(-peak[i],kind="stable")[:8]:
                candidates.append((peak[i,k],ts[i],us[k]))
        seeds=select(candidates,12)
        for _,t,u in seeds[:5]:proposed.add(t)
        history.append(dict(radial_count=len(ts),angular_count=len(us),
                            peak=seeds[0][0],t=seeds[0][1],u=seeds[0][2]))
    return dict(radial_proposals=sorted(proposed),observations=history)
