"""Develop the complete threefold cap from the actual nonlinear annulus and the finite native microtail."""
import argparse
import gzip
import json
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import BPoly

from regular_cap_darboux import digest,write
from threefold_micro_annulus import Annulus,R,W

def readz(f):
    return json.loads(gzip.decompress(f.read_bytes()))

def one(base,name):
    f,=base.rglob(name)
    return f

def spectral(x,order):
    m=1j*np.fft.fftfreq(x.shape[1])*x.shape[1]
    a=np.fft.ifft(np.fft.fft(x,axis=1)*m**order,axis=1)
    return a if np.iscomplexobj(x) else a.real

def integ(f,r):
    if np.iscomplexobj(f):return integ(f.real,r)+1j*integ(f.imag,r)
    y=np.asarray(f);oned=y.ndim==1
    if oned:y=y[:,None]
    h=np.diff(r)[:,None];m=np.diff(y,axis=0)/h;d=np.zeros_like(y)
    d[0]=m[0];d[-1]=m[-1]
    left,right=m[:-1],m[1:];ok=(np.sign(left)==np.sign(right))&(left!=0)&(right!=0)
    a=(2*h[1:]+h[:-1])/(3*(h[1:]+h[:-1]));b=1-a
    with np.errstate(over="ignore",divide="ignore",invalid="ignore"):
        d[1:-1]=np.where(ok,1/(a/left+b/right),0.)
    increments=h*(y[:-1]+y[1:])/2+(h*h/12)*(d[:-1]-d[1:])
    I=np.vstack([np.zeros_like(y[:1]),np.cumsum(increments,axis=0)])
    return I[:,0] if oned else I

def scalar_fields(src):
    af=one(src.annulus,"annulus-2.npz");dfile=one(src.design,"microtail-linear-design.json")
    d=json.loads(dfile.read_text());state=one(src.disk,"state.npz");ann=json.loads((af.parent/"annulus-return.json").read_text())
    assert digest(af)==ann["stages"][-1]["field_sha256"] and digest(dfile)==ann["connector_sha256"]
    assert digest(state)==d["actual_regular_field"]
    with np.load(af) as v:
        t=v["t"].copy();y=v["states"].copy();H=v["outer_H"].copy()
    M=len(H);A=Annulus(d,state,H,angles=768);r,w,ratio=A.background(t)
    ddy=np.column_stack([A.rhs(t[k:k+64],y[:,k:k+64]) for k in range(0,len(t),64)])
    def jets(r,w,a,y,f):
        return np.stack([r[:,None]*w[:,None]*y[:M].T,w[:,None]*y[M+1:].T,
                         (w/r)[:,None]*(f[M+1:]+a*y[M+1:]).T],axis=1),np.stack([w*y[M],(w/r)*(f[M]+a*y[M])],axis=1)
    outer,mean=jets(r,w,ratio,y,ddy)
    raw=readz(src.raw);geo=readz(src.background)
    raw_manifest=json.loads((src.raw.parent/"all-raw-layers.json").read_bytes())
    if not (raw_manifest["full_file_sha"]==digest(src.raw) and raw_manifest["source_packet"]==geo["source_packet"]
            and raw_manifest["source_connector"]==digest(dfile)):
        raise ValueError("Different complete physical raw trajectory or fixed material background")
    r_native=np.array([v["r"] for v in raw[::-1]])
    native=np.asarray([[v["H"],v["Hr"],v["Hrr"]] for v in raw[::-1]])
    m_native=np.asarray([[v["meanR"],v["meanRR"]] for v in raw[::-1]])
    assert len(raw)==144*geo["raw_depth"]+1 and abs(r_native[-1]/r[0]-1)<2e-13
    if np.max(abs(native[-1,0]-outer[0,0]))>1e-31:
        raise ValueError("Different actual annular and microscopic height requests")
    seam=np.max(abs(native[-1]-outer[0]),axis=1).tolist()
    r_native[-1]=r[0];native[-1]=outer[0];m_native[-1]=mean[0]
    lo=geo["contraction_inner_r"];cuff=geo["cuff"]
    assert 0<cuff<lo<r_native[0]
    grid=np.r_[0.,lo,r_native,r[1:]]
    if np.any(np.diff(grid)<=0):raise ValueError("Repeated radius in accepted physical scalar trajectory")
    h=np.concatenate([np.zeros((2,3,M)),native,outer[1:]]);mm=np.concatenate([np.zeros((2,2)),m_native,mean[1:]])
    coeff=BPoly.from_derivatives(grid,h);means=BPoly.from_derivatives(grid,mm)
    return SimpleNamespace(ann=A,annmesh=r,innermesh=r_native,scalar=coeff,mean=means,geo=geo,
                          af=digest(af),connector=digest(dfile),source_H=H,seam=seam,lo=lo,cuff=cuff)

