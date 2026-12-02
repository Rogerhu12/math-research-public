#!/usr/bin/env python3
"""Search true thick-source first-mode pole compatibility for the Poisson oval.

Each source has positive bend, optional straight cone, a negative bend and
the identical short-wide inner cone/spherical pole. Unlike the finite-amplitude
screw tests the polar shape variation is released and propagated to the actual
regular unit sphere. Results are infinitesimal and do not certify a finite flex.
Input geometry and source checks are reported separately from a spectral root.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r938_helical_pole_true_mantle_and_full_chiral_cap_bridge as he

base=he.base
B=1/.235
Q,GW=leggauss(40)
Q=(Q+1)/2; GW=GW/2
DSTAR=.551
D=.55
FLAT=.002


def beta_cdf(x,m):
    return .5*(m+1)*(m+2)*x**m-m*(m+2)*x**(m+1)+.5*m*(m+1)*x**(m+2)


def beta_pdf(x,m):
    return .5*m*(m+1)*(m+2)*x**(m-1)*(1-x)**2


def signed_angle(x):
    return x*x*(3-2*x)


def make_lengths(pc,v,h,shelf,degree):
    # Vector batch over the negative-layer angles v. All closures use the
    # area of the actual unit meridian velocity, not a sagittal shortcut.
    angles=v[:,None]+(DSTAR-v[:,None])*signed_angle(Q)
    ps=pc+h*(np.cos(angles)@GW)+shelf*np.cos(v)
    speed=np.sin((np.pi/2-v[:,None])*beta_cdf(Q,degree))
    return (1.-ps)/(speed@GW)


def outer_matrices(pc,v,h,shelf,degree,nstep,k=2,keep=False):
    v=np.atleast_1d(v); T=make_lengths(pc,v,h,shelf,degree)
    p=np.ones(len(v)); z=np.full(len(v),.1155+FLAT); a=np.ones(len(v)); flux=np.zeros(len(v))
    normball=np.hypot(p,z); meridian=np.zeros(len(v))
    nodes=[]; cumt=np.zeros(len(v))
    def stash(bb,nb):
        if keep: nodes.append(tuple(np.array(vv,copy=True) for vv in (cumt,p,z,bb,nb,a,flux)))
    stash(np.full(len(v),np.pi/2),np.zeros(len(v)))
    intervals=[('turn',T,nstep),('shelf',np.full(len(v),shelf),max(1,nstep//6)),
               ('saddle',np.full(len(v),h),max(12,nstep//2))]
    for label,length,steps in intervals:
        if not np.any(length>0): continue
        dz=length/steps
        def value(x):
            if label=='turn':
                return np.pi/2-(np.pi/2-v)*beta_cdf(x,degree),(np.pi/2-v)*beta_pdf(x,degree)/length
            if label=='shelf':
                return v,np.zeros(len(v))
            return v+(DSTAR-v)*signed_angle(x),-(DSTAR-v)*6*x*(1-x)/length
        for i in range(steps):
            ang,nb=value((i+.5)/steps); q=np.cos(ang); sy=np.sin(ang); pm=p-.5*dz*q
            upper=sy/pm**2; lower=k*k*pm*nb/sy**2; c=upper*lower
            theta=np.sqrt(abs(c))*dz
            ca=np.where(c>=0,np.cosh(theta),np.cos(theta))
            st=np.where(c>=0,np.sinh(theta),np.sin(theta))/np.maximum(theta,1e-24)
            st=np.where(theta<1e-10,1.,st)
            a,flux=ca*a+dz*st*upper*flux,ca*flux+dz*st*lower*a
            z=z+dz*sy; p=p-dz*q; cumt=cumt+dz
            normball=np.maximum(normball,np.hypot(p,z))
            meridian=np.maximum(meridian,abs(nb)); endb,endn=value((i+1)/steps); stash(endb,endn)
    mode=(degree-1)/(degree+1)
    maxtrue=np.maximum((np.pi/2-v)*beta_pdf(mode,degree)/T,1.5*(DSTAR-v)/h)
    remain=1.040+np.maximum(0,z-.8385)
    radius_diagnostic=np.maximum(normball,remain)
    x=(degree-3)/(degree-1) if degree>3 else 0.
    ratio=.5*degree*(degree+1)*(degree+2)*x**(degree-3)*(1-x)**2
    # This is the sufficient universal positive-window comparison. A
    # negative margin here is inconclusive. Actual windows can still pass.
    weak_margin=B/(2*.938)-(np.pi/2-v)*ratio/(B*T**3)
    return a,flux,dict(T=T,reference_radius_upper_sampled=radius_diagnostic,
            actual_end_radius=p,closure_error=p-pc,analytic_max_meridian=maxtrue,
            weak_sufficient_margin=weak_margin),nodes


def fixed_inner(profile,k,keep=False):
    # Integrate through the actual mollified transition on separate physical
    # subintervals before imposing the regular spherical condition at d.
    knots=np.unique(np.r_[profile.outer,D,profile.edges[(profile.edges>D)&(profile.edges<profile.outer)]])[::-1]
    mat=np.eye(2); path=[(profile.outer,mat.copy())]
    for high,low in zip(knots[:-1],knots[1:]):
        def rhs(v,y):
            beta,nb=profile.angle(v); p=float(profile.p(v)); sy=np.sin(beta)
            tab=np.array([[0.,sy/p**2],[k*k*p*nb/sy**2,0.]])
            return (-tab@y.reshape(2,2)).ravel()
        iv=solve_ivp(rhs,(high,low),mat.ravel(),rtol=3e-12,atol=1e-14,method='DOP853',
                     max_step=max(1e-7,(high-low)/24))
        if not iv.success: raise ValueError(iv.message)
        if keep: path.extend((v,y.reshape(2,2).copy()) for v,y in zip(iv.t[1:],iv.y.T[1:]))
        mat=iv.y[:,-1].reshape(2,2)
    return mat,path


def unpack(stats,i):
    return {k:float(v[i]) for k,v in stats.items()}


def root_states(pc,h,shelf,degree,lo,hi,inner):
    records=[]
    center=(lo+hi)/2
    for nstep in (100,220,480):
        def residual(v):
            a,f,_,_=outer_matrices(pc,[v],h,shelf,degree,nstep)
            yy=inner@np.array([a[0],f[0]])
            return yy[1]+2*yy[0]
        flo,fhi=residual(lo),residual(hi)
        if flo*fhi>0:
            # A coarse bracket can miss its low-resolution crossing. Preserve
            # that failed bracket; never reinterpret a local minimum as a zero.
            records.append(dict(steps=nstep,bracket=[flo,fhi],root=None))
            continue
        center=brentq(residual,lo,hi,xtol=2e-13)
        a,f,st,_=outer_matrices(pc,[center],h,shelf,degree,nstep)
        y=inner@np.array([a[0],f[0]])
        rec=dict(steps=nstep,root=center,regular_residual=float(y[1]+2*y[0]),
                 sphere_A=float(y[0]),sphere_flux=float(y[1]),**unpack(st,0))
        records.append(rec)
    return center,records


def pointwise_checks(profile,v,h,shelf,degree,k,steps):
    # Compute all source and angular data without importing previous scalar
    # BVP coefficients. At k=1 the exact solution is A=1/p.
    pc=float(profile.p(profile.outer)); a,f,st,rows=outer_matrices(pc,[v],h,shelf,degree,steps,k,keep=True)
    inner,path=fixed_inner(profile,k,True); initial=np.array([a[0],f[0]])
    state=inner@initial; data=[]
    for label in rows: data.append([float(x[0]) for x in label])
    tout=data[-1][0]; zc=data[-1][2]
    for vv,prop in path[1:]:
        b,nb=profile.angle(vv); p=float(profile.p(vv)); z=zc+float(profile.z(vv)-profile.z(profile.outer))
        aa,ff=prop@initial; data.append([tout+profile.outer-vv,p,z,b,nb,aa,ff])
    return np.array(data),state,unpack(st,0)


def primitive_field(profile,v,h,shelf,degree,steps):
    rows,state,st=pointwise_checks(profile,v,h,shelf,degree,2,steps)
    mode=base.old.oval(1.,1025); u0=2*np.pi*np.arange(1025)/1025
    curvature=-np.sum(mode[3]*mode[2],axis=1); c2=float(2*np.mean(curvature*np.cos(2*u0)))
    u=2*np.pi*np.arange(65)/65; c=np.cos(u); su=np.sin(u)
    er=np.column_stack((c,su,np.zeros(len(u)))); e=np.column_stack((-su,c,np.zeros(len(u))))
    ez=np.zeros_like(e); ez[:,2]=1
    # Matching the regular branch at the real sphere edge uses A there. Its
    # flux mismatch is retained; it would vanish at a continuum zero.
    delta=state[0]; sphere=[]
    for r in np.linspace(D,0,steps//2+1)[1:]:
        A=delta*(np.tan(r/2)/np.tan(D/2))**2
        sphere.append([rows[-1,0]+D-r,np.sin(r),rows[-1,2]+np.cos(r)-np.cos(D),r,1.,A,-2*A])
    rows=np.vstack((rows,sphere)); t,p,z,b,nb,a,f=rows.T
    sy=np.sin(b); pp=np.cos(b); T=-pp[:,None,None]*er+sy[:,None,None]*ez
    dl=np.divide(a,p*sy,out=np.zeros_like(a),where=p>1e-12)
    dm=np.divide(f,2*p*p,out=np.zeros_like(a),where=p>1e-12)
    dl[-1]=delta/(4*np.tan(D/2)**2); dm[-1]=-dl[-1]
    lref=np.divide(sy,p,out=np.ones_like(p),where=p>1e-12)
    dn=-nb/lref*dl
    wdot=c2*(-dn[:,None,None]*np.cos(2*u)[None,:,None]*e[None]+dm[:,None,None]*np.sin(2*u)[None,:,None]*T)
    w0=c2*np.sin(2*u)[:,None]*ez/2
    def integ(e0,a):
        dz=np.diff(t)[:,None,None]
        return e0[None]+np.concatenate((np.zeros_like(a[:1]),np.cumsum(dz*(a[:-1]+a[1:])/2,axis=0)))
    w=integ(w0,wdot); dT=np.cross(w,T)
    X0=c2*np.column_stack((np.cos(3*u)/3+c,-su+np.sin(3*u)/3,np.zeros(len(u))))/4
    dx=integ(X0,dT)
    du=np.stack([base.deriv(x,1) for x in dx]); de=np.cross(w,e[None])
    # Preserve the unscaled compatibility at the pole; avoid any division by p there.
    keep=p>1e-3
    enorm=np.linalg.norm(du-p[:,None,None]*de,axis=2)
    rr=du[keep]/p[keep,None,None]
    gram=[float(np.max(abs(2*np.sum(rr*e,axis=2)))),
          float(np.max(abs(np.sum(rr*T[keep],axis=2)+np.sum(dT[keep]*e,axis=2)))),
          float(np.max(abs(2*np.sum(dT*T,axis=2))))]
    return dict(waist_cos2_amplitude=c2,true_spherical_seam_flux_residual=float(state[1]+2*state[0]),
           max_unscaled_derivative_mismatch=float(enorm.max()),pole_position_spread=float(np.max(np.linalg.norm(dx[-1]-dx[-1].mean(axis=0),axis=1))),
           max_three_linear_gram_away_from_poles=gram,
           source_radius_upper=st['reference_radius_upper_sampled'])

def save(path,out):
    p=Path(path); tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n'); tmp.replace(p)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',default='r938_poisson_first_mode.json')
    ap.add_argument('--state-dir',default='r938_poisson_first_mode_states')
    ap.add_argument('--refine',type=int,default=5)
    args=ap.parse_args(); start=time.perf_counter_ns(); he.geometry('short-wide')
    p=he.IntegratedProfile(720); pc=float(p.p(p.outer))
    inner,_=fixed_inner(p,2); one,_=fixed_inner(p,1)
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             small_domain='positive beta-angle turn, optional high-slope cone, angle saddle, original fixed real pole',
             initial_D_lower=2.,curvature_limit=B,source_pc=pc,inner_transfer=inner.tolist(),groups=[],refined=[])
    requested_angles=np.linspace(.11,.546,21); rejected=0
    memory=[]; brackets=[]; near=[]
    for h in (.125,.16,.20,.25,.31):
        for shelf in (0.,.035,.07,.11,.15):
            for deg in (3.,4.,5.,6.,7.,8.):
                angles=requested_angles[make_lengths(pc,requested_angles,h,shelf,deg)>0]
                rejected+=len(requested_angles)-len(angles)
                if not len(angles):
                    out['groups'].append(dict(h=h,shelf=shelf,degree=deg,physical_angles=0))
                    continue
                A,F,st,_=outer_matrices(pc,angles,h,shelf,deg,64)
                yy=inner@np.stack((A,F)); defect=yy[1]+2*yy[0]
                norm=np.hypot(yy[0],yy[1]/2); relative=defect/np.maximum(norm,1e-14)
                thick=(st['analytic_max_meridian']<B)&(st['reference_radius_upper_sampled']<1.175)
                permissible=np.flatnonzero(thick)
                hits=np.flatnonzero(defect[1:]*defect[:-1]<=0)
                out['groups'].append(dict(h=h,shelf=shelf,degree=deg,coarse_roots=len(hits),
                    thick_samples=int(np.count_nonzero(thick)),min_relative=float(relative.min()),
                    max_relative=float(relative.max()),closest_thick=float(np.min(abs(relative[thick]))) if len(permissible) else None))
                for j in hits:
                    k=j if abs(relative[j])<abs(relative[j+1]) else j+1
                    x=unpack(st,k)
                    penalty=max(0,x['analytic_max_meridian']/B-1)+max(0,x['reference_radius_upper_sampled']/1.175-1)
                    brackets.append((penalty,-x['weak_sufficient_margin'],abs(relative[k]),h,shelf,deg,angles[j],angles[j+1]))
                if len(permissible):
                    j=permissible[np.argmin(abs(relative[permissible]))]
                    near.append((abs(relative[j]),h,shelf,deg,angles[j]))
                memory.extend([tuple(map(float,(h,shelf,deg,ang,d,r,st['T'][j],st['analytic_max_meridian'][j],
                              st['reference_radius_upper_sampled'][j],st['weak_sufficient_margin'][j])))
                               for j,(ang,d,r) in enumerate(zip(angles,defect,relative))])
    archive=dest/'all_source_mode_scan.npz'; np.savez_compressed(archive,rows=np.array(memory),inner=inner)
    out.update(sample_count=len(memory),nonpositive_tail_rejected=rejected,parameter_choices=len(memory)+rejected,bracket_count=len(brackets),
               independent_bend_count=len(out['groups']),closest_thick_samples=sorted(near)[:8],
               state_file=dict(name=archive.name,sha256=hashlib.sha256(archive.read_bytes()).hexdigest()))
    save(args.output,out)
    print(json.dumps(dict(samples=len(memory),brackets=len(brackets),top_brackets=sorted(brackets)[:4],
                         closest_thick=sorted(near)[:3])),flush=True)
    accepted=0
    for penalty,w,c,h,shelf,deg,lo,hi in sorted(brackets):
        center,records=root_states(pc,h,shelf,deg,lo,hi,inner)
        rec=dict(h=h,shelf=shelf,degree=deg,beta_bracket=[lo,hi],root_refinement=records)
        if records[-1]['root'] is None:
            out['refined'].append(rec); save(args.output,out); continue
        a1,f1,_,_=outer_matrices(pc,[center],h,shelf,deg,480,1)
        y1=one@np.array([a1[0],f1[0]])
        rec['k1_exact_global_control_error']=(y1-[1/np.sin(D),1/np.tan(D)]).tolist()
        rec['same_finest_angle']=[]
        for steps in (120,240,480):
            aa,ff,_,_=outer_matrices(pc,[center],h,shelf,deg,steps)
            y=inner@np.array([aa[0],ff[0]])
            rec['same_finest_angle'].append(dict(steps=steps,residual=float(y[1]+2*y[0])))
        rec['true_linear_field']=[dict(steps=n,**primitive_field(p,center,h,shelf,deg,n)) for n in (160,320)]
        out['refined'].append(rec); out['elapsed_ns']=time.perf_counter_ns()-start; save(args.output,out)
        accepted+=1
        print(json.dumps(dict(refined=accepted,root=records[-1],control=rec['k1_exact_global_control_error'],
                              fine_field=rec['true_linear_field'][-1])),flush=True)
        if accepted>=args.refine: break
    if not brackets and near:
        _,h,shelf,deg,ang=min(near)
        out['closest_without_root']=[]
        for n in (120,240):
            _,y,st=pointwise_checks(p,ang,h,shelf,deg,2,n)
            out['closest_without_root'].append(dict(steps=n,sphere=y.tolist(),**st))
    out['elapsed_ns']=time.perf_counter_ns()-start; save(args.output,out)


if __name__=='__main__':
    main()
