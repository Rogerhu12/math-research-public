"""Measure the three original finite metric components on a retained or reverse-lifted field."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import gc
import json
from pathlib import Path
from types import SimpleNamespace
import sys

import numpy as np
from scipy.interpolate import PPoly

from restore import digest, read

HERE = Path(__file__).resolve()
SCRIPTS = HERE.parents[2]
sys.path[:0] = [str(SCRIPTS), str(SCRIPTS / "resume_m3")]
from resume_f9f458c8_newton import make_model
from prepare_lifted_mode_restart import embed, lift_weights


def model(record, inputs, core, work, port):
    opts = record["command"].copy()
    for key, path in {
        "source-topic": work / "multistage-source",
        "short-bridge": work / "runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "core-module": SCRIPTS / "resume_f9f458c8_gauge/material_support_factory.py",
        "core-config": core, "profile": inputs/"gauge-profile.json", "chart": inputs/"chart.json", "port": port,
    }.items():
        i = opts.index("--"+key)+1
        if key not in ("source-topic","short-bridge") and digest(path) != record["inputs"][opts[i]]:
            raise ValueError("Changed archived "+key)
        opts[i] = str(path.resolve())
    return make_model(opts)


def original_low_modes(array, m, upper):
    return np.concatenate([array[:1],*[array[1+j*upper:1+j*upper+m] for j in range(3)]])


def install_value_projection(obj,p):
    # Geometry uses the unlifted nodal projection, without any Jacobian columns.
    flow=obj.flow(p[0])
    from fixed_metric_mode3_core import PlanarSupportCore
    core=PlanarSupportCore(obj.seed_support_amplitude,p[1:]*obj.pscale,3)
    n=max(2048,128*obj.M)
    ang=flow.angular(n)
    values=core.evaluate(ang[1])["F"]
    basis=flow.basis(n)[0]
    projection=flow.project((values-ang[4])[None,:,:],basis)[:,0]/obj.q
    flow.exact_lift_core=core
    flow.exact_lift_initial=projection.copy()
    flow.exact_lift_cache={}
    return projection


def upper_projection(record,inputs,core,work,port,x,p):
    obj=model(record,inputs,core,work,port)
    inlet=install_value_projection(obj,p)
    s,ds=obj.chart(x,p[0])
    return inlet,s,ds,lift_weights(obj.flow(p[0]),s)[0],obj.pscale


def reverse_lift(args, rec, input_dir, core_dir):
    lower,upper=48,64
    upper_run=read(args.archive/"last-unaccepted/run.json")
    before=args.archive/"last-unaccepted"
    pointer=read(before/"latest-unaccepted-nodal-checkpoint.json")
    file=before/pointer["file"]
    if digest(file)!=pointer["sha256"] or pointer["checkpoint_ordinal"]!=1:
        raise ValueError("Invalid first M64 Jacobian input")
    with np.load(file,allow_pickle=False) as z:
        p1=z["p"]
        x=z["x"]
        lifted=z["y"]
    with ProcessPoolExecutor(max_workers=1,mp_context=multiprocessing.get_context("spawn")) as pool:
        high_in,s1,ds1,h,scale=pool.submit(upper_projection,upper_run,input_dir,core_dir/"core.json",
                                          args.work,args.port64,x,p1).result()
    lower_model=model(rec,input_dir,core_dir/"core.json",args.work,args.port48)
    p0=np.array(rec["raw_return"]["parameters"])
    mapped=np.zeros(upper)
    mapped[0]=p0[0]
    mapped[1:lower]=p0[1:]*lower_model.pscale/scale[:lower-1]
    if not np.array_equal(p1,mapped):
        raise ValueError("The M64 controls are not the complete rescaling of the true M48 controls")
    low_in=install_value_projection(lower_model,p0)
    delta=high_in-embed(low_in,lower,upper)
    s,ds=lower_model.chart(x,p0[0])
    if not (np.array_equal(s,s1) and np.array_equal(ds,ds1)):
        raise ValueError("Different material nodes in reverse lift")
    change=h[None,:]*delta[:,None]
    state=original_low_modes(lifted-change,lower,upper)
    replay=embed(state,lower,upper)+change
    err=float(np.max(np.abs(lifted-replay)))
    if err>8*np.finfo(float).eps*max(1.,float(np.max(np.abs(lifted)))):
        raise ValueError("Forward replay of reverse lift disagrees")
    detail={"upper_before_J_sha256":digest(file),"nodes":len(x),"forward_replay_linf":err,
            "forward_replay_exact":bool(np.array_equal(lifted,replay)),
            "common_projection_difference_max":float(np.max(np.abs(original_low_modes(delta,lower,upper))))}
    gc.collect()
    f=lower_model.flow(p0[0])
    # Evaluate the unchanged original local C2 construction in small
    # consecutive blocks and concatenate the interval coefficients.
    if args.peaks:
        peaks=[v["s"] for v in read(args.peaks)["components"]]
        cells={}
        for at in peaks:
            i=min(len(s)-2,int(np.searchsorted(s,at,side="right"))-1)
            if not 0<=i<len(s)-1:
                raise ValueError("Outside recovered physical mesh")
            sl=slice(i,i+2)
            cells[at]=f.c2_interpolant(SimpleNamespace(x=s[sl],y=state[:,sl],p=p0))
        def local_pp(z,order=0):
            if len(z)!=1: raise ValueError("Select one measured peak")
            return cells[float(z[0])](z,order)
        return lower_model,p0,local_pp,detail
    pieces=[]
    for i in range(0,len(x)-1,5):
        sl=slice(i,min(i+6,len(x)))
        pp=f.c2_interpolant(SimpleNamespace(x=s[sl],y=state[:,sl],p=p0))
        pieces.append(pp.c)
    pp=PPoly.construct_fast(np.concatenate(pieces,axis=1),s,axis=1,extrapolate=False)
    return lower_model,p0,pp,detail


def split_velocity(flow,pp,s,q,basis):
    """Separate resolved meridian derivative error from omitted angular velocity."""
    B,B1,B2=basis
    n=B.shape[1]
    z=np.array([s])
    Y,Yp=pp(z),pp(z,1)
    f=flow.frame(z,q*Y,B1,B2)
    geo=f["geo"]
    V=f["V"].copy()
    V[:,:,2]-=np.mean(V[:,:,2],axis=1)[:,None]
    velocity=V-geo["s1"]
    projected=flow.values(flow.project(velocity,B),B)
    represented=q*flow.values(Yp,B)-projected
    omitted=projected-velocity
    total=q*flow.values(Yp,B)-velocity
    angular_frequency=np.fft.fftfreq(n)*n
    Ft=f["d"]/geo["rho"][:,:,None]
    a=flow.profile(z)[0]
    def physical_rate(vector):
        dpsi=np.fft.ifft(1j*angular_frequency[None,:,None]*np.fft.fft(vector,axis=1),axis=1).real
        return 2*np.sum(Ft*dpsi,axis=2)/(geo["rho"]*a[:,None]**2)
    output={}
    for label,v in (("resolved",represented),("omitted",omitted),("total",total)):
        rate=physical_rate(v)
        output[label]=dict(velocity_linf=float(np.linalg.norm(v,axis=2).max()),
                           arclength_rate_l1=float(np.sum(np.abs(np.fft.fft(rate[0])/n))))
    # Compare the actual velocity in one common audit grid under a virtual
    # angular enrichment. The physical surface and its metric stay identical.
    m=(B.shape[0]-1)//3
    psi=2*np.pi*np.arange(n)/n
    er=np.stack([np.cos(psi),np.sin(psi),np.zeros(n)],axis=1)
    et=np.stack([-np.sin(psi),np.cos(psi),np.zeros(n)],axis=1)
    coeff=np.fft.rfft(np.stack([np.sum(velocity[0]*er,axis=1),np.sum(velocity[0]*et,axis=1),velocity[0,:,2]],axis=1),axis=0)
    studies=[]
    for cut in (m,m+2,m+8,m+16,2*m):
        # Retain radial/vertical cosine and tangential sine at physical 3j.
        trunc=np.zeros_like(coeff)
        trunc[0,0]=coeff[0,0].real
        bins=3*np.arange(1,cut+1)
        trunc[bins,0]=coeff[bins,0].real
        trunc[bins,1]=1j*coeff[bins,1].imag
        trunc[bins,2]=coeff[bins,2].real
        cylindrical=np.fft.irfft(trunc,n=n,axis=0)
        value=er*cylindrical[:,0,None]+et*cylindrical[:,1,None]
        value[:,2]=cylindrical[:,2]
        tail=value[None,:,:]-velocity
        row=dict(cut_modes=cut,velocity_tail_linf=float(np.linalg.norm(tail,axis=2).max()),
                 arclength_rate_tail_l1=float(np.sum(np.abs(np.fft.fft(physical_rate(tail)[0])/n))))
        if cut==m: row["native_projection_linf_difference"]=float(np.max(np.abs(value-projected[0])))
        studies.append(row)
    output["virtual_cutoffs_on_same_field"]=studies
    output["recombination_linf"]=float(np.max(np.abs(total-(represented+omitted))))
    return output


def components(obj,p,pp):
    install_value_projection(obj,p)
    flow=obj.flow(p[0])
    m=len(p)
    n=16*(3*m+1)
    B,B1,B2=flow.basis(n)
    grid=np.unique(np.r_[np.linspace(0,flow.end,151),pp.x,(pp.x[:-1]+pp.x[1:])/2])
    peaks=[None]*3
    for i in range(0,len(grid),4):
        s=grid[i:i+4]
        Y,Yp=pp(s),pp(s,1)
        a=flow.profile(s)[0]
        frame=flow.frame(s,obj.q*Y,B1,B2)
        geo=frame["geo"]
        Fsc=geo["s1"]+obj.q*flow.values(Yp,B)
        Fsc[:,:,2]+=np.mean(frame["V"][:,:,2],axis=1)[:,None]
        Fs=Fsc-geo["v"][:,:,None]*frame["d"]
        Ft=frame["d"]/geo["rho"][:,:,None]
        E=np.sum(Fs*Fs,axis=2)
        F=np.sum(Fs*Ft,axis=2)
        G=np.sum(Ft*Ft,axis=2)
        errors=np.stack((E-1,F/a[:,None],G/a[:,None]**2-1),axis=2)
        amplitudes=abs(np.fft.fft(errors,axis=1)/n)
        sums=amplitudes.sum(axis=1)
        for j in range(3):
            r=int(np.argmax(sums[:,j]))
            if peaks[j] is None or sums[r,j]>peaks[j]["l1"]:
                spectrum=amplitudes[r,:,j]
                k=int(spectrum.argmax())
                peaks[j]=dict(component=("E-1","F/a","G/a^2-1")[j],l1=float(sums[r,j]),s=float(s[r]),
                              grid_index=i+r,dominant_signed_frequency=k if k<=n//2 else k-n,
                              dominant_abs=float(spectrum[k]),fft_angle="psi",physical_chart="original material theta derivatives")
    for peak in peaks:
        peak["velocity_split"]=split_velocity(flow,pp,peak["s"],obj.q,(B,B1,B2))
    return dict(radial_nodes=len(grid),angles=n,components=peaks,metric=max(z["l1"] for z in peaks))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case",choices=("accepted24","lifted48"))
    for name in ("archive","work","port48","port64","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--peaks",type=Path,help="Study angular cutoffs at three existing actual peaks")
    args=parser.parse_args()
    inputs=args.archive/"accepted"
    if args.case=="accepted24":
        directory=inputs
        rec=read(inputs/"run.json")
        src=inputs/"physical.npz"
        if digest(src)!=rec["physical_sha256"]:
            raise ValueError("Different original quintic")
        obj=model(rec,inputs,inputs/"core.json",args.work,inputs/"m24-linear-port.json")
        with np.load(src,allow_pickle=False) as z:
            p=z["p"]
            pp=PPoly.construct_fast(z["c"],z["x"],axis=1,extrapolate=False)
        detail={"physical_sha256":digest(src)}
    else:
        directory=args.archive/"stage-returns/gauge-011-M48-G0.0076696715"
        rec=read(directory/"run.json")
        obj,p,pp,detail=reverse_lift(args,rec,inputs,directory)
    report=dict(case=args.case,source_run=digest(directory/"run.json"),source_G=rec["core_settings"]["gauge_design"],
                original_finite_metric=rec["prefix_audit"]["metric_l1"],**detail)
    if args.peaks:
        base=read(args.peaks)
        if base["case"]!=args.case or base["source_run"]!=report["source_run"]:
            raise ValueError("Different source for the measured peak locations")
        install_value_projection(obj,p)
        flow=obj.flow(p[0])
        basis=flow.basis(16*(3*len(p)+1))
        report["measured_peaks"]=[dict(component=v["component"],s=v["s"],
                 velocity_split=split_velocity(flow,pp,v["s"],obj.q,basis)) for v in base["components"]]
    else:
        report.update(components(obj,p,pp))
        report["difference_from_original_metric"]=report["metric"]-report["original_finite_metric"]
    args.out.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(report,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
