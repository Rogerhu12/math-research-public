"""R950 necessary Gram bounds across each actual current straight interval."""
import numpy as np


def gram(j):
    a=j[...,1:3,:]
    return a@a.swapaxes(-1,-2)


def relative_values(g,g0):
    L=np.linalg.cholesky(g0)
    h=np.linalg.solve(L,g-g0)
    h=np.linalg.solve(L,h.swapaxes(-1,-2)).swapaxes(-1,-2)
    return np.linalg.eigvalsh((h+h.swapaxes(-1,-2))/2)


def dwell_bounds(w,side,q,t,base=None):
    q=np.asarray(q,dtype=float)
    model=w.shell(side,t).model(q)
    if base is None:
        base=model if t==0 else w.shell(side,0.).model(q)
    counts=dict(requested_dwell_longitudes=6*len(q),zero_width=0,
                positive_but_three_distinct_labels_unrepresentable=0,
                evaluated_dwell_longitudes=0)
    worst={}
    for waypoint in range(6):
        start,_,length,_,_=model.segments[2*waypoint]
        a=start.v.real
        m=length.v.real
        ls=np.array([a+f*m for f in (.25,.5,.75)])
        valid=((m>0)&(a<ls[0])&(ls[0]<ls[1])&(ls[1]<ls[2])&(ls[2]<a+m))
        counts["zero_width"]+=int(np.sum(m==0))
        counts["positive_but_three_distinct_labels_unrepresentable"]+=int(np.sum((m>0)&~valid))
        ix=np.flatnonzero(valid)
        if not len(ix):
            continue
        counts["evaluated_dwell_longitudes"]+=len(ix)
        ls=ls[:,ix]
        label=ls.ravel()
        angle=np.tile(ix,3)
        j=model.read(label,angle).real.reshape(3,len(ix),6,3)
        initial=j if t==0 else base.read(label,angle).real.reshape(j.shape)
        g,g0=gram(j),gram(initial)
        rel=relative_values(g,g0)
        actual=np.max(abs(rel),axis=(0,2))
        h1=ls[1]-ls[0]
        h2=ls[2]-ls[1]
        wleft=h2/(h1+h2)
        wright=h1/(h1+h2)
        target=g0[:,:,1,1]
        weights=wleft*target[0]+target[1]+wright*target[2]
        vq2=np.sum(j[1,:,4]**2,axis=-1)
        initial_second=wleft*target[0]-target[1]+wright*target[2]
        quadratic=h1*h2*vq2
        angular=abs(quadratic-initial_second)/weights
        den=np.sqrt(g0[0,:,0,0]*g0[0,:,1,1])+np.sqrt(g0[2,:,0,0]*g0[2,:,1,1])
        mixed=abs(g0[0,:,0,1]-g0[2,:,0,1])/den
        cur=g[:,:,1,1]
        roundoff_qq=abs(wleft*cur[0]-cur[1]+wright*cur[2]-quadratic)
        roundoff_lq=abs(g[0,:,0,1]-g[2,:,0,1])
        for key,measure in (("quadratic_lower",angular),("mixed_lower",mixed),
                            ("represented_actual_operator",actual),
                            ("same_field_quadratic_law_error",roundoff_qq),
                            ("same_field_constant_mixed_error",roundoff_lq)):
            k=int(np.argmax(measure))
            value=float(measure[k])
            if not np.isfinite(value):
                raise ArithmeticError("nonfinite actual straight-interval comparison")
            if key not in worst or value>worst[key]["value"]:
                row=dict(value=value,waypoint=waypoint,psi=float(q[ix[k]]),phase=float(t),
                         upper_to_lower_arclength=(w.edge+ls[:,k]).tolist(),
                         initial_qq=target[:,k].tolist(),initial_lq=g0[:,k,0,1].tolist(),
                         actual_qq=cur[:,k].tolist(),actual_lq=g[:,k,0,1].tolist(),
                         represented_actual_operator=float(actual[k]),
                         actual_world_direction_derivative_squared=float(vq2[k]),
                         dwell_start=float(w.edge+a[ix[k]]),dwell_length=float(m[ix[k]]))
                worst[key]=row
    return dict(**counts,worst=worst)
