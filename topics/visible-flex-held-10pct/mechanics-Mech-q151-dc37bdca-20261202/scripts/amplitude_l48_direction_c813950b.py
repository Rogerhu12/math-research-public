"""Read the two saved H150/.6 zero-harmonic fields and their directional position fits."""
import argparse
import hashlib
import io
import json
import time
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_free_spline import FreeShell, _basis, _coordinates, _sample
from amplitude_l48_zero_pilot_c813950b import NAMES, controls, source_view
from koiter import contraction, eig_generalized, forms, quadratic, vector
from q151_geometry import Q151Geometry


ZIP_SHA = "1a03daf4f1ea7ef16d7045da2db2ad96a6d7ba9228967d15960e0871461f4fe1"
FIELD_SHA = "ba21b59412de4077ad2a9f282625347316578a2225bec5278262a0b24e30ec50"
TRANSFER_SHA = "4f32861866e1c3d73aa8e29c567d7fb354c38c27cbd0f2a36fe6fc86c8b3036e"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read_inputs(artifact):
    if sha(artifact.read_bytes()) != ZIP_SHA:
        raise ValueError("incorrect terminal L48 artifact")
    with zipfile.ZipFile(artifact) as z:
        p=json.loads(z.read("output/pilot.json"))
        tr=json.loads(z.read("output/transfer.json"))
        inputs=[]
        for info,expected in ((p["G4"]["state"],FIELD_SHA),(tr["initial_state"],TRANSFER_SHA)):
            b=z.read("states/"+info["file"])
            if info["sha256"]!=expected or sha(b)!=expected:
                raise ValueError("coefficient checksum mismatch")
            x=np.load(io.BytesIO(b),allow_pickle=False)
            if x.shape!=(9070,) or x.dtype!=np.float64 or not np.isfinite(x).all():
                raise ValueError("invalid original coefficient")
            inputs.append(x)
        b=z.read("work/axis-witnesses/native_axes.npz")
        archive=json.loads(z.read("work/axis-witnesses/native_axes.json"))
        if sha(b)!=archive["npz_sha256"]:
            raise ValueError("native axis archive checksum mismatch")
        with np.load(io.BytesIO(b),allow_pickle=False) as zaxes:
            axes=dict(zaxes)
    md=p["G4"]["positive_grid"]["native_quadrature"]
    if archive["native_quadrature"]!=md:
        raise ValueError("archived axes and G4 field have different grids")
    for group,prefix in (("positive_axis_sha256",""),("peak_axis_sha256","peak_")):
        for key,digest in md[group].items():
            if sha(np.asarray(axes[prefix+key],dtype="<f8",order="C").tobytes())!=digest:
                raise ValueError("individual archived axis differs")
    ine=p["G4"]["inertia"]
    if not (ine["positive"]==9062 and ine["negative"]==ine["near_zero"]==0 and ine["full_inertia_checked"]):
        raise ValueError("the fine field must have the full positive native tangent")
    return p,tr,inputs,axes


def build_views(geometry,mesh,inputs):
    base=SimpleNamespace(n_extra=28,geometry=geometry,length=150./geometry.height,
                         family_order=24,frame="polar_caps",gauge_n_angle=1024,control_n_angle=1024)
    fields={}
    def view(n,m):
        return source_view(base,dict(mesh,n_meridian=n,n_angular=m),3*((n-1)*m+6)+28)
    fine=view(48,64)
    fields["L48x64"]=(fine,inputs[0])
    fields["transferred_L24x32"]=(fine,inputs[1])
    for name,n,m in (("fit_L48x32",48,32),("fit_L24x64",24,64)):
        dst=view(n,m)
        coeff=FreeShell.transfer(dst,fine,inputs[0])
        rows=np.vstack((dst.G,dst.A))
        target=np.r_[np.zeros(6),-dst.q0]
        coeff+=rows.T@np.linalg.solve(rows@rows.T,target-rows@coeff)
        fields[name]=(dst,coeff)
    observations={}
    for name,(v,x) in fields.items():
        obs=controls(v,x)
        if max(map(abs,obs["rigid_gauge_mm"]+obs["q_xy_mm"]))>1e-8:
            raise ValueError("projected physical controls differ")
        frame=FreeShell.polar_frame_record(v,x)
        if not frame["frame_proper"] or frame["rigid_orbit_rank"]!=6:
            raise ValueError("invalid projected body frame")
        observations[name]=dict(controls=obs,proper=True)
    return fields,observations


def get_current(v,x,mats,nat,extras):
    # The normalized enrichment columns are dimensionless. Cartesian local
    # spline coefficients and the last three infinitesimal rotations are in mm.
    current=nat.copy()
    for j,b in enumerate(mats):
        current[:,:,j]+=(b@x[:-28]).reshape(nat.shape[:2]+(3,))
        current[:,:,j]+=extras[:,:,j]@x[-28:-3]
        current[:,:,j]+=np.cross(x[-3:],nat[:,:,j]/v.length)
    return current


