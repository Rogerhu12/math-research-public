#!/usr/bin/env python3
"""Construct a third-order small-G field in the true original slow36 M24 model."""
import argparse
from bisect import bisect_right
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def third_resonant_seed(model, nodes=401, radial_rms_target=None):
    from fixed_metric_mode3_bvp import merge_profile_mesh

    p = np.zeros(model.M)
    model.initial(p)
    G = float(model._core.summary()["gauge_current"])
    linear_delta = .0749125953185946
    second_delta = .013722317822239278
    delta = linear_delta + second_delta * G**2
    p[0] = delta - float(model.cfg["delta"])
    model.initial(p)
    scale = np.asarray(model.pscale, dtype=float).copy()
    if (model.fixed or model.M != 24 or model.q != .012 or model.warp_q != .012
            or not np.isfinite(G) or G <= 0.
            or float(model._core.summary()["gauge_current"]) != G
            or model.cfg["delta"] != .0645
            or model.port["_sha256"] != "55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2"):
        raise ValueError("Expected the original slow36 M24 positive-G design, .012 native scale and warp, and original port")
    expected_stages = {"up": [["0","9/25","25/114"],["9/25","9/25","1/684"],["9/25","0","1/9"]],
                       "down": [["0","-1/2","2/25"],["-1/2","-1/2","1/25"],["-1/2","0","2/25"]]}
    if any(model.cfg["multistage_flat"][key] != value for key, value in expected_stages.items()):
        raise ValueError("The physical slow36 stages changed")
    flow = model.flow(p[0])
    ray = flow.backward_line()
    stops = [float(row[1]) for row in ray.segments]
    breaks = np.unique(np.clip(np.r_[0., flow.breakpoints,
                                      flow.prefix_end + flow.bridge.breakpoints, flow.end],
                               0., flow.end))
    K = 8. / 3.

    def sweep(rhs, start, reverse=False, normalize=False):
        intervals = list(zip(breaks[:-1], breaks[1:]))
        state = np.asarray(start, dtype=float).copy()
        records = []
        for lo, hi in (reversed(intervals) if reverse else intervals):
            t0, t1 = (hi, lo) if reverse else (lo, hi)
            sol = solve_ivp(rhs, (t0, t1), state, method="DOP853", dense_output=True,
                            rtol=2e-12, atol=3e-14, max_step=min(float(hi-lo), .008))
            if not sol.success or not np.isfinite(sol.y[:, -1]).all():
                raise RuntimeError("Physical affine/forced transfer failed")
            records.append((float(lo), float(hi), sol.sol))
            state = sol.y[:, -1].copy()
            if normalize:
                state[:2] /= np.hypot(*state[:2])
        records.sort(key=lambda row: row[0])
        ends = [z[1] for z in records]

        def value(t):
            i = min(bisect_right(ends, t), len(ends)-1)
            lo, hi, dense = records[i]
            v = np.asarray(dense(min(hi, max(lo, t))), dtype=float).copy()
            if normalize:
                v[:2] /= np.hypot(*v[:2])
            return v
        return value

    @lru_cache(maxsize=48000)
    def first(t):
        lo, hi, dense, logscale = ray.segments[min(bisect_right(stops, t), len(stops)-1)]
        f, g = dense(np.clip(t, lo, hi)) * math.exp(logscale-ray.logscale) / ray.core[0]
        ar, vr, _ = flow.profile(np.array([t]))
        a, v = float(ar[0]), float(vr[0])
        b = math.sqrt(1-v*v)
        df = (-8*v*f-9*b*g)/a
        dg = -v*df/b
        A, B = K*f, 3*g
        P = (A*A+B*B)/(4*a)
        dP = (K*A*df+3*B*dg)/(2*a)-v*P/a
        S0 = (df*df*(1+1/9)+dg*dg)/2
        S2 = (df*df*(1-1/9)+dg*dg)/2
        force = dP-(v*P+3*(A*df+B*dg))/a
        return a,v,b,f,g,df,dg,A,B,P,dP,S0,S2,force

    def second_rhs(t, y):
        a,v,b,f,g,df,dg,A,B,P,dP,S0,S2,force = first(float(t))
        R,J,H,Z,_ = y
        r = (-35*v*R-36*b*J)/a+force
        h = (-35*v*H-36*b*Z)/a
        return [r, (-v*r-S2/2)/b, h, -v*h/b, (v*dP-S0/2)/b]

    end = float(flow.end)
    second = sweep(second_rhs, [K*K/4,0,1,0,0])
    terminal = second(end)
    terminal_d = second_rhs(end, terminal)
    slopes = model.port["linearSlope"]
    factor = float(model.bridge.sigma) / math.sqrt(float(model.port["cut"]["E"]))
    L6 = factor*float(slopes[1])
    denominator = terminal_d[3]-L6*terminal[3]
    if abs(denominator) < 1e-9:
        raise ArithmeticError("Sixth physical mode is unresolved")
    alpha = -(terminal_d[1]-L6*terminal[1])/denominator

    @lru_cache(maxsize=48000)
    def forcing(t):
        a,v,b,f,g,df,dg,A,B,P,dP,S0,S2,force = first(t)
        y = second(t)
        dy = second_rhs(t, y)
        R,J,Rd,Jd,Hd = y[0]+alpha*y[2],y[1]+alpha*y[3],dy[0]+alpha*dy[2],dy[1]+alpha*dy[3],dy[4]
        T,Td = (P-R)/6,(dP-Rd)/6
        Z = 6*R+T
        X = A*Z+B*6*J
        dX = K*df*Z+A*(6*Rd+Td)+3*dg*6*J+B*6*Jd
        p3 = -X/(2*a)
        dp3 = -dX/(2*a)-p3*v/a
        C = -df*Z-dg*6*J
        E = -df*(R+6*T)/3-A*Rd-B*Jd
        F = df*P/3+A*dP-B*Hd
        U = df*Rd+dg*Jd
        W = df*Td/3
        su = ((C-E)/2+F, (C+E)/2)
        ss = (2*(-df*dP+dg*Hd)+U-W, U+W)
        return a,v,b,f,g,P,R,J,float(y[4]),(p3,-p3),(dp3,-dp3),su,ss

    def system(k):
        index = 0 if k==3 else 1
        def coefficients(t):
            a,v,b,_,_,_,_,_,_,pk,pd,su,ss = forcing(float(t))
            a11,a12 = -(k*k-1)*v/a,-k*k*b/a
            a21,a22 = -v*a11/b,-v*a12/b
            fR = pd[index]-v*pk[index]/a+k*su[index]/a
            fZ = (-v*fR-ss[index]/2)/b
            return a11,a12,a21,a22,fR,fZ
        def rhs(t, line):
            u,w,d = line
            length = np.hypot(u,w)
            u,w = u/length,w/length
            a11,a12,a21,a22,fR,fZ = coefficients(t)
            g,h = a11*u+a12*w,a21*u+a22*w
            rate = u*g+w*h
            return [g-rate*u,h-rate*w,(a11+a22-rate)*d+u*fZ-w*fR]
        _,_,lR,a22,_,lF = coefficients(end)
        lZ = a22-factor*float(slopes[k//3-1])
        length = np.hypot(lR,lZ)
        back = sweep(rhs,[lZ/length,-lR/length,-lF/length],True,True)
        return rhs, back

    Ccore = K*K+(6-1/6)*K*alpha/2
    rhs9, back9 = system(9)
    left9 = back9(0.)
    if abs(left9[1]) < 1e-9:
        raise ArithmeticError("Ninth-mode inlet line is unresolved")
    beta = -left9[2]/left9[1]-Ccore
    front9 = sweep(rhs9,[1,0,0],False,True)
    rhs3, back3 = system(3)
    front3 = sweep(rhs3,[0,1,Ccore+beta],False,True)

    x = merge_profile_mesh(np.linspace(0.,1.,nodes),model.chart_breaks)
    p[1],p[2] = alpha*G**2/scale[0],beta*G**3/scale[1]
    inlet = np.asarray(model.initial(p)).copy()
    physical = np.asarray(model._core.summary()["coefficients"],dtype=float)
    expected = np.zeros(model.M)
    expected[:3] = [G-beta*G**3,alpha*G**2,beta*G**3]
    if np.max(np.abs(physical-expected))>3e-15:
        raise ValueError("Third-order physical controls did not read back in the odd-sum gauge")

    dets = {3:1.,9:1.}
    def intersection(t,k,front,back):
        u,w,d=front(t)
        v,z,e=back(t)
        determinant=u*z-w*v
        dets[k]=min(dets[k],abs(float(determinant)))
        if abs(determinant)<1e-9:
            raise ArithmeticError("Third-order forward/backward lines lost transversality")
        return (d*v-u*e)/determinant,(z*d-w*e)/determinant

    angular=max(2048,128*model.M)
    basis=flow.basis(angular)[0]
    cutoff=(flow.Tu if flow.direction=="outward" else flow.Td)/2

    def project_uncorrected(s):
        fields = []
        for t in s:
            a,v,b,f,g,P,R,J,H,pk,pd,su,ss=forcing(float(t))
            R3,J3=intersection(float(t),3,front3,back3)
            R9,J9=intersection(float(t),9,front9,back9)
            fields.append([f,g,P,R,J,H,R3,J3,(pk[0]-R3)/3,R9,J9,(pk[1]-R9)/9])
        values=np.asarray(fields)
        y=np.empty((model.n,len(s)))
        for start in range(0,len(s),8):
            sl=slice(start,start+8)
            t=flow.geo(s[sl],angular)["theta"]
            er=np.stack((np.cos(t),np.sin(t),np.zeros_like(t)),axis=-1)
            et=np.stack((-np.sin(t),np.cos(t),np.zeros_like(t)),axis=-1)
            f,g,P,R,J,H,R3,J3,T3,R9,J9,T9=(v[:,None] for v in values[sl].T)
            c3,s3,c6,s6,c9,s9=np.cos(3*t),np.sin(3*t),np.cos(6*t),np.sin(6*t),np.cos(9*t),np.sin(9*t)
            radial=G*f*c3+G**2*(-P+R*c6)+G**3*(R3*c3+R9*c9)
            tangent=-G*f*s3/3+G**2*(P-R)*s6/6+G**3*(T3*s3+T9*s9)
            surface=radial[...,None]*er+tangent[...,None]*et
            surface[:,:,2]+=G*g*c3+G**2*(H+J*c6)+G**3*(J3*c3+J9*c9)
            y[:,sl]=flow.project(surface,basis)/model.q
        return y

    def physical_radius(xx):
        s=np.asarray(model.chart(xx,p[0])[0],dtype=float).copy()
        s[xx==0.],s[xx==1.] = 0.,end
        return s

    correct=inlet-project_uncorrected(np.array([0.]))[:,0]
    def project_nodes(xx):
        s=physical_radius(xx)
        y=project_uncorrected(s)
        t=np.clip(s/cutoff,0.,1.)
        y+=correct[:,None]*(1-t**3*(10+t*(-15+6*t)))[None,:]
        y[:,xx==0.]=inlet[:,None]
        return y

    y=project_nodes(x)
    initial_mesh_nodes=len(x)
    refinement=None
    if radial_rms_target is not None:
        x,y,refinement=refine_projected_grid(model,p,x,y,project_nodes,radial_rms_target)
    uncorr_height=G*first(0.)[4]+G**3*intersection(0.,3,front3,back3)[1]
    bc=model.bc(y[:,0],y[:,-1],p)
    report=dict(label="three_c2",physical_delta=delta,additive_delta=float(p[0]),
                physical_prefix=float(flow.prefix_end),physical_end=end,cutoff=float(cutoff),
                physical_G=G,native_q_scale=float(model.q),native_warp_q=float(model.warp_q),alpha=float(alpha),beta=float(beta),physical_coefficients=physical.tolist(),
                original_rows=model.n,initial_mesh_nodes=initial_mesh_nodes,radial_refinement=refinement,original_cells=len(x)-1,projection_angular=angular,
                minimum_sampled_affine_determinants=dets,uncorrected_physical_inlet_m3_height=float(uncorr_height),
                physical_inlet_projection_correction=float(model.q*np.max(np.abs(correct))),
                original_weighted_boundary_97=bc.tolist(),physical_terminal_rows=(model.bcweights*bc[model.n:]).tolist(),
                accepted_original_bvp=False)
    return x,y,p,scale,report


def refine_projected_grid(model, p, base_x, base_y, project, target):
    """Refine the analytic field itself at dyadic midpoints using original five-point residuals."""
    if not np.isfinite(target) or target<=0:
        raise ValueError("Expected a positive finite original RMS target")
    depth_limit=5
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
                    mid=.5*(a+b)
                    added.extend(((a,mid,parent),(mid,b,parent)))
                    parents.add(parent)
                else:
                    leaves.append((a,b,float(r),depth))
        levels.append(dict(depth=depth,tested=len(active),maximum=peak,split=len(added)//2))
        if not added:
            break
        active=added
    xs=np.asarray(sorted({v for a,b,_,_ in leaves for v in (a,b)}))
    result=dict(target=target,depth_limit=depth_limit,initial_nodes=len(base_x),final_nodes=len(xs),
                refined_original_cells=len(parents),levels=levels,final_max_rms=max(v[2] for v in leaves),
                remaining_above_target=sum(v[2]>target for v in leaves))
    return xs,np.column_stack([states[v] for v in xs]),result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("options",type=Path)
    parser.add_argument("outdir",type=Path)
    parser.add_argument("--radial-rms-target",type=float)
    args=parser.parse_args()
    from resume_f9f458c8_newton import make_model
    model=make_model(json.loads(args.options.read_text())["options"])
    x,y,p,s,report=third_resonant_seed(model,radial_rms_target=args.radial_rms_target)
    args.outdir.mkdir(parents=True,exist_ok=False)
    raw=args.outdir/"unaccepted-three_c2.npz"
    np.savez_compressed(raw,x=x,y=y,p=p,pscale=s)
    report["seed_sha256"]=hashlib.sha256(raw.read_bytes()).hexdigest()
    text=json.dumps(report,indent=2,allow_nan=False)+"\n"
    (args.outdir/"seed.json").write_text(text)
    print(text,end="")


if __name__=="__main__":
    main()
