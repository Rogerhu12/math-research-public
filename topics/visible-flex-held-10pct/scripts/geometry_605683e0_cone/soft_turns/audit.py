"""Read an accepted two-turn Cartesian field, physical cut jets and same-field geometry."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import PPoly

from solve import SOURCE_CONFIG, digest, model, read_port, setup, write


def source_port(meta):
    cfg=meta["config_sha256"]
    if cfg==SOURCE_CONFIG:
        port=read_port()
        from solve import HERE
        path=HERE/"port.json"
    else:
        from polar_shoulder import METRIC_SHA, provider
        if cfg!=METRIC_SHA:
            raise ValueError("Unrecognized physical tail")
        port,path=provider()
    if digest(path)!=meta["port_file_sha256"]:
        raise ValueError("The linear boundary map differs from the accepted prefix")
    return port


def read_field(src, packet):
    adaptive, cls=setup(src)
    meta=json.loads((packet/"summary.json").read_text())
    if not meta["solver_success"]:
        raise ValueError("A different radial profile or unaccepted field was supplied")
    if any(digest(packet/name)!=meta[key] for name,key in (("state.npz","raw_sha256"),("physical.npz","quintic_sha256"))):
        raise ValueError("Different complete accepted field")
    with np.load(packet/"state.npz",allow_pickle=False) as p:
        x,y,par=p["x"],p["y"],p["p"]
    with np.load(packet/"physical.npz",allow_pickle=False) as p:
        s,coeff,saved_H=p["s"],p["coeff"],p["H"]
        if not np.array_equal(p["p"],par):
            raise ValueError("The raw and physical parameter arrays differ")
    if coeff.shape!=(6,len(s)-1,3*meta["modes"]+1) or not np.isfinite(coeff).all() or not np.all(np.diff(s)>0):
        raise ValueError("Invalid physical polynomial")
    obj=model(cls,source_port(meta),meta["requested_q"],meta["modes"],meta["fixed"],meta["reference_peak"],meta.get("turn_caps",(1.5,1.9)))
    f=obj.flow(par[0])
    rebuilt=obj.chart(x,par[0])[0]
    if rebuilt.shape!=s.shape or not np.isfinite(rebuilt).all() or not np.all(np.diff(rebuilt)>0):
        raise ValueError("Invalid recalled native physical chart")
    diff=abs(rebuilt-s)
    ulps=diff/np.spacing(np.maximum(1.,abs(s)))
    mesh_check=dict(bitwise=bool(np.array_equal(rebuilt,s)),maximum_absolute=float(diff.max()),
                    maximum_scaled_ulps=float(ulps.max()),location=int(ulps.argmax()),
                    start_rebuilt=float(rebuilt[0]),start_saved=float(s[0]),end_rebuilt=float(rebuilt[-1]),end_saved=float(s[-1]))
    print(json.dumps({"recalled_physical_mesh":mesh_check}),flush=True)
    if ulps.max()>8 or s[0]!=0 or abs(float(f.end)-s[-1])>8*np.spacing(max(1.,abs(s[-1]))):
        raise ValueError("The original quintic mesh and independently recalled chart differ beyond their binary64 allowance")
    meta["recalled_physical_mesh"]=mesh_check
    sol=SimpleNamespace(x=s,y=y,p=par,sol=PPoly.construct_fast(coeff,s,extrapolate=False,axis=1))
    if not np.array_equal(saved_H,np.asarray(meta["H"])):
        raise ValueError("Different represented signed cut height")
    return meta,obj,f,sol


def jets(obj,f,sol,s,h,N,basis):
    B,B1,B2=basis
    Y=sol.sol(s)
    Yp=sol.sol(s,1)
    Ypp=sol.sol(s,2)
    fr,Fsp,dW=f.velocity_s(s,Y,Yp,B1,B2)
    g=fr["geo"]
    rho=g["rho"]
    v=g["v"]
    Fsc=g["s1"]+obj.q*f.values(Yp,B)
    Fsc[:,:,2]+=np.mean(fr["V"][:,:,2],axis=1)[:,None]
    Fssc=g["s2"]+obj.q*f.values(Ypp,B)
    Fssc[:,:,2]+=np.mean(dW[:,:,2],axis=1)[:,None]
    Fs=Fsc-v[:,:,None]*fr["d"]
    Ft=fr["d"]/rho[:,:,None]
    Ftt=fr["dd"]/rho[:,:,None]**2-fr["d"]*g["rhop"][:,:,None]/rho[:,:,None]**3
    Fst=(Fsp-g["vp"][:,:,None]*fr["d"]-v[:,:,None]*fr["dd"])/rho[:,:,None]
    Fss=Fssc-2*v[:,:,None]*Fsp+v[:,:,None]**2*fr["dd"]+(v*g["vp"]-g["vs"])[:,:,None]*fr["d"]
    pos=g["pos"]+obj.q*f.values(Y,B)
    pos[:,:,2]+=h[:,None]
    return pos,Fs,Ft,Fss,Fst,Ftt


def audit(a):
    meta,obj,f,sol=read_field(a.source.resolve(),a.packet)
    out=a.out
    out.mkdir(parents=True,exist_ok=False)
    N=max(384,32*obj.M)
    basis=f.basis(N)
    guard_N=1024
    _,BG1,BG2=f.basis(guard_N)
    s=np.unique(np.r_[np.linspace(0,sol.x[-1],241),sol.x,(sol.x[:-1]+sol.x[1:])/2])
    minimum=float("inf")
    worst=None
    for start in range(0,len(s),8):
        ss=s[start:start+8]
        g=f.geo(ss,guard_N)
        Y=sol.sol(ss)
        d=g["p1"]+obj.q*f.values(Y,BG1)
        dd=g["p2"]+obj.q*f.values(Y,BG2)
        length=np.linalg.norm(d,axis=2)
        tangent=d/length[:,:,None]
        nvec=dd-np.sum(dd*tangent,axis=2)[:,:,None]*tangent
        curvature=np.linalg.norm(nvec,axis=2)/length**2
        radius,rate,_=f.profile(ss)
        margin=1-(rate[:,None]/(radius[:,None]*curvature))**2
        j=np.unravel_index(margin.argmin(),margin.shape)
        if float(margin[j])<minimum:
            minimum=float(margin[j])
            worst=dict(s=float(ss[j[0]]),psi=float(2*np.pi*j[1]/guard_N),radius=float(radius[j[0]]),rate=float(rate[j[0]]))
    guard=dict(minimum=minimum,worst=worst,angular=guard_N,meridian=len(s))
    write(out/"guard.json",guard)
    print(json.dumps({"physical_guard":guard}),flush=True)
    h=f.height_integral(sol,s,N,6)
    sup,ball,kmax=float("inf"),0.,0.
    min_support_s=None
    for block in range(0,len(s),12):
        sub=s[block:block+12]
        X,Xs,Xt,Xss,Xst,Xtt=jets(obj,f,sol,sub,h[block:block+12],N,basis)
        normal=np.cross(Xt,Xs)
        normal/=np.linalg.norm(normal,axis=2)[:,:,None]
        dot=lambda p,q:np.sum(p*q,axis=-1)
        S=dot(X,normal);j=np.unravel_index(S.argmin(),S.shape)
        if float(S[j])<sup:
            sup=float(S[j]);min_support_s=float(sub[j[0]])
        ball=max(ball,float(np.max(np.linalg.norm(X,axis=2))))
        E,F,G=dot(Xs,Xs),dot(Xs,Xt),dot(Xt,Xt)
        L,M,Z=dot(Xss,normal),dot(Xst,normal),dot(Xtt,normal)
        den=E*G-F*F;tr=(L*G+Z*E-2*M*F)/den;det=(L*Z-M*M)/den
        kmax=max(kmax,float(np.max((abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*det)))/2)))
    Ncut=4096
    end=np.array([sol.x[-1]])
    hh=h[-1:]
    X,Xs,Xt,Xss,Xst,Xtt=[u[0] for u in jets(obj,f,sol,end,hh,Ncut,f.basis(Ncut))]
    _,ap,app=f.profile(end)
    if abs(app[0])>1e-14 or abs(ap[0]+1/math.sqrt(obj.port["cut"]["E"]))>1e-14:
        raise ValueError("Cut is not on the terminal cone")
    Xr=Xs/ap[0]
    Xrr=(Xss-Xr*app[0])/ap[0]**2
    Xrt=Xst/ap[0]
    if abs(np.mean(X[:,0]))>1e-13 or abs(np.mean(X[:,1]))>1e-13:
        raise ValueError("The cut no longer has the expected azimuth symmetry")
    frequencies=np.arange(2,97,2)
    def spectrum(v):
        ft=np.fft.rfft(-np.asarray(v,dtype=float))/Ncut
        return 2*ft.real[frequencies],float(max(abs(ft.imag[frequencies]))),float(np.sum(abs(ft[97:])))
    H,Hsin,Htail=spectrum(X[:,2]);Hr,Hrsin,Hrtail=spectrum(Xr[:,2]);Hrr,Hrrsin,Hrrtail=spectrum(Xrr[:,2])
    err=float(np.max(abs(H[:obj.M]-meta["H"])))
    if err>1e-13:
        raise ValueError("The full physical-angle readback differs from the native port")
    np.savez_compressed(out/"cut-cartesian.npz",theta=2*np.pi*np.arange(Ncut)/Ncut,X=X,Xr=Xr,Xt=Xt,Xrr=Xrr,Xrt=Xrt,Xtt=Xtt)
    port=dict(recalled_physical_mesh=meta["recalled_physical_mesh"],source_cfg_sha256=meta["config_sha256"],source_port_sha256=meta["port_file_sha256"],source_state_sha256=meta["raw_sha256"],source_quintic_sha256=meta["quintic_sha256"],
              source_metadata_sha256=digest(a.packet/"summary.json"),source_modes=obj.M,cut_r=obj.port["cut"]["radius"],cut_w=obj.port["cut"]["backgroundSlope"],
              source_q=meta["requested_q"],actual_primary=meta["actual_primary"],source_peak=meta["peak"],fixed=meta["fixed"],
              physical_angle_count=Ncut,orders=frequencies.tolist(),H=H.tolist(),Hr=Hr.tolist(),Hrr=Hrr.tolist(),
              signed_height_sign=-1,original_native_H_difference=err,mean_native_cartesian=[float(np.mean(x[:,2])) for x in (X,Xr,Xrr)],
              sine_half_max=[Hsin,Hrsin,Hrrsin],unrepresented_above96_fft_l1=[Htail,Hrtail,Hrrtail],cartesian_sha256=digest(out/"cut-cartesian.npz"))
    write(out/"port.json",port)
    cut_radius=np.linalg.norm(X[:,:2],axis=1)
    cut_normal=np.cross(Xt,Xs)
    cut_normal/=np.linalg.norm(cut_normal,axis=1)[:,None]
    rows=dict(full_field_guard=guard,source_modes=obj.M,source_q=meta["requested_q"],actual_primary=meta["actual_primary"],source_peak=meta["peak"],fixed=meta["fixed"],
              state_sha256=meta["raw_sha256"],quintic_sha256=meta["quintic_sha256"],meridian_nodes=meta["nodes"],s_samples=len(s),angles=N,
              prefix_twice_ball_radius_h0=2*ball,prefix_minimum_outward_support=sup,minimum_support_s=min_support_s,
              prefix_maximum_principal_curvature=kmax,sampled_cut_z_range=[float(X[:,2].min()),float(X[:,2].max())],
              sampled_cut_xy_radius_range=[float(cut_radius.min()),float(cut_radius.max())],
              sampled_cut_height_gradient_max=float(np.max(np.sqrt(np.maximum(0,1-cut_normal[:,2]**2)))),
              support_gap=meta["axis_support_gap"],metric_l1=meta["audit"]["metric_l1"],cut_signed_H1=H[0],cut_signed_Hr1=Hr[0],
              native_physical_bc=meta["audit"]["physical_bc_max"],
              terminal_kind=meta.get("terminal_kind","linear-DN"),
              scope="Same-field angular and meridian samples including recalled mean height. Global metric, seam, fixed holding and reach require separate evidence.")
    write(out/"geometry.json",rows)
    print(json.dumps(rows),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--packet",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    audit(p.parse_args())
