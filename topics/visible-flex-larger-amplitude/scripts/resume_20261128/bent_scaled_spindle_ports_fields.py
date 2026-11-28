"""One phase-dependent R796 sphere assembled from two world ports and a free waist."""
from functools import lru_cache

import numpy as np

import bent_spindle_cap_flare_fields as parent
import r796_spindle_cap_complete_lever as g
import r800_scaled_complete_left_transfer as ode
from r742_tilted_disk_two_jets import J, trig, gather

target,grid,apply,local,world,floor = (parent.target,parent.grid,parent.apply,
                                       parent.local,parent.world,parent.floor)
LANES = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def configure(design,conf):
    return dict(design,modes=conf["transfer_modes"],substeps=conf["transfer_substeps"],
                rtol=conf["transfer_rtol"],atol=conf["transfer_atol"])


def table(t,d,order):
    return ode.transfer(d["epsilon"],float(np.sin(t)**2),d["modes"],d["substeps"],
                        order,d["rtol"],d["atol"])


@lru_cache(maxsize=1024)
def pose(side,t,order):
    end = g.LEFT if side<0 else g.RIGHT
    x,y,c,s = g.lever.spine(J(np.array([end])),t,order)
    c,s = ode.scalar(c.v),ode.scalar(s.v)
    return (np.array([ode.scalar(x.v),ode.scalar(y.v),0.]),
            np.array([[c,-s,0.],[side*s,side*c,0.],[0.,0.,1.]]))


def move_jet(F,side,t,order):
    p0,M0 = pose(side,0.,order)
    pt,Mt = pose(side,t,order)
    q = F.copy()
    q[:,0] -= p0
    q = (q@M0.T)@Mt
    q[:,0] += pt
    return q


def left_cap_xy(chart,e,v,order):
    s,w = J(e,s=1.),J(v,a=1.)
    if chart.startswith("end"):
        _,loss = g.cylindrical_end(w,order)
        r = g.R-loss
    elif "cartesian" in chart:
        return s,w
    else:
        rb = g.R-g.end_limits(order)[1]
        r = rb-w if "normal" in chart else rb*w
    c,z = trig(s/g.R)
    return r*c,r*z


def scaled_left(chart,e,v,t,d,order):
    """Scaled local delta in the actual chart, including the finite join."""
    amp = float(np.sin(t)**2)
    eps = d["epsilon"]
    if chart.startswith("cap"):
        return ode.cap_delta(*left_cap_xy(chart,e,v,order),eps,amp,order)
    end = chart.startswith("end")
    y = ode.LENGTH-v if end else v+g.SHIFT-g.LEFT+ode.LENGTH
    data = np.zeros((len(e),6,3))
    inside = y>=0
    if np.any(inside):
        ten = table(t,d,order).tensor(e[inside],np.clip(y[inside],0.,ode.STOP))
        for k,(i,j) in enumerate(LANES):
            data[inside,k] = ten[i,j]*((-1)**j if end else 1)
    if end:
        # Exact Cartesian spindle jets on the collar. Blend the finite Fourier
        # discrepancy inside the first soft roll, with two vanishing end jets.
        width = g.SM/(2*d["substeps"])
        mask = y<width
        if np.any(mask):
            exact = ode.cap_delta(*left_cap_xy(chart,e[mask],v[mask],order),eps,amp,order)
            blend = g.old.step(J(y[mask],a=-1.)/width)
            for i in range(3):
                a = J(*exact[:,:,i].T)
                b = J(*data[mask,:,i].T)
                data[mask,:,i] = parent.stack(a+blend*(b-a),e[mask])
    return data


def port_difference(side,e,t,d,order):
    """All d_e^i d_s^j, i,j<=2, in the actual world frame at each mouth."""
    ss = 0. if side<0 else g.old.BEND
    s = np.full_like(e,ss)
    initial = g.lever.carrier_tensor(e,s,0.,order)
    moving = g.lever.carrier_tensor(e,s,t,order)
    p0,M0 = pose(side,0.,order)
    pt,Mt = pose(side,t,order)
    initial[0,0] -= p0
    result = (initial@M0.T)@Mt
    result[0,0] += pt
    if side<0:
        delta = table(t,d,order).tensor(e,np.full_like(e,ode.STOP))
        result += d["epsilon"]*(delta@Mt)
    return result-moving


def hermite(h):
    return (1-h*h*h*(10+h*(-15+6*h)),
            h+h*h*h*(-6+h*(8-3*h)),
            .5*h*h*(1-h)*(1-h)*(1-h))