def run(artifact,cache,out):
    start=time.monotonic()
    p,tr,inputs,axes=read_inputs(artifact)
    for f,hs in p["provenance"]["input_sha256"].items():
        if sha((cache/f).read_bytes())!=hs:
            raise ValueError("physical source differs")
    geom=Q151Geometry.from_cache(cache)
    fields,observations=build_views(geom,p["mesh"],inputs)
    names=list(fields)
    bins=np.zeros((4,48,2));az=np.zeros((4,16,2));area=np.zeros(48)
    jet=np.zeros((4,6))
    peaks={};h=.6;nu=.38;cm=1300*h/(2*(1-nu**2)*1000);cb=1300*h**3/(24*(1-nu**2)*1000)
    u=axes["u"];wu=axes["wu"];ang=np.minimum(15,(u*16/(2*np.pi)).astype(int))
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qq=axes[chart+"_q"];ww=axes[chart+"_wq"]
            for lo in range(0,len(qq),8):
                q=qq[lo:lo+8]
                t,tq,tqq=_coordinates(chart,side,q)
                nat,extra=_sample(geom,side,chart,q,u,24)
                nat*=fields[names[0]][0].length
                a0,b0,jac,_=forms(nat.transpose(2,0,1,3),orientation=1.)
                W=np.outer(ww[lo:lo+len(q)],wu)*jac
                K=contraction(a0,nu)
                rb=np.minimum(47,(48*abs(t)).astype(int))
                np.add.at(area,rb,W.sum(axis=1))
                bases={};reference=None
                for k,name in enumerate(names):
                    v,x=fields[name]
                    nm=(v.n_meridian,v.n_angular)
                    if nm not in bases:
                        bases[nm]=_basis(t,tq,tqq,u,*nm)
                    current=get_current(v,x,bases[nm],nat,extra)
                    if reference is None:
                        reference=current
                    change=current-reference
                    jet[k]+=np.einsum("qu,qujc,qujc->j",W,change,change)
                    a,b,jc,_=forms(current.transpose(2,0,1,3),orientation=1.)
                    if (jc/jac).min()<.5:
                        raise ValueError("nearly singular directional projection")
                    strain=(a-a0)/2
                    density=np.stack((cm*W*quadratic(vector(strain),K),cb*W*quadratic(vector(b-b0),K)),axis=-1)
                    np.add.at(bins[k],rb,density.sum(axis=1))
                    np.add.at(az[k],ang,density.sum(axis=0))
                    if k==0:
                        eps=eig_generalized(strain,a0)
                        ix=np.unravel_index(np.argmax(abs(eps)),eps.shape)
                        if abs(eps[ix])*100>peaks.get("peak_pct",-1):
                            peaks=dict(peak_pct=float(abs(eps[ix])*100),principal_pct=(100*eps[ix[:2]]).tolist(),
                                chart=chart,side=side,t=float(t[ix[0]]),q=float(q[ix[0]]),u_deg=float(np.rad2deg(u[ix[1]])))
            print("integrated",side,chart,round(time.monotonic()-start,1),flush=True)
    total=bins.sum(axis=1)
    validate=(p["G4"]["positive_grid"],tr["constraint_corrected"]["energy_J"])
    for row,original in zip(total[:2],validate):
        if max(abs(row[i]-original[key]) for i,key in enumerate(("Um_J","Ub_J")))>1e-10:
            raise ArithmeticError("original saved membrane or bending energy does not replay")
    records={}
    for i,name in enumerate(names):
        records[name]=dict(observations[name],Um_J=float(total[i,0]),Ub_J=float(total[i,1]),U_J=float(total[i].sum()),
                           excess_over_stationary_J=float((total[i]-total[0]).sum()),rms_six_jets=np.sqrt(jet[i]/area.sum()).tolist())
    def by_axis(energy,step):
        delta=energy[0]-energy[1]
        return [dict(interval=[j*step,(j+1)*step],delta_Um_J=fm,delta_Ub_J=fb,delta_U_J=fm+fb)
                for j,(fm,fb) in enumerate(delta.tolist())]
    data=dict(kind="position-fit directional representation diagnostic; mixed spaces not re-equilibrated",
              run=46973500651,source_commit=p["provenance"]["source_commit"],source_zip_sha256=ZIP_SHA,
              stationary_state_sha256=FIELD_SHA,transferred_state_sha256=TRANSFER_SHA,
              integration_sha256=p["G4"]["positive_grid"]["native_quadrature_identity"],
              script_sha256=sha(Path(__file__).read_bytes()),source_input_hashes=p["provenance"]["input_sha256"],
              material_area_mm2=float(area.sum()),fields=records,jet_order=list(NAMES),
              fine_positive_grid_membrane_peak=peaks,radial_abs_t=by_axis(bins,1./48),azimuth_deg=by_axis(az,22.5),
              elapsed_s=time.monotonic()-start)
    out.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("artifact","cache","out"):
        ap.add_argument("--"+k,required=True,type=Path)
    run(**vars(ap.parse_args()))
