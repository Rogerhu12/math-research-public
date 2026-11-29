#!/usr/bin/env python3
"""All physical harmonics through cubic order for the fixed rational mixed15 original M24 input."""
from bisect import bisect_right
from functools import lru_cache
import math

import numpy as np
from scipy.integrate import solve_ivp

from geometry_f9f458c8_double_resonant_seed import refine_projected_grid


def mixed15_third_seed(model, nodes=401, fraction9=.15, radial_rms_target=None, max_nodes=1800, order=3, mesh=None):
    from fixed_metric_mode3_bvp import merge_profile_mesh

    p = np.zeros(model.M)
    model.initial(p)
    G = float(model._core.summary()["gauge_current"])
    if order not in (2,3) or fraction9 != .15:
        raise ValueError("Expected the mixed15 seed at order two or three")
    physical_delta = .07297631341 - .04519621*G**2
    p[0] = physical_delta - float(model.cfg["delta"])
    model.initial(p)
    scale = np.asarray(model.pscale,dtype=float).copy()
    u="15565223149039/45400000000000"
    v="3747915643/100000000000"
    expected_up=[["0",u,"1804601449/25000000000"],[u,v,"227/2736"],
                 [v,u,"227/2736"],[u,"0","400788152221/4275000000000"]]
    expected_down=[["0","-1/2","2/25"],["-1/2","-1/2","1/25"],["-1/2","0","2/25"]]
    cfg = model.cfg
    if (model.fixed or model.M != 24 or model.q != .012 or model.warp_q != .012
            or not 0 < G < .05 or not 0 < fraction9 < 1
            or cfg["delta"] != .0645 or cfg["direction"] != "outward"
            or cfg["multistage_flat"] != dict(reference_delta="3/50",eta="1/20",
                                              up=expected_up,down=expected_down)
            or model.port["_sha256"] != "55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2"):
        raise ValueError("Expected the fixed rational mixed15 profile and original M24 design")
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
    odd=(3,9,15,21,27)
    angles=2*np.pi*np.arange(64)/64
    cosines={k:np.cos(k*angles) for k in set(odd+even)}
    sines={k:np.sin(k*angles) for k in set(odd+even)}
    def radial_core_cubic(k):
        L=sum((m-1/m)*d*sines[m] for m,d in zip(modes,weights))
        Lp=sum((m*m-1)*d*cosines[m] for m,d in zip(modes,weights))
        M=sum((m-1/m)*alpha[m]*sines[m] for m in even[1:])
        return float(2*np.mean((-.5*L*L*Lp-L*M)*cosines[k]))

    @lru_cache(maxsize=28000)
    def cubic_forcing(t):
        a,v,b,_,terms=data(t)
        vr=np.zeros(64); vz=np.zeros(64); vdr=np.zeros(64); vdz=np.zeros(64)
        hr=np.zeros(64); ht=np.zeros(64); hz=np.zeros(64)
        wr=np.zeros(64); wt=np.full(64,terms[0][0]); wz=np.zeros(64)
        wdr=np.zeros(64); wdz=np.zeros(64)
        qr=np.full(64,terms[0][1]); qt=np.zeros(64)
        qz=np.full(64,(-v*terms[0][1]-terms[0][2]/2)/b)
        for k,weight,ray in zip(modes,weights,rays):
            f,g,df,dg=ray(t)
            sn,co=sines[k],cosines[k]
            K=k-1/k
            vr-=weight*K*f*sn; vz-=weight*k*g*sn
            vdr-=weight*K*df*sn; vdz-=weight*k*dg*sn
            hr+=weight*df*co; ht-=weight*df*sn/k; hz+=weight*dg*co
        for k in even[1:]:
            R,J=intersection(t,k)
            P,dP,S,fr,_=terms[k]
            dR=(-(k*k-1)*v*R-k*k*b*J)/a+fr
            dJ=(-v*dR-S/2)/b
            T,dT=(P-R)/k,(dP-dR)/k
            sn,co=sines[k],cosines[k]
            wr-=(k*R+T)*sn; wt+=P*co; wz-=k*J*sn
            wdr-=(k*dR+dT)*sn; wdz-=k*dJ*sn
            qr+=dR*co; qt+=dT*sn; qz+=dJ*co
        ang=vr*wr+vz*wz
        ang_d=vdr*wr+vdz*wz+vr*wdr+vz*wdz
        cross=hr*wr+ht*wt+hz*wz+qr*vr+qz*vz
        mer=2*(hr*qr+ht*qt+hz*qz)
        out={}
        for k in odd:
            P=-2*np.mean(ang*cosines[k])/a
            dP=-2*np.mean(ang_d*cosines[k])/a-v*P/a
            C=2*np.mean(cross*sines[k])
            S=2*np.mean(mer*cosines[k])
            fR=dP-v*P/a+k*C/a
            out[k]=(P,float(fR),float((-v*fR-S/2)/b))
        return out

    def cubic_system(k):
        def coeff(t):
            a,v,b=meridian(float(t))
            ar,az=-(k*k-1)*v/a,-k*k*b/a
            _,fr,fz=cubic_forcing(float(t))[k]
            return ar,az,-v*ar/b,-v*az/b,fr,fz
        def rhs(t,y):
            u,w,d=y
            scale=math.hypot(u,w)
            u,w=u/scale,w/scale
            ar,az,br,bz,fr,fz=coeff(t)
            g,h=ar*u+az*w,br*u+bz*w
            rate=u*g+w*h
            return [g-rate*u,h-rate*w,(ar+bz-rate)*d+u*fz-w*fr]
        _,_,lr,bz,_,lf=coeff(end)
        lz=bz-factor*float(slopes[k//3-1])
        scale=math.hypot(lr,lz)
        return rhs,sweep(rhs,[lz/scale,-lr/scale,-lf/scale],reverse=True,affine=True)

    beta={k:0. for k in odd}
    core={k:radial_core_cubic(k) for k in odd}
    if order==3:
        operators={k:cubic_system(k) for k in odd}
        for k in odd[2:]:
            _,back=operators[k]
            _,w,d=back(0.)
            if abs(w)<1e-10:
                raise ArithmeticError(f"Unresolved nonresonant mode {k} at the inlet")
            beta[k]=-d/w-core[k]
            p[k//3-1]=G**3*beta[k]/scale[k//3-2]
        beta[3]=-sum(beta.values())
        for k in odd:
            rhs,back=operators[k]
            # At resonance fix R(0); J(0) then cancels the first ray's detuning.
            initial=[0.,1.,-(core[k]+beta[k])] if k in modes else [1.,0.,0.]
            quadratic[k]=(sweep(rhs,initial,affine=True),back)
            dets[k]=1.

    p[2]=fraction9*G/scale[1]
    native_inlet=np.asarray(model.initial(p)).copy()
    actual=np.asarray(model._core.summary()["coefficients"],dtype=float)
    expected=np.zeros(model.M)
    expected[0]=(1-fraction9)*G
    expected[2]=fraction9*G
    for k in even[1:]:
        expected[k//3-1]=alpha[k]*G*G
    if order==3:
        for k in odd:
            expected[k//3-1]+=G**3*beta[k]
    if np.max(np.abs(actual-expected))>3e-15:
        raise ValueError("Unexpected actual physical-parameter readback from the odd-sum gauge")

    if mesh is None:
        x=merge_profile_mesh(np.linspace(0.,1.,nodes),model.chart_breaks)
    else:
        x=np.asarray(mesh,dtype=float).copy()
        if (x.ndim!=1 or x.size<2 or not np.isfinite(x).all() or x[0]!=0.
                or x[-1]!=1. or np.any(np.diff(x)<=0)):
            raise ValueError("Expected the full strictly increasing material mesh on [0,1]")
        breaks=np.asarray(merge_profile_mesh(np.array([0.,1.]),model.chart_breaks),dtype=float)
        for t in breaks:
            i=np.searchsorted(x,t)
            lo=max(0,i-1)
            hi=min(len(x),i+1)
            if np.min(np.abs(x[lo:hi]-t))>2e-12:
                raise ValueError("The supplied material mesh omits an original profile join")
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
            if order==3:
                for k in odd:
                    R,J=intersection(float(t),k)
                    values.extend([R,(cubic_forcing(float(t))[k][0]-R)/k,J])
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
            if order==3:
                for i,k in enumerate(odd):
                    R,T,J=[v[:,None] for v in rows[sl,15+3*i:18+3*i].T]
                    radial+=G**3*R*np.cos(k*theta)
                    tangent+=G**3*T*np.sin(k*theta)
                    height+=G**3*J*np.cos(k*theta)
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
    details=dict(label="fixed_profile_mixed15_physical_seed",order=order,beta=beta,cubic_material_core=core,physical_G=G,
                 fraction9=float(fraction9),physical_delta=physical_delta,additive_delta=float(p[0]),
                 first_ray_inlet_height_ratios={k:float(ray(0.)[1]) for k,ray in zip(modes,rays)},
                 alpha=alpha,physical_coefficients=actual.tolist(),original_rows=model.n,
                 original_cells=len(x)-1,radial_refinement=mesh,projection_angular=angular,physical_prefix=float(flow.prefix_end),
                 physical_end=end,minimum_sampled_affine_determinant=dets,
                 physical_inlet_resonant_height={k:float(G*weights[i]*rays[i](0.)[1]+
                     (G**3*intersection(0.,k)[1] if order==3 else 0.)) for i,k in enumerate(modes)},
                 physical_inlet_correction=float(model.q*np.max(np.abs(correction))),
                 original_weighted_boundary_97=bc.tolist(),physical_terminal_rows=(model.bcweights*bc[model.n:]).tolist(),
                 accepted_original_bvp=False)
    return x,y,p,scale,details