def center(e,s,t,d,order):
    # Each port contains all nine angular/axial derivative combinations,
    # so F_ee, F_es, F_ss are derivatives of the same Hermite position.
    B = g.old.BEND
    q = g.lever.carrier("cylinder",e,s-g.SHIFT,t,order)
    x = J(s/B,a=1/B)
    for side,h in ((-1,x),(1,1-x)):
        change = port_difference(side,e,t,d,order)
        for j,poly in enumerate(hermite(h)):
            weight = (B if side<0 else -B)**j
            p = [np.broadcast_to(w,s.shape) for w in (poly.v,poly.a,poly.aa)]
            for lane,(i,k) in enumerate(LANES):
                q[:,lane] += (weight*p[k])[:,None]*change[i,j]
    return q


def base(chart,u,v,t,order,d):
    e,v = np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))
    shape = e.shape
    e,v = e.ravel(),v.ravel()
    F0 = target(chart,e,v,order)
    if not t:
        return F0.reshape(shape+(6,3))
    if chart=="cylinder":
        s = v+g.SHIFT
        left,right = s<=0,s>=g.old.BEND
    else:
        left = np.full(len(e),chart.endswith("-"))
        right = ~left
    out = np.empty_like(F0)
    if np.any(left):
        _,Mt = pose(-1,t,order)
        out[left] = move_jet(F0[left],-1,t,order)+d["epsilon"]*(
              scaled_left(chart,e[left],v[left],t,d,order)@Mt)
    if np.any(right):
        out[right] = move_jet(F0[right],1,t,order)
    mid = ~(left|right)
    if np.any(mid):
        out[mid] = center(e[mid],s[mid],t,d,order)
        if d["waist_seed"]:
            # Exactly the retained run59 interior launch, as one physical jet.
            seed = parent.base(chart,e[mid],v[mid],t,order,dict(d,stretch=1.))
            carrier = g.lever.carrier(chart,e[mid],v[mid],t,order)
            out[mid] += seed-carrier
    return out.reshape(shape+(6,3))


def names(level,d):
    keys = parent.names(level,d)
    if d["release"]:
        for side in ("left","right"):
            for m in range(level+4):
                for tr in range(2 if m else 1):
                    for j in range(3):
                        keys.append((side+"-port",m,tr,j))
            for i in range(level+3):
                for j in range(level+3-i):
                    keys.append((side+"-disk",i,j,0))
    return keys


def basis(chart,u,v,F,keys,d,order=20):
    if not d["release"]:
        return parent.basis(chart,u,v,F,keys,d,order)
    native = [k for k in keys if not k[0].endswith(("-port","-disk"))]
    original = parent.basis(chart,u,v,F,native,d,order)
    # The three world displacement components use the same scalar shape.
    B = np.zeros((len(u),6,len(keys)))
    B[:,:,:len(native)] = original[:,:,:,0]
    gate = J(*original[:,:,native.index(("ambient",0,0,0)),0].T)
    e = J(u/g.R,s=1/g.R)
    x = z = window = None
    if chart.startswith("cap"):
        x,z = left_cap_xy(chart,u,v,order)
        rb = g.R-g.end_limits(order)[1]
        x,z = x/rb,z/rb
        h = 1-x*x-z*z
        window = h*h*h
    for k,(kind,i,j,power) in enumerate(keys[len(native):],len(native)):
        if kind.endswith("-port") and chart=="cylinder":
            at = 0. if kind.startswith("left") else g.old.BEND
            q = J((v+g.SHIFT-at)/.23,a=1/.23)
            h = 1-q*q
            f = gate*h*h*h*trig(i*e)[j]*[1,q,q*q][power]
            mask = np.abs(q.v)<1
        elif kind.endswith("-disk") and chart.startswith("cap") and (
                 kind.startswith("left")==chart.endswith("-")):
            f = gate*window*parent.cheb(x,i)[i]*parent.cheb(z,j)[j]
            mask = (x.v*x.v+z.v*z.v)<1
        else:
            continue
        B[mask,:,k] = parent.stack(f,u)[mask]
    return np.broadcast_to(B[:,:,:,None],B.shape+(3,))


def image(chart,u,v,t,d,order,keys,coef):
    u,v = np.asarray(u),np.asarray(v)
    F = base(chart,u,v,t,order,d)
    if not t:
        return F
    key = (chart,u.shape,u.tobytes(),v.tobytes(),d["space"],tuple(keys))
    if key in parent._cache:
        B = parent._cache[key]
        parent._cache.move_to_end(key)
    else:
        B = basis(chart,u,v,target(chart,u,v,20),keys,d,20)
        size = B.nbytes//3
        if size<180000000:
            while parent._cache and parent._bytes+size>180000000:
                _,prior = parent._cache.popitem(last=False)
                parent._bytes -= prior.nbytes//3
            parent._cache[key] = B
            parent._bytes += size
    return apply(F,B,coef,0.,False)[0]
