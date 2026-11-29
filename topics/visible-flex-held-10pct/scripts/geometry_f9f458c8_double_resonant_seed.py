#!/usr/bin/env python3
"""Mixed m=3,9 first-order and full quadratic seed for one fixed physical M24 profile."""
from bisect import bisect_right
from functools import lru_cache
import math

import numpy as np
from scipy.integrate import solve_ivp


def double_resonant_seed(model, nodes=401, fraction9=.15, radial_rms_target=None, max_nodes=1800):
    from fixed_metric_mode3_bvp import merge_profile_mesh

    physical_delta = .07381544581
    p = np.zeros(model.M)
    p[0] = physical_delta - float(model.cfg["delta"])
    model.initial(p)
    G = float(model._core.summary()["gauge_current"])
    scale = np.asarray(model.pscale, dtype=float).copy()
    u, v = "-2833759151/5750000000", "-7227863/125000000"
    expected_up = [["0","9/25","25/114"],["9/25","9/25","1/684"],["9/25","0","1/9"]]
    expected_down = [[a,b,"23/400"] for a,b in zip(["0",u,v,u],[u,v,u,"0"])]
    cfg = model.cfg
    if (model.fixed or model.M != 24 or model.q != .012 or model.warp_q != .012
            or not 0 < G < .05 or not 0 < fraction9 < 1
            or cfg["delta"] != .0645 or cfg["direction"] != "outward"
            or cfg["multistage_flat"] != dict(reference_delta="3/50",eta="1/20",
                                              up=expected_up,down=expected_down)
            or model.port["_sha256"] != "55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2"):
        raise ValueError("Expected the fixed rational double-resonance profile and original M24 design")
    flow = model.flow(p[0])
    end = float(flow.end)
    breaks = np.unique(np.clip(np.r_[0., flow.breakpoints,flow.prefix_end+flow.bridge.breakpoints,end],0.,end))
    slopes = np.asarray(model.port["linearSlope"],dtype=float)
    cut = model.port["cut"]
    factor = float(model.bridge.sigma)/math.sqrt(float(cut["E"]))
    if model.bridge.sigma != -1 or len(slopes)<24:
        raise ValueError("Unexpected orientation or incomplete port")

    @lru_cache(maxsize=48000)
    def meridian(t):
        ar,vr,_ = flow.profile(np.array([t]))
        a,v = float(ar[0]),float(vr[0])
        return a,v,math.sqrt(1-v*v)

    def sweep(rhs,initial,reverse=False,affine=False):
        state = np.asarray(initial,dtype=float).copy()
        records=[]
        intervals=list(zip(breaks[:-1],breaks[1:]))
        for lo,hi in reversed(intervals) if reverse else intervals:
            ends=(hi,lo) if reverse else (lo,hi)
            result=solve_ivp(rhs,ends,state,method="DOP853",rtol=3e-12,atol=3e-14,
                             dense_output=True,max_step=min(.008,float(hi-lo)))
            if not result.success or not np.isfinite(result.y[:,-1]).all():
                raise RuntimeError("Physical quadratic transfer failed on an original meridian segment")
            records.append((float(lo),float(hi),result.sol))
            state=result.y[:,-1].copy()
            if affine:
                state[:2] /= np.hypot(*state[:2])
        records.sort(key=lambda row:row[0])
        ends=[r[1] for r in records]

        def value(t):
            lo,hi,interpolant=records[min(bisect_right(ends,t),len(ends)-1)]
            state=np.asarray(interpolant(min(hi,max(lo,t))),dtype=float).copy()
            if affine:
                state[:2] /= np.hypot(*state[:2])
            return state
        return value

    def first_ray(k):
        def rhs(t,y):
            a,v,b=meridian(float(t))
            df=(-(k*k-1)*v*y[0]-k*k*b*y[1])/a
            return [df,-v*df/b]
        slope=float(slopes[k//3-1])
        ratio=float(cut["backgroundSlope"])*(k*k-float(cut["radius"])*slope)/(k*k-1)
        ray=sweep(rhs,[ratio,1.],reverse=True)
        normalizer=float(ray(0.)[0])
        if abs(normalizer)<1e-12:
            raise ArithmeticError("Unresolved radial inlet normalization")
        def value(t):
            f,g=ray(t)/normalizer
            df,dg=rhs(t,(f,g))
            return f,g,df,dg
        return value

    rays=[first_ray(3),first_ray(9)]
    modes=(3,9)
    weights=(1-fraction9,fraction9)
    even=(0,6,12,18)

    def coscos(i,j,k):
        return .5*(int(k==abs(i-j))+int(k==i+j))
    def sinsin(i,j,k):
        return .5*(int(k==abs(i-j))-int(k==i+j))
    def cossin(i,j,k):
        return .5*(int(k==i+j)+(int(j>i)-int(j<i))*int(k==abs(j-i)))

    @lru_cache(maxsize=48000)
    def data(t):
        a,v,b=meridian(t)
        first=[]
        values=[]
        for k,d,ray in zip(modes,weights,rays):
            f,g,df,dg=ray(t)
            f,g,df,dg=d*f,d*g,d*df,d*dg
            first.append((f,g))
            K=k-1/k
            values.append(((K*f,k*g),(K*df,k*dg),(df,dg),df/k))
        def dot(x,y):
            return x[0]*y[0]+x[1]*y[1]
        result={}
        for k in even:
            P=Pd=C=S=0.
            for i,(A,dA,H,T) in zip(modes,values):
                for j,(B,dB,J,U) in zip(modes,values):
                    ss=sinsin(i,j,k)
                    P-=ss*dot(A,B)/(2*a)
                    Pd-=ss*(dot(dA,B)+dot(A,dB))/(2*a)
                    C-=cossin(i,j,k)*dot(H,B)
                    S+=coscos(i,j,k)*dot(H,J)+ss*T*U
            Pd-=v*P/a
            fr=Pd-v*P/a+k*C/a
            fj=(-v*fr-S/2)/b
            result[k]=(P,Pd,S,fr,fj)
        return a,v,b,first,result

    quadratic={}
    def system(k):
        def coeff(t):
            a,v,b,_,terms=data(float(t))
            ar,az=-(k*k-1)*v/a,-k*k*b/a
            _,_,_,fr,fz=terms[k]
            return ar,az,-v*ar/b,-v*az/b,fr,fz
        def rhs(t,y):
            u,w,d=y
            length=math.hypot(u,w)
            u,w=u/length,w/length
            ar,az,br,bz,fr,fz=coeff(t)
            g,h=ar*u+az*w,br*u+bz*w
            rate=u*g+w*h
            return [g-rate*u,h-rate*w,(ar+bz-rate)*d+u*fz-w*fr]
        _,_,lr,bz,_,lf=coeff(end)
        lz=bz-factor*float(slopes[k//3-1])
        length=math.hypot(lr,lz)
        return (sweep(rhs,[1.,0.,0.],affine=True),
                sweep(rhs,[lz/length,-lr/length,-lf/length],reverse=True,affine=True))

    dets={}
    for k in even[1:]:
        quadratic[k]=system(k)
        dets[k]=1.
    def intersection(t,k):
        front,back=quadratic[k]
        u,w,d=front(t)
        v,z,e=back(t)
        det=u*z-w*v
        dets[k]=min(dets[k],abs(float(det)))
        if abs(det)<1e-10:
            raise ArithmeticError(f"Unresolved mode-{k} affine-line intersection at s={t}")
        return (d*v-u*e)/det,(z*d-w*e)/det

    def mean_rhs(t,state):
        _,v,b,_,terms=data(float(t))
        _,dP,S,_,_=terms[0]
        return [(-v*dP-S/2)/b]
    mean=sweep(mean_rhs,[0.])
    alpha={}
    for k in even[1:]:
        inlet=-.5*sum(sinsin(i,j,k)*(i-1/i)*(j-1/j)*di*dj
                      for i,di in zip(modes,weights) for j,dj in zip(modes,weights))
        alpha[k]=float(intersection(0.,k)[0]-inlet)
        p[k//3-1]=G*G*alpha[k]/scale[k//3-2]
    p[2]=fraction9*G/scale[1]
    native_inlet=np.asarray(model.initial(p)).copy()
    actual=np.asarray(model._core.summary()["coefficients"],dtype=float)
    expected=np.zeros(model.M)
    expected[0]=(1-fraction9)*G
    expected[2]=fraction9*G
    for k in even[1:]:
        expected[k//3-1]=alpha[k]*G*G
    if np.max(np.abs(actual-expected))>3e-15:
        raise ValueError("Unexpected actual physical-parameter readback from the odd-sum gauge")

    x=merge_profile_mesh(np.linspace(0.,1.,nodes),model.chart_breaks)
    angular=max(2048,128*model.M)
    basis=flow.basis(angular)[0]
    def projected(xx):
        xx=np.asarray(xx,dtype=float)
        s=np.asarray(model.chart(xx,p[0])[0],dtype=float).copy()
        s[xx==0.],s[xx==1.]=0.,end
        rows=[]
        for t in s:
            _,_,_,first,terms=data(float(t))
            P0=terms[0][0]
            values=[first[0][0],first[0][1],first[1][0],first[1][1],P0,float(mean(t)[0])]
            for k in even[1:]:
                R,J=intersection(float(t),k)
                values.extend([R,(terms[k][0]-R)/k,J])
            rows.append(values)
        rows=np.asarray(rows)
        y=np.empty((model.n,len(s)))
        for start in range(0,len(s),8):
            sl=slice(start,start+8)
            theta=flow.geo(s[sl],angular)["theta"]
            er=np.stack((np.cos(theta),np.sin(theta),np.zeros_like(theta)),axis=-1)
            et=np.stack((-np.sin(theta),np.cos(theta),np.zeros_like(theta)),axis=-1)
            f3,g3,f9,g9,P0,H=[v[:,None] for v in rows[sl,:6].T]
            radial=G*(f3*np.cos(3*theta)+f9*np.cos(9*theta))+G**2*P0
            tangent=-G*(f3*np.sin(3*theta)/3+f9*np.sin(9*theta)/9)
            height=G*(g3*np.cos(3*theta)+g9*np.cos(9*theta))+G**2*H
            for i,k in enumerate(even[1:]):
                R,T,J=[v[:,None] for v in rows[sl,6+3*i:9+3*i].T]
                radial+=G**2*R*np.cos(k*theta)
                tangent+=G**2*T*np.sin(k*theta)
                height+=G**2*J*np.cos(k*theta)
            surface=radial[...,None]*er+tangent[...,None]*et
            surface[:,:,2]+=height
            y[:,sl]=flow.project(surface,basis)/model.q
        return s,y
    _,uncorrected=projected(np.array([0.]))
    correction=native_inlet-uncorrected[:,0]
    cutoff=flow.Tu/2
    def project(xx):
        s,y=projected(xx)
        t=np.clip(s/cutoff,0.,1.)
        y+=correction[:,None]*(1-t**3*(10+t*(-15+6*t)))[None,:]
        y[:,np.asarray(xx)==0.]=native_inlet[:,None]
        return y
    y=project(x)
    mesh=None
    if radial_rms_target is not None:
        x,y,mesh=refine_projected_grid(model,p,x,y,project,radial_rms_target,max_nodes)
    bc=model.bc(y[:,0],y[:,-1],p)
    details=dict(label="fixed_profile_double_resonance_quadratic_seed",physical_G=G,
                 fraction9=float(fraction9),physical_delta=physical_delta,additive_delta=float(p[0]),
                 first_ray_inlet_height_ratios={k:float(ray(0.)[1]) for k,ray in zip(modes,rays)},
                 alpha=alpha,physical_coefficients=actual.tolist(),original_rows=model.n,
                 original_cells=len(x)-1,radial_refinement=mesh,projection_angular=angular,physical_prefix=float(flow.prefix_end),
                 physical_end=end,minimum_sampled_affine_determinant=dets,
                 physical_inlet_correction=float(model.q*np.max(np.abs(correction))),
                 original_weighted_boundary_97=bc.tolist(),physical_terminal_rows=(model.bcweights*bc[model.n:]).tolist(),
                 accepted_original_bvp=False)
    return x,y,p,scale,details


def refine_projected_grid(model, p, base_x, base_y, project, target, max_nodes):
    """Refine the analytic field itself at dyadic midpoints using original five-point residuals."""
    if not np.isfinite(target) or target<=0:
        raise ValueError("Expected a positive finite original RMS target")
    if max_nodes<len(base_x):
        raise ValueError("Node limit below original profile mesh")
    depth_limit=5
    stopped_slow=0
    stopped_budget=0
    parent_rms={}
    states={float(x):base_y[:,i].copy() for i,x in enumerate(base_x)}
    derivatives={}
    active=[(float(x),float(z),i) for i,(x,z) in enumerate(zip(base_x[:-1],base_x[1:]))]
    leaves=[]
    parents=set()
    levels=[]
    for depth in range(depth_limit+1):
        required=sorted({v for a,b,_ in active for v in (a,b)})
        fresh=np.array([v for v in required if v not in states])
        if len(fresh):
            values=project(fresh)
            states.update((float(v),values[:,i].copy()) for i,v in enumerate(fresh))
        fresh=np.array([v for v in required if v not in derivatives])
        for first in range(0,len(fresh),8):
            pts=fresh[first:first+8]
            values=model.fun(pts,np.column_stack([states[v] for v in pts]),p)
            derivatives.update((float(v),values[:,i].copy()) for i,v in enumerate(pts))
        added=[]
        candidates=[]
        peak=0.
        for first in range(0,len(active),8):
            chunk=active[first:first+8]
            xa=np.array([r[0] for r in chunk])
            xb=np.array([r[1] for r in chunk])
            ya=np.column_stack([states[v] for v in xa])
            yb=np.column_stack([states[v] for v in xb])
            fa=np.column_stack([derivatives[v] for v in xa])
            fb=np.column_stack([derivatives[v] for v in xb])
            h=xb-xa
            ym=.5*(ya+yb)-h*(fb-fa)/8
            fm=model.fun(.5*(xa+xb),ym,p)
            col=yb-ya-h*(fa+4*fm+fb)/6
            error=(32/45)*np.sum((1.5*col/(h*(1+np.abs(fm))))**2,axis=0)
            for t in (.5-.5*math.sqrt(3/7),.5+.5*math.sqrt(3/7)):
                w=1-t
                yt=ya*(1+2*t)*w*w+yb*t*t*(3-2*t)+h*t*w*(w*fa-t*fb)
                dy=6*t*w*(yb-ya)/h+(1-4*t+3*t*t)*fa+(3*t*t-2*t)*fb
                ft=model.fun(xa+h*t,yt,p)
                error+=(49/90)*np.sum(((dy-ft)/(1+np.abs(ft)))**2,axis=0)
            error=np.sqrt(.5*error)
            if not np.isfinite(error).all():
                raise ArithmeticError("Nonfinite original projected-field RMS")
            peak=max(peak,float(np.max(error)))
            for (a,b,parent),r in zip(chunk,error):
                if r>target and depth<depth_limit:
                    parent_value=parent_rms.get((a,b))
                    if parent_value is not None and r>.93*parent_value:
                        stopped_slow+=1
                        leaves.append((a,b,float(r),depth))
                    else:
                        candidates.append((float(r),a,b,parent))
                else:
                    leaves.append((a,b,float(r),depth))
        available=max_nodes-len(states)
        for i,(r,a,b,parent) in enumerate(sorted(candidates,reverse=True)):
            if i>=available:
                stopped_budget+=1
                leaves.append((a,b,r,depth))
                continue
            mid=.5*(a+b)
            added.extend(((a,mid,parent),(mid,b,parent)))
            parent_rms[a,mid]=parent_rms[mid,b]=r
            parents.add(parent)
        levels.append(dict(depth=depth,tested=len(active),maximum=peak,split=len(added)//2))
        if not added:
            break
        active=added
    xs=np.asarray(sorted({v for a,b,_,_ in leaves for v in (a,b)}))
    result=dict(target=target,depth_limit=depth_limit,initial_nodes=len(base_x),final_nodes=len(xs),
                refined_original_cells=len(parents),levels=levels,max_nodes=max_nodes,
                stopped_slow=stopped_slow,stopped_budget=stopped_budget,final_max_rms=max(v[2] for v in leaves),
                remaining_above_target=sum(v[2]>target for v in leaves))
    return xs,np.column_stack([states[v] for v in xs]),result
