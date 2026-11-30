"""Locate the physical metric defect and measure omitted Frenet modes under exact material recharting."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

import broad_protected as broad
from broad_transport import read
from frozen_physical_gap import more_modes
from plateau_profile import PlateauTurns
from solve import model,setup,write
import turn_profile


def polar(F,angle):
    c=(F[...,0]+1j*F[...,1])*np.exp(-1j*angle)
    return np.stack((c.real,c.imag,F[...,2]),axis=-1)

def coeff(F):
    v=np.asarray(F,np.complex128)
    if np.max(abs(v.imag))>2e-12:raise ValueError("Physical Fourier field has a nonreal component")
    q=abs(np.fft.rfft(v.real,axis=0))/len(F);q[1:-1]*=2
    return q

def atom(vec):
    j=int(np.argmax(abs(vec)));return dict(index=j,value=float(vec[j]))

def main(a):
    a.out.mkdir(parents=True,exist_ok=True)
    row,x,y,p,sc,knots,poly=read(a.seed)
    lam=row["protection_homotopy"];mu=row["true_inlet_lift"];m=row["modes"]
    if mu!=1.:raise ValueError("The measured chart test requires the exact full core lift")
    broad.GROWTH=row["support_gap_lambda_derivative"];broad.TRANSITION=row.get("broad_outer_transition",.65)
    if "complement_core_anchor" in row:
        from broad_complement_basis import install
        install(row["complement_core_anchor"])
    class Actual(PlateauTurns):intermediate_angle=row["intermediate_cone_angle"]
    turn_profile.Turns=Actual;_,cls=setup(a.source);port,_=more_modes(m)
    obj=model(cls,port,row["requested_q"],m,row["fixed"],row["reference_peak"],row["turn_caps"]);obj.pscale=sc.copy();obj._core_key=None
    broad.install(lam,mu,row["turn_caps"],fixed_gap=row.get("frozen_core_gap"))(obj)
    obj.initial(p);flow=obj.flow(p[0])
    N=1024;ang=2*np.pi*np.arange(N)/N;B,B1,B2=flow.basis(N);Br=flow.basis(2*N)[0]
    tset=[.1,.4,.7,1.,1.25,1.5,1.8,2.1,2.45,2.8,3.2,3.6]
    psi=2*np.pi*np.arange(2*N)/(2*N);e0=float(flow.geo([0.],N)["e"][0]);lifts={}
    def plane(theta):return np.stack((np.cos(theta),np.sin(theta),np.zeros_like(theta)),axis=-1)
    for k in tset:
        u=psi-k*e0*np.sin(2*psi)/2;Z=obj._core.evaluate(u)["F"]-plane(u)
        proj=flow.project(Z[None,:,:],Br)[:,0].astype(float)
        lifts[k]=Z[::2]-flow.values(proj[:,None],B)[0]
    ss=np.unique(np.r_[np.linspace(0,flow.end,225),flow.actual_turns.breaks,knots,.5*(knots[:-1]+knots[1:]),1.498340432919787])
    details=[];chart=np.empty((len(ss),len(tset),3));err=np.empty((len(ss),3));spectrum=np.empty((len(ss),N//2+1,6))
    eIdentity=0.;fftIdentity=0.
    for l in range(0,len(ss),8):
        s=ss[l:l+8];Y=poly(s);Yp=poly(s,1);fr=flow.frame(s,obj.q*Y,B1,B2)
        geo=fr["geo"];Y_s=geo["s1"]+obj.q*flow.values(Yp,B);Y_s[:,:,2]+=np.mean(fr["V"][:,:,2],axis=1)[:,None]
        Fs=Y_s-geo["v"][:,:,None]*fr["d"];Fu=fr["d"]/geo["rho"][:,:,None]
        radii,ap,_=flow.profile(s);sh=np.clip((s-.5*flow.prefix_end)/(.4*flow.prefix_end),0.,1.)
        chi=1-sh**3*(10-15*sh+6*sh*sh);cp=-30*sh**2*(1-sh)**2/(.4*flow.prefix_end)
        hp=ap*chi+radii*cp
        actual=np.stack(((Fs*Fs).sum(axis=2)-1,(Fs*Fu).sum(axis=2)/radii[:,None],
                         (Fu*Fu).sum(axis=2)/radii[:,None]**2-1),axis=-1)
        for j,s0 in enumerate(s):
            h=l+j;r=radii[j];v=ap[j];e=float(geo["e"][j])
            true_m=coeff(actual[j]);err[h]=true_m.sum(axis=0);spectrum[h,:,:3]=true_m
            old_vel=polar(fr["V"][j]-geo["s1"][j],ang);spectrum[h,:,3:]=coeff(old_vel)
            exact=np.concatenate((fr["Vnormal"][j],Fu[j]),axis=1)
            spline=CubicSpline(np.r_[ang,2*np.pi],np.vstack([exact,exact[0]]),axis=0,bc_type="periodic")
            ts0=geo["v"][j]*geo["rho"][j]
            for i,k in enumerate(tset):
                u=ang-k*e*np.sin(2*ang)/2;us=k*ts0;old=ang.copy()
                for _ in range(9):old-=(old-e*np.sin(2*old)/2-u)/(1-e*np.cos(2*old))
                if abs(old-e*np.sin(2*old)/2-u).max()>2e-13:raise ValueError("Actual material chart failed inversion")
                phys=spline(old);vel=phys[:,:3]+us[:,None]*phys[:,3:]
                z=(v+1j*r*us)*np.exp(1j*u)
                ref=np.stack((z.real,z.imag,np.zeros_like(z)),axis=1)+hp[j]*lifts[k]
                if k==1.:
                    eIdentity=max(eIdentity,float(abs(ref-geo["s1"][j]).max()))
                    fftIdentity=max(fftIdentity,float(abs(vel-fr["V"][j]).max()))
                spec=coeff(polar(vel-ref,ang));chart[h,i]=spec[2*m+1:].sum(axis=0)
            if h%50==0:details.append([float(s0),err[h].tolist()])
    if max(eIdentity,fftIdentity)>2e-9:raise ValueError("Recharted full reference did not reproduce its actual source: "+repr((eIdentity,fftIdentity)))
    # Each real Fourier harmonic is listed by its full physical-coordinate psi index.
    loc=[];raw=[]
    for b in range(3):
        si=int(err[:,b].argmax());z=spectrum[si,:,b];order=np.argsort(z)[-9:][::-1]
        loc.append(dict(s=float(ss[si]),component=("E","F","G")[b],l1=float(err[si,b]),
                        dominant=[[int(q),float(z[q])] for q in order]))
    for i,k in enumerate(tset):
        mx=chart[:,i,:].max(axis=1);j=int(mx.argmax())
        raw.append(dict(warp_ratio=k,warp_reference=float(row["requested_q"]*k),s=float(ss[j]),
                        worst_omitted_velocity=float(mx[j]),components=chart[j,i].tolist()))
    pmax=int(np.unravel_index(err.argmax(),err.shape)[0]);near=int(np.argmin(abs(ss-1.498340432919787)))
    def band(j):
        v=spectrum[j,:,3:];scores=v.max(axis=1);ix=np.argsort(scores[2*m+1:])[-10:][::-1]+2*m+1
        return dict(s=float(ss[j]),high=[[int(t),v[t].tolist()] for t in ix],metric=err[j].tolist())
    result=dict(source=row["raw_sha256"],modes=m,lambda_core=lam,N=N,radial_sites=len(ss),
        reference_identity=eIdentity,velocity_identity=fftIdentity,material_gap=row["axis_support_gap"],
        metric_sources=loc,velocity_at_metric_peak=band(pmax),previous_span292=band(near),computational_warps=raw,
        scope="Sampled full velocity and exact material chain rule on the unchanged source shape; a new chart needs a real BVP.")
    write(a.out/"fourier-sources.json",result)
    np.savez_compressed(a.out/"spectrum.npz",s=ss,metric=err,spectral=spectrum,warp=tset,high_velocity=chart)
    print(json.dumps({"frenet_spectral_sources":result}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    main(p.parse_args())