def develop(c,angles,res,out,*,capture=None):
    data=np.asarray(c.geo["rows"]);z=data[np.argsort(data[:,0],kind="stable")]
    _,idx=np.unique(z[:,0],return_index=True);z=z[idx]
    ri=c.ann.ri;wmask=(z[:,0]<ri)&(z[:,0]>c.cuff)
    # Smooth tail segment endpoints and the accepted stage boundaries are geometrically identical.
    # Use the true material stream directly at these radii for the metric check.
    native=z[wmask];native=native[::max(1,4//res)]
    native=np.vstack([np.array([0.,0.,0.,-1]),np.array([c.cuff,0.,0.,-1]),native])
    collar=np.linspace(R-R/16,R,33)
    outer=np.unique(np.r_[ri,c.annmesh,np.geomspace(ri,R,650*res),np.linspace(ri,R,450*res),collar,R])
    t=np.log(outer/ri);_,w,ratio=c.ann.background(t)
    rad=np.r_[native[:,0],outer];w=np.r_[native[:,1],w];wp=np.r_[native[:,2],w[len(native):]*ratio/outer]
    if np.any(np.diff(rad)<=0):raise ValueError("Cartesian integration radii are not ordered")
    zmean=integ(w+c.mean(rad),rad)
    th=np.arange(angles)*2*np.pi/angles;ms=3*np.arange(1,len(c.source_H)+1)
    H,Hr,Hrr=(c.scalar(rad,k) for k in range(3))
    mp=c.mean(rad);mpp=c.mean(rad,1);save=np.unique(np.r_[0,np.searchsorted(rad,c.cuff),np.searchsorted(rad,c.lo),
      np.linspace(2,len(native)-1,140*res,dtype=int),np.searchsorted(rad,np.linspace(ri,R,200*res)),len(rad)-1]);save=save[(save>=0)&(save<len(rad))]
    all_m=ms[:,None];co=np.cos(all_m*th);dt=-all_m*np.sin(all_m*th);dtt=-all_m**2*co
    coeff_mean=c.mean(rad);mpp=c.mean(rad,1);Xsave=np.empty((len(save),angles,3))
    max_metric=max_curvature=0.;min_proj=1.;worst=None;rim=None
    collar_idx=np.searchsorted(rad,collar)
    if not np.array_equal(rad[collar_idx],collar):raise ValueError("Missing a shared material collar radius")
    collar_jets=np.empty((3,len(collar),angles,3))
    with TemporaryDirectory() as tmp:
        matrices=np.memmap(Path(tmp)/"radial-arrays",mode="w+",dtype=np.complex128,shape=(3,len(rad),angles))
        for k in range(0,angles,24):
            sl=slice(k,k+24);c0=co[:,sl];d0=dt[:,sl]
            p=coeff_mean[:,None]+Hr@c0;fr=w[:,None]+p;frr=wp[:,None]+mpp[:,None]+Hrr@c0
            P=(H@d0)/np.where(rad==0,1.,rad)[:,None]
            E=1+w[:,None]**2;g=-(2*w[:,None]*p+p*p);speed=np.sqrt(1+g)
            D=1-P*P-fr*fr/E
            if min(D.min(),speed.min())<=0:raise ValueError("Horizontal development lost its physical positive metric")
            cov=frr-w[:,None]*wp[:,None]*fr/E
            phir=-P*np.sqrt(E)*cov/(speed**2*np.sqrt(D));phi=integ(phir,rad)
            e=np.exp(1j*phi);v=(g/(speed+1))*e+np.expm1(1j*phi)
            drspeed=(w[:,None]*wp[:,None]-fr*frr)/speed
            matrices[0,:,sl]=integ(v,rad);matrices[1,:,sl]=v;matrices[2,:,sl]=(drspeed+1j*speed*phir)*e
        if capture is not None:return capture(rad,matrices)
        phase=np.exp(1j*th)
        stack=lambda u,v:np.stack([u.real,u.imag,v],axis=-1)
        dot=lambda a,b:np.einsum("ijk,ijk->ij",a,b)
        for k in range(0,len(rad),64):
            sl=slice(k,min(k+64,len(rad)));r=rad[sl,None];rr=np.where(r==0,1.,r)
            C,Cr,Crr=matrices[:,sl];ct=spectral(C,1);ctt=spectral(C,2);crt=spectral(Cr,1)
            xy=(r+C)*phase;ur=(1+Cr)*phase;ut=(1j*(r+C)+ct)*phase
            z=zmean[sl,None]+H[sl]@co;zr=w[sl,None]+coeff_mean[sl,None]+Hr[sl]@co
            zrr=wp[sl,None]+mpp[sl,None]+Hrr[sl]@co
            zt=H[sl]@dt;zrt=Hr[sl]@dt;ztt=H[sl]@dtt
            X=stack(xy,z);Xr=stack(ur,zr);Xt=stack(ut,zt)
            Xrr=stack(Crr*phase,zrr);Xrt=stack((1j*(1+Cr)+crt)*phase,zrt)
            Xtt=stack((-(r+C)+2j*ct+ctt)*phase,ztt)
            v=Xt/rr[:,:,None];n=np.cross(Xr,v)
            if k==0:n[0]=[0,0,1]
            n/=np.linalg.norm(n,axis=2)[:,:,None]
            g11=dot(Xr,Xr);g12=dot(Xr,v);g22=dot(v,v);E=1+w[sl,None]**2
            e1=g11/E-1;e2=g22-1;ef=g12/np.sqrt(E);err=(abs(e1+e2)+np.hypot(e1-e2,2*ef))/2
            Brr=dot(n,Xrr);Brt=dot(n,stack(phase*(1j*Cr+crt-(1j*C+ct)/rr)/rr,(zrt-zt/rr)/rr))
            Btt=dot(n,stack(phase*(-C+2j*ct+ctt+r*Cr)/rr**2,(ztt+r*zr)/rr**2))
            valid=slice(1,None) if k==0 else slice(None)
            g11,g22,g12,Brr,Brt,Btt=[u[valid] for u in [g11,g22,g12,Brr,Brt,Btt]]
            det=g11*g22-g12*g12;tr=(Brr*g22+Btt*g11-2*Brt*g12)/det;kg=(Brr*Btt-Brt*Brt)/det
            K=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2
            max_metric=max(max_metric,float(np.max(err[valid])))
            min_proj=min(min_proj,float(np.min((ur.conj()*ut).imag[valid]/rr[valid])))
            if K.max()>max_curvature:
                nr,ia=np.unravel_index(np.argmax(K),K.shape);max_curvature=float(K[nr,ia]);worst=[float(r[valid][nr,0]),float(th[ia])]
            selected=np.flatnonzero((save>=k)&(save<sl.stop));Xsave[selected]=X[save[selected]-k]
            ci=np.flatnonzero((collar_idx>=k)&(collar_idx<sl.stop))
            for j,jet in enumerate((X,Xr,Xrr)):
                collar_jets[j,ci]=jet[collar_idx[ci]-k]
            if sl.stop==len(rad):rim=dict(X=X[-1],Xr=Xr[-1],Xt=Xt[-1],Xrr=Xrr[-1],Xrt=Xrt[-1],Xtt=Xtt[-1])
        del matrices
    f=out/f"complete-disk-{angles}.npz";wedge=angles//3
    np.savez_compressed(f,r=rad[save],theta=th[:wedge],X=Xsave[:,:wedge],rotational_copies=3)
    if f.stat().st_size>=5_000_000:raise ValueError("Threefold disk mesh exceeds size limit")
    rf=out/f"actual-rim-{angles}.npz";np.savez_compressed(rf,theta=th,**rim)
    cf=out/f"outer-collar-jets-{angles}.npz"
    if any(not np.array_equal(collar_jets[j,-1],rim[key]) for j,key in enumerate(("X","Xr","Xrr"))):
        raise ValueError("Collar and rim came from different radial developments")
    coeff=np.fft.rfft(collar_jets,axis=2)/angles
    rebuilt=np.fft.irfft(coeff*angles,n=angles,axis=2)
    np.savez_compressed(cf,r=collar,theta=th,cartesian_jets=collar_jets,coefficients=coeff,
        radial_derivative_orders=[0,1,2],annulus_field_sha256=c.af,connector_sha256=c.connector,
        rim_sha256=digest(rf),metric_radius=R,frequency_convention="numpy.rfft(theta)/N; real Nyquist, common physical radii",
        radial_definition="Quintic Hermite on physical radius between adjacent common 0th,1st,2nd jets")
    if cf.stat().st_size>=5_000_000:raise ValueError("Outer collar archive exceeds size limit")
    return dict(angles=angles,radial_integration=len(rad),outer_collar_sha256=digest(cf),
                collar_angular_reconstruction=np.max(abs(rebuilt-collar_jets),axis=(1,2,3)).tolist(),actual_exported_rings=len(save),all_positive_radius_angle_samples=(len(rad)-1)*angles,
                actual_metric=max_metric,actual_principal=max_curvature,curvature_location=worst,horizontal_projection=min_proj,
                field_sha=digest(f),rim_sha=digest(rf),terminal_perturbative_seam=c.seam,
                fixed_rotational_subdisk_radius=c.lo,physical_flat_cuff_radius=c.cuff)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("annulus","disk","design","raw","background","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);model=scalar_fields(a);rows=[]
    for n,rad in ((384,1),(768,2)):
        value=develop(model,n,rad,a.out);rows.append(value);print(json.dumps(value),flush=True)
        write(a.out/"response.json",dict(annulus=model.af,connector=model.connector,native_raw=digest(a.raw),rows=rows,
           definition="Shared Cartesian polar radial development from a single C2 scalar height. Perturbative height is exactly zero below the specified terminal connector; its residual is part of this finite approximation."))
if __name__=="__main__":main()
