#!/usr/bin/env python3
"""Actual anisotropic initial surface and its Cartesian isometric ring evolution.

Run alongside r938_cartesian_cauchy_on_the_original_released_oval_ring.py:
OPENBLAS_NUM_THREADS=1 python this_script.py --output summary.json

Parameters of the *new* initial upper ring: auxiliary support
H=1-R+.35*b(z)*(.02+.98*cos(phi)^96), followed by physical outward offset R.
Waist arclength labels, both deep caps, the straight collars and the circle
at time zero are as in R938. The initial metric is the metric of this real
surface, computed below by tracing its actual normal geodesics, not a
multiplicative modification of an old Jacobi coefficient.

Initial tube proof: rho=H+H_phiphi >=.765-.35*.018*96>.16; wherever Hzz>0,
Hzz/(1+Hz^2)^(3/2) <=.35*4*.018*pi^2/.47^2 <1.13<1/(2R). Thus for all
signed offsets T=R+a in (0,2R), C=1-T*Hzz*q^3>0 and the fixed-height
horizontal curvature radius rho+T*q+T*q^3*Hzphi^2/C is positive. The
fixed-height supports increase strictly with T and all ring parallels fill
the same slab, exactly matching the convex deep caps and straight collars.
See R938-an-area-preserving-anisotropic-flare-with-a-global-normal-tube.md.
The new initial ring lies inside radius sqrt(1.0063^2+.4805^2)<1.12,
and its unchanged deep caps satisfy the source's radius bound <1.14.
Therefore the new whole initial D is in [2,2.28) and reach >=.235.
Nonzero Hzz>0 gives a genuine negative-K layer of fixed parameters.
All other shapes below are *partial Cauchy continuations*, not closed caps.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.signal import resample

import r938_cartesian_cauchy_on_the_original_released_oval_ring as orig


R, L, B = orig.R, orig.LENGTH, orig.BULGE
M, SCALE, FLOOR_W, DEGREE = 1-R, .35, .02, 96
R_END = .16
ANCHORS = 24
EARLY = 384


def source(st):
    """Intrinsic geodesic and Jacobi IVP of the real offset, in a tangent frame."""
    phi,z,angle,j,jr=st
    cp,sp=np.cos(phi),np.sin(phi)
    power=cp**(DEGREE-2)
    w=FLOOR_W+(1-FLOOR_W)*power*cp*cp
    wp=-(1-FLOOR_W)*DEGREE*power*cp*sp
    wpp=(1-FLOOR_W)*DEGREE*power*((DEGREE-1)*sp*sp-cp*cp)
    freq=np.pi/L
    t,c=np.sin(freq*z),np.cos(freq*z)
    b=SCALE*B*t**4
    bz=4*SCALE*B*freq*t**3*c
    bzz=4*SCALE*B*freq**2*(3*t*t*c*c-t**4)
    h=M+b*w
    hp,hz,hzp,hzz=b*wp,bz*w,bz*wp,bzz*w
    q=1/np.hypot(1,hz)
    rho=h+b*wpp
    cap=1-R*hzz*q**3
    rr=rho+R*q+R*q**3*hzp**2/cap
    K=-hzz*q**4/(rr*cap)
    sa,ca=np.sin(angle),np.cos(angle)
    phir=(sa-hzp*q*ca/cap)/rr
    zr=(q*ca+R*q**3*hzp*phir)/cap
    ar=-hz*q*phir
    deriv=np.asarray([phir,zr,ar,jr,-K*j])
    # Actual spatial position and true unit tangent, never reconstructed by
    # integrating the Cartesian *target* equation.
    radial=h+R*q
    pos=np.column_stack((radial*cp-hp*sp,radial*sp+hp*cp,
                         orig.H+orig.D_STRAIGHT+z-R*hz*q))
    vel=np.column_stack((-sa*sp+ca*q*hz*cp,sa*cp+ca*q*hz*sp,ca*q))
    return deriv,(jr*jr-K*j*j),K,pos,vel


def reference(n,steps,end):
    """Compute the one physical reference only once per discretization."""
    u=np.arange(2*n)*np.pi/n
    st=np.array([u,np.zeros_like(u),np.zeros_like(u),np.ones_like(u),np.zeros_like(u)])
    dt=end/steps
    stage_targets=np.empty((steps,4,n))
    target=np.empty((steps+1,2*n))
    jac=np.empty_like(target)
    gauss=np.empty_like(target)
    pos=np.empty((steps+1,2*n,3))
    vel=np.empty_like(pos)
    low=math.inf
    maxz=0.
    checkpoints=[]
    exact_base=orig.oval(0,2*n)
    d1,_=orig.spectral(2*n)
    for i in range(steps+1):
        a,target[i],gauss[i],pos[i],vel[i]=source(st)
        jac[i]=st[3]
        low=min(low,float(np.min(st[3])))
        maxz=max(maxz,float(np.max(st[1])))
        if (i*ANCHORS)%steps==0 or (i*EARLY)%steps==0 and i*EARLY//steps in (1,2,4,8):
            xu=exact_base[1]+np.fft.irfft(d1*np.fft.rfft(pos[i]-exact_base[0],axis=0),
                                          n=2*n,axis=0)
            checkpoints.append(dict(r=i*dt,min_j=float(st[3].min()),
                max_relative_jacobi_vs_position=float(np.max(abs(np.linalg.norm(xu,axis=1)/st[3]-1))),
                max_fan_cross=float(np.max(abs(orig.dot(xu,vel[i])/st[3]))),
                max_unit_speed_error=float(np.max(abs(orig.dot(vel[i],vel[i])-1)))))
        if low<=0 or maxz>=L or not np.all(np.isfinite(st)):
            raise ArithmeticError("source reference lost its regular ring chart")
        if i==steps:
            break
        b,tb,*_=source(st+dt*a/2)
        c,tc,*_=source(st+dt*b/2)
        d,td,*_=source(st+dt*c)
        stage_targets[i]=np.stack((target[i,::2],tb[::2],tc[::2],td[::2]))
        st=st+dt*(a+2*b+2*c+d)/6
    return (stage_targets,target,jac,gauss,pos,vel,
            dict(min_j=low,max_auxiliary_z=maxz,checkpoints=checkpoints))


def field(st,base,mult,target,r):
    y,v=st
    d1,d2=mult
    fy=np.fft.rfft(y,axis=0)
    back=lambda coeff: np.fft.irfft(coeff,n=len(y),axis=0)
    xu=base[1]+back(d1*fy)
    xuu=base[2]+back(d2*fy)
    vu=back(d1*np.fft.rfft(v,axis=0))
    raw=np.cross(xu,v)
    area=np.linalg.norm(raw,axis=1)
    if not np.all(np.isfinite(area)) or np.min(area)<1e-8:
        raise orig.Guard("rank_or_nonfinite",r,float(np.min(area)))
    normal=raw/area[:,None]
    den=orig.dot(normal,xuu)
    index=int(np.argmin(-den))
    if not np.all(np.isfinite(den)) or -den[index]<=orig.L_FLOOR:
        raise orig.Guard("signed_L_floor_or_sign_change",r,-den[index],
                         index*2*np.pi/len(den))
    kn=(orig.dot(vu,vu)-target)/den
    return xu,vu,normal,den,kn


def visit(i,st,base,mult,ref,s,dt):
    _,tar,jac,gauss,xref,vref,_=ref
    data=resample(st,len(base[0]),axis=1)
    xu,vu,normal,den,kn=field(data,base,mult,tar[i],i*dt)
    x,v=base[0]+data[0],data[1]
    E,F,G=orig.dot(xu,xu),orig.dot(xu,v),orig.dot(v,v)
    j=jac[i]
    aa,bb,cc=E/j**2-1,F/j,G-1
    err=(abs(aa+cc)+np.hypot(aa-cc,2*bb))/2
    gram=float(err.max())
    if not np.isfinite(gram) or gram>orig.GRAM_GUARD:
        raise orig.Guard("relative_Gram_guard",i*dt,gram)
    mixed=orig.dot(normal,vu)
    dg=E*G-F*F
    tr=(G*den-2*F*mixed+E*kn)/dg
    Kactual=(den*kn-mixed*mixed)/dg
    curvature=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*Kactual)))/2
    ik,il=int(np.argmax(curvature)),int(np.argmin(-den))
    item=dict(r=i*dt,gram=gram,max_uu_error=float(np.max(abs(aa))),
        max_ur_error=float(np.max(abs(bb))),max_rr_error=float(np.max(abs(cc))),
        min_signed_L=float(-den[il]),L_angle=il*2*np.pi/len(den),
        max_curvature=float(curvature[ik]),curvature_angle=ik*2*np.pi/len(den),
        source_K_at_curvature_max=float(gauss[i,ik]),
        Gram_at_curvature_max=float(err[ik]),max_abs_radial_normal_curvature=float(np.max(abs(kn))),
        max_abs_Gauss_difference=float(np.max(abs(Kactual-gauss[i]))))
    if s==0:
        item["actual_source_position_error"]=float(np.max(np.linalg.norm(x-xref[i],axis=1)))
        item["actual_source_velocity_error"]=float(np.max(np.linalg.norm(v-vref[i],axis=1)))
    return item,x,v,normal


def trial(s,n,steps,end,ref):
    start=time.perf_counter()
    base,dense=orig.oval(s,n),orig.oval(s,2*n)
    four,dfour=orig.spectral(n),orig.spectral(2*n)
    common_base=orig.oval(s,128)[0]
    dt=end/steps
    v=np.zeros((n,3)); v[:,2]=1
    st=np.stack((np.zeros_like(v),v))
    sel=np.arange(96)*(2*n)//96
    rows=[]
    for z in (-orig.H,0.,orig.H):
        P=dense[0][sel].copy(); P[:,2]=z
        rows.append((z,P,dense[3][sel]))
    checks,cross,common=[],{},{}
    last=0; calls=0; stop=None
    maxg=0.; maxk=0.; minL=math.inf; srcx=srcv=0.
    short_x=short_v=short_g=0.
    def rhs(x,target,r):
        nonlocal calls
        calls+=1
        _,_,normal,_,kn=field(x,base,four,target,r)
        return np.stack((x[1],kn[:,None]*normal))
    for i in range(steps+1):
        try:
            if i:
                T=ref[0][i-1]; r0=(i-1)*dt
                a=rhs(st,T[0],r0)
                b=rhs(st+dt*a/2,T[1],r0+dt/2)
                c=rhs(st+dt*b/2,T[2],r0+dt/2)
                d=rhs(st+dt*c,T[3],r0+dt)
                new=st+dt*(a+2*b+2*c+d)/6
            else:
                new=st
            item,x,vv,normal=visit(i,new,dense,dfour,ref,s,dt)
        except orig.Guard as err:
            stop=dict(reason=err.reason,attempted_r=err.z,last_accepted_r=last*dt,
                      value=err.value if math.isfinite(err.value) else None,
                      angle=getattr(err,"angle",None))
            break
        st=new; last=i; last_item=item
        minL=min(minL,item['min_signed_L']); maxg=max(maxg,item['gram']); maxk=max(maxk,item['max_curvature'])
        if s==0:
            srcx=max(srcx,item['actual_source_position_error']); srcv=max(srcv,item['actual_source_velocity_error'])
            if i*4<=steps:
                short_x=max(short_x,item['actual_source_position_error'])
                short_v=max(short_v,item['actual_source_velocity_error'])
                short_g=max(short_g,item['gram'])
        for key,maximum in (("R=.235",1/R),("0.1D_upper=.228",1/.228),("0.1D_lower=.2",5.)):
            if key not in cross and item["max_curvature"]>maximum:
                cross[key]=dict(item)
        early=(i*EARLY)%steps==0 and i*EARLY//steps in (1,2,4,8)
        if (i*ANCHORS)%steps==0 or early:
            checks.append(item)
            # 128 regular true material labels, using analytic oval plus interpolation
            xcommon=common_base+resample(st[0],128,axis=0)
            common[i*EARLY//steps]=(xcommon,resample(st[1],128,axis=0))
            rows.append((orig.H+orig.D_STRAIGHT+i*dt,x[sel],normal[sel]))
        lastx,lastnormal=x,normal
    if rows[-1][0] != orig.H+orig.D_STRAIGHT+last*dt:
        rows.append((orig.H+orig.D_STRAIGHT+last*dt,lastx[sel],lastnormal[sel]))
    ans=dict(s=s,angles=n,check_angles=2*n,radial_steps=steps,accepted=last,rhs_calls=calls,
             reached_fixed_domain=last==steps,stop=stop,last=last_item,anchors=checks,
             max_sample_gram=maxg,max_sample_curvature=maxk,curvature_radius_sample=1/maxk,
             min_sample_signed_L=minL,first_sampled_curvature_crossings=cross,secants=orig.secants(rows),
             elapsed_seconds=time.perf_counter()-start)
    if s==0:
        ans.update(short_domain_end=end/4,short_domain_reached=last*4>=steps,
                   short_X_error=short_x,short_V_error=short_v,short_Gram_error=short_g,
                   source_max_position_error=srcx,source_max_velocity_error=srcv,
                   source_self_consistent=bool(last==steps and srcx<1e-5 and srcv<1e-4 and maxg<1e-4))
    return ans,common


def main():
    p=argparse.ArgumentParser(description='Cauchy continuation of the new actual anisotropic initial metric')
    p.add_argument('--levels',nargs='+',default=['256:384','384:768','512:1536'])
    p.add_argument('--shapes',nargs='+',type=float,default=[0,.02,.25,.5,1])
    p.add_argument('--end',type=float,default=R_END)
    p.add_argument('--output')
    a=p.parse_args()
    levels=[tuple(map(int,z.split(':'))) for z in a.levels]
    if (any(len(x)!=2 or x[0]<192 or x[0]%2 or x[1]<=0 or x[1]%24 for x in levels)
            or any(i>=k or j>=l for (i,j),(k,l) in zip(levels,levels[1:]))):
        p.error('jointly increase even angles >=192 and positive radial steps divisible by 24')
    if 0 not in a.shapes or any(not 0<=s<=1 for s in a.shapes) or not 0<a.end<=.20:
        p.error('include 0, use shape times in [0,1] and a common radial endpoint in (0,.20]')
    runs=[]; sources=[]; prev={}
    for n,steps in levels:
        start=time.perf_counter()
        ref=reference(n,steps,a.end)
        sources.append(dict(angles=2*n,steps=steps,elapsed_seconds=time.perf_counter()-start,**ref[-1]))
        for s in a.shapes:
            sol,common=trial(s,n,steps,a.end,ref)
            if s in prev:
                old=prev[s]
                sol['common_physical_changes']=[dict(r=a.end*k/EARLY,
                    dX=float(np.max(np.linalg.norm(old[k][0]-common[k][0],axis=1))),
                    dV=float(np.max(np.linalg.norm(old[k][1]-common[k][1],axis=1))))
                    for k in sorted(old.keys()&common.keys())]
            prev[s]=common
            runs.append(sol)
            print(json.dumps(dict(s=s,level=[n,steps],last=sol['last'],stop=sol['stop'],
                                  first=sol['first_sampled_curvature_crossings']),allow_nan=False),flush=True)
        del ref
    out=dict(parameters=dict(source_scale=SCALE,angular_floor=FLOOR_W,exponent=DEGREE,
             R=R,B=B,ring_height=L,same_radial_domain=a.end,source_initial_D_bounds=[2,2.28]),
             scope='Actual new complete initial surface, partial physical Cauchy surfaces thereafter. Floating finite necessary curvature and chord-normal tests; no all-time or closed-cap certificate.',
             secant_labels='belt physical height, or h+d+r for source geodesic arclength r; second entry is true waist arclength angle',
             sources=sources,runs=runs)
    stable=json.loads(json.dumps(out,allow_nan=False))
    for row in stable['sources']+stable['runs']:
        row.pop('elapsed_seconds')
    out['numeric_sha256']=hashlib.sha256(json.dumps(stable,sort_keys=True,separators=(',',':'),
                                                     allow_nan=False).encode()).hexdigest()
    if a.output:
        Path(a.output).write_text(json.dumps(out,allow_nan=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'numeric_sha256':out['numeric_sha256'],
                      'source_all_levels':all(x['source_self_consistent'] for x in runs if x['s']==0)}),flush=True)


if __name__=='__main__':
    main()
