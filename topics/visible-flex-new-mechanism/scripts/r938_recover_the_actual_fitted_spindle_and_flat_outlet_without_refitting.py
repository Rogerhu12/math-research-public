"""Recover the single physical polar end of the returned compact material.

Use the archived final spindle parameter, pole, radial metric and single posed
disk. The reference-sphere check and the new positive ramp are independent.
Develop the flat annulus by its exact rulings. Compare with the saved opposing
open bridge through two position jets; no earlier fit or waist integration.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import resample

import r938_compact_true_axial_rims_for_the_new_polar_material as geometry
import r938_the_mild_physical_outlet_and_full_spindle_disk_with_matched_mixed_bridge as previous


POSE = np.array([[0., 0., -1.], [0., 1., 0.], [1., 0., 0.]])


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def dot(a, b):
    return np.sum(a*b, axis=-1)


def maxnorm(a):
    return float(np.max(np.linalg.norm(a, axis=-1)))


def angular(values, count=1):
    n = len(values)
    k = np.fft.fftfreq(n)*n
    # The real even-grid Nyquist cosine has zero odd derivatives at these
    # nodes. Its even derivatives retain the full frequency multiplier.
    if n % 2 == 0 and count % 2 == 1:
        k[n//2] = 0.
    factors = ((1j*k)**count).reshape((n,)+(1,)*(values.ndim-1))
    return np.fft.ifft(np.fft.fft(values, axis=0)*factors, axis=0).real


def filtered(values, cutoff):
    k = np.fft.fftfreq(len(values))*len(values)
    modes = np.fft.fft(values, axis=0)
    modes[abs(k)>cutoff+.25] = 0.
    return np.fft.ifft(modes, axis=0).real


def at(labels, values):
    """Periodic trigonometric interpolation at the actual material labels."""
    n = len(values)
    k = np.fft.fftfreq(n)*n
    weights = np.exp(1j*np.outer(labels, k))/n
    return (weights @ np.fft.fft(values, axis=0).reshape(n,-1)).real.reshape((len(labels),)+values.shape[1:])


def spindle(radius, u, sigma, pole):
    X, frame, shape = previous.spindle(radius, u, sigma, True)
    X = X @ POSE.T + [0.,0.,pole-1/np.sqrt(1+sigma)]
    frame = POSE @ frame
    return X,frame,shape


def packed_disk(radius, u, sigma, pole):
    X, frame, shape = spindle(radius,u,sigma,pole)
    return np.column_stack((shape[:,0]-1,shape[:,1],frame[:,:,0],frame[:,:,1],frame[:,:,2],X))


def parts(state):
    return (state[:,0],state[:,1],state[:,2:5],state[:,5:8],
            state[:,8:11],state[:,11:14])


def shape_from(p,v,rate,r,w):
    l0 = np.sqrt(1-v*v)/p
    return np.column_stack((l0*(1+r),l0*w,(rate+l0*w*w)/(1+r)))


def radial_field(metric,t,z,cutoff,project=True):
    p,v,pp = metric(t)
    l0 = np.sqrt(1-v*v)/p
    rate = -pp/np.sqrt(1-v*v)
    b = rate/l0
    r,w,e,T,N,X = parts(z)
    if min(1+r)<=.35 or not np.isfinite(z).all():
        raise ArithmeticError("Lost regular positive polar shape chart")
    nonlin = (w*w+b*r*r)/(1+r)
    ru = angular(r); wu = angular(w); pu = angular(nonlin)
    # radially outward physical arclength y=-t, so dx/dy=1/p.
    dr = (-wu+2*v*b*r-v*nonlin)/p
    dw = (b*ru-pu+v*(1+b)*w)/p
    pair = np.column_stack((dr,dw))
    if project:
        pair = filtered(pair,cutoff)
    shape = shape_from(p,v,rate,r,w)
    m = shape[:,1,None]; n = shape[:,2,None]
    return np.column_stack((pair,-m*N,-n*N,m*e+n*T,-T))


def check_at(metric,t,z):
    p,v,pp = metric(t)
    r,w,e,T,N,X = parts(z)
    l,m,n = shape_from(p,v,-pp/np.sqrt(1-v*v),r,w).T
    Xu = angular(X)
    return dict(angular_GW=[
        maxnorm(Xu-p*e),maxnorm(angular(e)+v*T-p*l[:,None]*N),
        maxnorm(angular(T)-v*e-p*m[:,None]*N),
        maxnorm(angular(N)+p*l[:,None]*e+p*m[:,None]*T)],
        frame_Gram=float(np.max(abs(np.einsum("uji,ujk->uik",np.stack((e,T,N),axis=2),np.stack((e,T,N),axis=2))-np.eye(3)))),
        maximum_abs_r_w=[float(max(abs(r))),float(max(abs(w)))],
        extreme_l_m_n=[[float(min(f)),float(max(f))] for f in (l,m,n)])


def integrate(metric,inner,outer,initial,steps,cutoff):
    """Fixed classical RK4 in outward arclength; retain the actual XYZ time history."""
    if not inner>outer or steps<20:
        raise ValueError("Invalid outward domain")
    dt=(inner-outer)/steps
    z=initial.copy()
    z[:,:2]=filtered(z[:,:2],cutoff)
    history=[z.copy()]
    off=0.
    for j in range(steps):
        t=inner-j*dt
        k1=radial_field(metric,t,z,cutoff)
        k2=radial_field(metric,t-dt/2,z+dt*k1/2,cutoff)
        k3=radial_field(metric,t-dt/2,z+dt*k2/2,cutoff)
        k4=radial_field(metric,t-dt,z+dt*k3,cutoff)
        z+=dt*(k1+2*k2+2*k3+k4)/6
        if j in (0,steps//2,steps-1):
            raw=radial_field(metric,t-dt,z,cutoff,False)[:,:2]
            off=max(off,float(np.max(abs(raw-filtered(raw,cutoff)))))
        history.append(z.copy())
    return np.linspace(inner,outer,steps+1),np.stack(history),off


def five_inner(data,h):
    """Inward t derivatives at the exterior endpoint of a run stored inside-out."""
    X=data[-1]
    a,b,c,d=[data[-1-i]-X for i in (1,2,3,4)]
    return (48*a-36*b+16*c-3*d)/(12*h),(-104*a+114*b-56*c+11*d)/(12*h*h)


def geometry_at(X,Xt,Xtt):
    Xu=angular(X);Xuu=angular(X,2);Xtu=angular(Xt)
    cross=np.cross(Xt,Xu)
    area=np.linalg.norm(cross,axis=1)
    if min(area)<1e-11:
        raise ArithmeticError("Sampled position differential lost rank at a comparison circle")
    N=cross/area[:,None]
    return Xu,Xtu,Xuu,N,area


def derivative_report(t,z,ts,hist,metric):
    p=metric(t)[0]
    r,w,e,T,N,X=parts(z);reads=[]
    for stride in (1,2):
        dt=stride*abs(ts[1]-ts[0])
        sub=hist[::-stride][::-1]
        Xt,Xtt=five_inner(sub[:,:,11:14],dt)
        Xu,Xtu,Xuu,normal,area=geometry_at(X,Xt,Xtt)
        l,m,n=shape_from(p,metric(t)[1],-metric(t)[2]/np.sqrt(1-metric(t)[1]**2),r,w).T
        reads.append(dict(stride=stride,actual_Gram=[float(max(abs(dot(Xt,Xt)-1))),
            float(max(abs(dot(Xt,Xu)/p))),float(max(abs(dot(Xu,Xu)/(p*p)-1)))],
            independent_shape_difference=[float(max(abs(dot(Xuu,normal)/p**2-l))),
            float(max(abs(dot(Xtu,normal)/p-m))),float(max(abs(dot(Xtt,normal)-n)))],
            minimum_area=float(min(area)),minimum_normal_agreement=float(min(dot(N,normal)))))
    return reads


def developed(given,t,star,pstar,slope,u):
    """Address the old rim by its differentiable degree-one ruling map."""
    p=pstar+slope*(t-star);c=pstar/p
    r0,w0,*_=parts(given)
    th=np.arctan2(w0,1+r0);dth=angular(th)
    xi=u.copy()
    for i in range(15):
        a=at(xi,th);da=at(xi,dth)
        ap=np.arcsin(c*np.sin(a));fp=(1-c*np.cos(a)/np.cos(ap))/slope
        J=1-da*fp;f=xi-(a-ap)/slope-u
        if min(J)<.08:raise ArithmeticError("Recovered ruling left the proven graph range")
        xi-=f/J
        if max(abs(f))<8e-14:break
    a=at(xi,th);da=at(xi,dth);ap=np.arcsin(c*np.sin(a))
    J=1-da*(1-c*np.cos(a)/np.cos(ap))/slope
    err=max(abs(xi-(a-ap)/slope-u))
    if err>5e-12:raise ArithmeticError("Actual angular inversion did not converge")
    rim=at(xi,given);r,w,e,T,N,X=parts(rim)
    v=np.cos(a)[:,None]*T-np.sin(a)[:,None]*e
    perp=np.cos(a)[:,None]*e+np.sin(a)[:,None]*T
    # Stable difference of the two developed radial coordinates, also at p=pstar.
    disp=(p-pstar)*(p+pstar)/(slope*(np.sqrt(p*p-pstar*pstar*np.sin(a)**2)+pstar*np.cos(a)))
    Y=X+disp[:,None]*v
    et=np.cos(ap)[:,None]*perp-np.sin(ap)[:,None]*v
    tt=np.sin(ap)[:,None]*perp+np.cos(ap)[:,None]*v
    ellstar=np.sqrt(1-slope*slope)*(1+r)/pstar
    ell=c*ellstar*np.cos(ap)/(J*np.cos(a))
    tangent=np.tan(ap)
    b=np.column_stack((ell,ell*tangent,ell*tangent*tangent))
    return dict(u=u,t=t,p=p,X=Y,e=et,T=tt,N=N,shape=b,ruling_foot=xi,ruling_J=J,
                inversion_max=float(err))


def jets(read,v):
    p=read["p"];e=read["e"];T=read["T"];N=read["N"]
    l,m,n=read["shape"].T
    return dict(X=read["X"],Xt=T,Xu=p*e,Xtt=n[:,None]*N,
                Xtu=v*e+p*m[:,None]*N,Xuu=-p*v*T+p*p*l[:,None]*N)


def join_reads(profile,physical,t,u,grid_t):
    """Independent position spline on the saved opposing bridge, restricted to its own side."""
    A=profile.A;B=A+profile.W
    ts=physical["t"];sel=(ts>=A-2e-12)&(ts<=B+2e-12)
    ts=ts[sel];xyz=resample(physical["X"][sel],len(u),axis=1)
    if len(ts)<20:
        raise ValueError("Insufficient frozen parent positions")
    interp=CubicSpline(ts,xyz,axis=0)
    X=interp(t);Xt=interp(t,1);Xtt=interp(t,2)
    Xu=angular(X);Xuu=angular(X,2);Xtu=angular(Xt)
    wanted=jets(grid_t,profile.at(t)[1])
    observed=dict(X=X,Xt=Xt,Xu=Xu,Xtt=Xtt,Xtu=Xtu,Xuu=Xuu)
    p=profile.at(t)[0]
    diff={k:maxnorm(wanted[k]-val) for k,val in observed.items()}
    cross=np.cross(Xt,Xu);area=np.linalg.norm(cross,axis=1)
    ok=area>1e-10
    nn=np.divide(cross,area[:,None],out=np.zeros_like(cross),where=ok[:,None])
    raw=np.column_stack((dot(Xuu,nn)/p**2,dot(Xtu,nn)/p,dot(Xtt,nn)))
    held_ids=np.unique(np.r_[np.arange(0,len(ts),2),len(ts)-1])
    alternate=CubicSpline(ts[held_ids],xyz[held_ids],axis=0)
    held=[maxnorm(alternate(t,j)-interp(t,j)) for j in (0,1,2)]
    frame_data=resample(physical["frames"][sel],len(u),axis=1)
    frame=CubicSpline(ts,frame_data,axis=0)
    ff=frame(t);ff_t=frame(t,1)
    fe,ft,fn=ff[:,:3],ff[:,3:6],ff[:,6:9]
    from_frame=np.column_stack((dot(angular(fe),fn)/p,dot(ff_t[:,:3],fn),dot(ff_t[:,3:6],fn)))
    observed["frame_shape"]=from_frame
    report=dict(t=float(t),frame_and_position_jet_distances=diff,
                parent_frame_distances=[maxnorm(fe-grid_t["e"]),maxnorm(ft-grid_t["T"]),maxnorm(fn-grid_t["N"])],
                parent_frame_recovered_shape_difference=np.max(abs(from_frame-grid_t["shape"]),axis=0).tolist(),
                parent_radial_interpolation_half_grid_X_Xt_Xtt=held,
                parent_sampled_material_Gram=[float(max(abs(dot(Xt,Xt)-1))),float(max(abs(dot(Xt,Xu)/p))),
                    float(max(abs(dot(Xu,Xu)/p**2-1)))],
                parent_minimum_area=float(min(area)),parent_excluded_shape_nodes=int(np.count_nonzero(~ok)),
                parent_to_exact_shape_in_the_fixed_material_frame=[float(max(abs(v))) for v in (raw-grid_t["shape"])[ok].T] if any(ok) else None,
                notes="The frozen bridge's independent positions may violate the metric. Its reported shape components divide by the prescribed p; the full six position-jet distances are given separately.")
    return observed,report


def archive(out,name,**arrays):
    path=out/name;tmp=out/(path.stem+".partial.npz")
    np.savez_compressed(tmp,**arrays);tmp.replace(path)
    return dict(name=path.name,bytes=path.stat().st_size,sha256=digest(path))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parent","out"):ap.add_argument("--"+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());ans={};out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    def save():
        ans["elapsed_ns"]=time.perf_counter_ns()-start
        tmp=out/"report.tmp";tmp.write_text(json.dumps(ans,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    ans.update(status="entered",source_sha256=digest(Path(__file__)),levels=[],new_fits=0,repeated_old_shoulder_integrations=0)
    save()
    try:
        root=args.parent;oldfile=root/"summary.json"
        if digest(oldfile)!=cfg["parent_summary_sha256"]:raise ValueError("Unaddressed completed compact run")
        old=json.loads(oldfile.read_bytes())
        row=old["levels"][cfg["parent_level"]]
        if old["source_sha256"]!=cfg["parent_source_sha256"]:
            raise ValueError("Wrong preceding compact material source")
        if cfg["require_fixed_field_read"] and row["settings"]["iterations"]!=0:
            raise ValueError("The requested validation level changed the returned coefficients")
        def get(k):
            spec=row[k];fn=root/spec["name"]
            if digest(fn)!=cfg["parent_fields"][k] or digest(fn)!=spec["sha256"] or fn.stat().st_size!=spec["bytes"]:
                raise ValueError("Unaddressed final physical bundle: "+k)
            with np.load(fn,allow_pickle=False) as archive:return {k:archive[k] for k in archive.files}
        F=get("field_checkpoint");P=get("real_position_checkpoint");D=get("single_disk_checkpoint")
        par=old["new_material"];profile=geometry.Profile(par)
        if not np.allclose(F["metric_segment_widths"],profile.widths,rtol=0,atol=3e-12) or not np.allclose(F["metric_boundary_values"],profile.p0,rtol=0,atol=3e-12):
            raise ValueError("The actual fitted radial pieces or boundary values differ")
        sigma,pole=map(float,F["all_coefficients"][-2:])
        if not .19-2e-15<=sigma<=.23+2e-15 or not 1.14-2e-15<=pole<=1.17+2e-15:
            raise ValueError("Actual final polar choice is outside the proven parameter box")
        old_u=D["physical_azimuths"]
        dX,dE,_=spindle(.10,old_u,sigma,pole)
        pose_error=[maxnorm(dX-D["single_disk_X"][0]),float(np.max(abs(dE-D["single_disk_frame"][0])))]
        if max(pose_error)>2e-12:raise ValueError("The actual single physical disk, frame or registration changed")
        B=profile.A+profile.W
        inner=profile.starts[7];star=profile.starts[6];outer=profile.starts[5]
        if abs((B-inner)-.06)>5e-13 or abs((inner-star)-.04)>5e-13 or not .35<star-outer<.37:
            raise ValueError("The proved true outward pieces changed")
        pstar,vstar,_=profile.at(star)
        def sphere(t):
            rr=.10+B-t
            return np.sin(rr),-np.cos(rr),-np.sin(rr)
        ans.update(material=par,restored_sigma=sigma,restored_pole=pole,actual_disk_identity_error=pose_error,
                   parent_summary_sha256=cfg["parent_summary_sha256"],parent_fields=cfg["parent_fields"],
                   times=[B,inner,star,outer],whole_middle_or_closed_sphere_verified=False)
        save()
        old_hit=None
        for setting in cfg["levels"]:
            n=setting["angular"];cut=setting["retained_mode"];steps=setting["radial_steps"]
            if n<4*cut+4 or n%4 or cut%2 or not 8<=cut<=40:raise ValueError("Unsupported product or Fourier resolution")
            u=2*np.pi*np.arange(n)/n
            rec=dict(settings=setting);ans["levels"].append(rec);save()
            t0,sdata,off=integrate(sphere,B,inner,packed_disk(.10,u,sigma,pole),steps,cut)
            truth=packed_disk(.16,u,sigma,pole)
            rec["independent_known_spherical_transfer"]=dict(
                shape=float(np.max(abs(sdata[-1,:,:2]-truth[:,:2]))),frame=float(np.max(abs(sdata[-1,:,2:11]-truth[:,2:11]))),
                position=maxnorm(sdata[-1,:,11:14]-truth[:,11:14]),off_mode_outward_rhs=off)
            save()
            if max(rec["independent_known_spherical_transfer"][k] for k in ("position","frame","shape"))>5e-4:
                raise ArithmeticError("Known true spindle transfer failed at this resolution")
            tz,history,off=integrate(profile.at,inner,star,truth,steps,cut)
            z=history[-1]
            rec["positive_ramp"]=dict(theta_clock_off_mode_outward_rhs=off,endpoint=check_at(profile.at,star,z),
                   independent=derivative_report(star,z,tz,history,profile.at))
            rec["ramp_checkpoint"]=archive(out,f"positive-ramp-{n}.npz",t=tz,u=u,fields=history[:,:,0:2],X=history[:,:,11:14],
                  e=history[:,:,2:5],T=history[:,:,5:8],N=history[:,:,8:11])
            save()
            # Provide a right-hand independent physical derivative at the actual new outer seam.
            fine=(star-outer)/steps
            loc=[developed(z,outer+i*fine,star,pstar,vstar,u) for i in reversed(range(9))]
            hit=loc[-1];want=jets(hit,vstar)
            actual,oldreport=join_reads(profile,P,outer,u,hit)
            if old_hit is not None:
                rec["change_from_previous_resolution"]={k:maxnorm(hit[k]-at(hit["u"],old_hit[k]))
                    for k in ("X","e","T","N","shape")}
            old_hit=hit
            independent=[]
            for stride in (1,2):
                positions=np.stack([q["X"] for q in loc[::-stride][::-1]])
                Xt,Xtt=five_inner(positions,fine*stride);Xtu=angular(Xt)
                independent.append(dict(stride=stride,Xt=maxnorm(Xt-want["Xt"]),Xtt=maxnorm(Xtt-want["Xtt"]),
                               Xu=maxnorm(angular(hit["X"])-want["Xu"]),Xuu=maxnorm(angular(hit["X"],2)-want["Xuu"]),
                               Xtu=maxnorm(Xtu-want["Xtu"])))
            circles=[developed(z,star+(outer-star)*i/12,star,pstar,vstar,u) for i in range(13)]
            rec["flat"]=dict(minimum_ruling_J=min(float(min(v["ruling_J"])) for v in circles),
                 inverse_error=max(v["inversion_max"] for v in circles),
                 sampled_rank_one_shape_peak=max(float(max(abs(v["shape"][:,0]+v["shape"][:,2]))) for v in circles),
                 independent_outer_position_two_jet=independent)
            rec["opposing_frozen_open_bridge"]=oldreport
            rec["outer_checkpoint"]=archive(out,f"true-outer-rim-{n}.npz",u=u,t=outer,p=hit["p"],
                  sigma=sigma,pole=pole,e=hit["e"],T=hit["T"],N=hit["N"],shape=hit["shape"],
                  ruling_foot=hit["ruling_foot"],ruling_J=hit["ruling_J"],**want,
                  **{"opposing_"+k:v for k,v in actual.items()})
            save()
            print("SINGLE_PHYSICAL_POLAR_OUTLET",json.dumps(rec),flush=True)
        ans["status"]="recovered the fitted single polar end and compared both physical sides of the remaining annulus";save()
    except Exception as exc:
        ans.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
