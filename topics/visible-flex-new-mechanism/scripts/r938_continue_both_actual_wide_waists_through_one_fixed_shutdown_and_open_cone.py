"""Continue the two actually returned wide waists from the same physical ring.

Before A=(91/100)T the original material and its stored solutions are
unchanged. On a fixed new collar d=1/128 use p''=p''(A)(1-S5)^2; p and p'
are its two matched integrals. After the collar evolve an open interval of
length 1/64 with p'' identically zero. This selects a different metric beyond
A. Each refinement has its own original physical F,H,J, Cartesian frame,
position and common center. No old circle is reintegrated. The copied prefix
and appended circles permit a posterior signed development from the original
waist. At the first true flat circle also read a separate physical ruled map
with the entire stored angular boundary, and report all six seam discrepancies.
"""
import argparse
from collections import deque
import io
import json
from pathlib import Path
import time
import traceback
import zipfile
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import CubicSpline
import r938_develop_the_broadened_waist_with_one_physical_Codazzi_flux as solve

old=solve.old
bal=solve.bal
norm=bal.norm
dot=bal.dot
mul=solve.mul
D=old.old.derivative
D2=old.second_angular


class Shutdown:
    def __init__(self,parent):
        self.original=parent;self.T=parent.T;self.A=.91*self.T
        self.width=1/128;self.flat_length=1/64
        self.B=self.A+self.width;self.end=self.B+self.flat_length
        self.pA,self.vA,self.acc=parent.at(self.A)
        if not self.acc>0:raise ValueError("True positive starting meridian acceleration required")
        self.law=Polynomial([1,0,0,-10,15,-6])**2
        self.I=self.law.integ(lbnd=0);self.II=self.I.integ(lbnd=0)
        self.vB=self.vA+self.acc*self.width*self.I(1.)
        self.pB=self.pA+self.vA*self.width+self.acc*self.width**2*self.II(1.)
        if self.vB>=old.B:raise ValueError("The genuine circular-sector background requires p' below b")
        self.edges=np.r_[parent.edges[parent.edges<=.91],self.B/self.T,self.end/self.T]

    def velocity(self,x):
        x=np.asarray(x,float)
        v,vx=self.original.velocity(np.minimum(x,.91))
        s=x*self.T-self.A;q=(s>0)&(s<self.width)
        if np.any(q):
            r=s[q]/self.width
            v[q]=self.vA+self.acc*self.width*self.I(r)
            vx[q]=self.T*self.acc*self.law(r)
        v[s>=self.width]=self.vB;vx[s>=self.width]=0.
        return v,vx

    def at(self,t):
        if t<=self.A:return self.original.at(t)
        if t>=self.B:return self.pB+(t-self.B)*self.vB,self.vB,0.
        s=t-self.A;r=s/self.width
        return (self.pA+s*self.vA+self.acc*self.width**2*self.II(r),
                self.vA+self.acc*self.width*self.I(r),self.acc*self.law(r))


def physical_ruled(base,s,mer,reference):
    # x labels the circle where the new intrinsic meridian first becomes flat.
    # A non-unit straight direction makes the two position first jets at s=0
    # agree, even when the actual boundary Gram has a finite error.
    u=base["u"];k0=base["angular_X_six_jets"];X,Xt,Xu,Xtt,Xtu,Xuu=k0
    p0,v=mer.pB,mer.vB;p=p0+v*s
    normal=np.cross(Xt,Xu);area=norm(normal)
    if not np.all(np.isfinite(area)) or np.min(area)<=1e-10:
        return None,dict(ruled_chart=False,reason="Singular base ring tangent plane")
    normal/=area[:,None]
    bxx=dot(normal,Xuu);btx=dot(normal,Xtu)
    if np.min(bxx)<=1e-8 or v<=0:
        return None,dict(ruled_chart=False,minimum_initial_actual_angular_second_form=float(bxx.min()))
    V=-btx/bxx
    scale=np.hypot(1.,p0*V)
    d=(Xt+mul(V,Xu))/scale[:,None]
    h=p0*p0*V/scale
    # h=p0² V/sqrt(1+p0²V²), lambda is true ruling arclength on an
    # isometric input; the label map is exact for a flat rotational metric.
    rho0=np.sqrt((p0-h)*(p0+h));rho=np.sqrt((p-h)*(p+h))
    hp=D(h);hpp=D2(h)
    # These rational differences avoid loss at the seam.
    dr=(p-p0)*(p+p0)/(rho+rho0)
    L=dr/v;lt=p/rho;ltt=-v*h*h/rho**3
    invdiff=dr/(rho0*rho)
    # The atan2 expression equals arcsin(h/p0)-arcsin(h/p), including h=0.
    angle=np.arctan2(h*dr,h*h+rho*rho0)
    y=u+angle/v
    yx=1+invdiff*hp/v
    yxx=(invdiff*hpp+h*(1/rho0**3-1/rho**3)*hp*hp)/v
    yt=h/(p*rho);ytt=-v*h*(2*p*p-h*h)/(p*p*rho**3);ytx=p*hp/rho**3
    if np.min(yx)<=1e-8 or np.min(np.diff(np.r_[y,y[0]+2*np.pi]))<=0:
        return None,dict(ruled_chart=False,min_material_map_derivative=float(yx.min()))
    lx=h*invdiff*hp/v
    lxx=(h*invdiff*hpp+(p0*p0/rho0**3-p*p/rho**3)*hp*hp)/v
    ltx=p*h*hp/rho**3;dx=D(d);dxx=D2(d)
    # First and second derivatives of the same position field: Xu=pE and
    # its true angular derivative were saved by the actual angular map.
    Z=X+mul(L,d);Zx=Xu+mul(L,dx)+mul(lx,d)
    Zxx=Xuu+mul(L,dxx)+2*mul(lx,dx)+mul(lxx,d)
    Ztx=mul(lt,dx)+mul(ltx,d)
    Yu=Zx/yx[:,None]
    Yuu=(Zxx-mul(yxx,Yu))/(yx*yx)[:,None]
    Ytu=(Ztx-mul(ytx,Yu))/yx[:,None]-mul(yt,Yuu)
    Yt=mul(lt,d)-mul(yt,Yu)
    Ytt=mul(ltt,d)-2*mul(yt,Ytu)-mul(yt*yt,Yuu)-mul(ytt,Yu)
    jets=np.stack((Z,Yt,Yu,Ytt,Ytu,Yuu))
    def sample(z):
        return CubicSpline(np.r_[u,2*np.pi],np.concatenate((z,z[:1])),axis=0,bc_type="periodic")(y%(2*np.pi))
    # The independent spectral PDE positions live at the original uniform u.
    target=np.stack([sample(arr) for arr in reference["angular_X_six_jets"]])
    report=solve.read_jets(jets,p,y,sample(reference["T"]),sample(reference["N"]))
    report.update(ruled_chart=True,minimum_actual_initial_angular_form=float(bxx.min()),
                  min_material_map_derivative=float(yx.min()),ruling_speed_departure_from_one=float(np.max(abs(norm(d)-1))),
                  native_PDE_position_jet_differences=np.max(norm(jets-target),axis=1).tolist())
    return dict(u=y,x=u,jets=jets,y_x=yx,ruling_field=d,material_ruling_parameter=h),report


def as_member(data):
    buf=io.BytesIO();np.savez_compressed(buf,**data);return buf.getvalue()


def one(cfg,level,prior,source_file,out,row,save):
    meta=prior["checkpoint"]
    if bal.metadata(source_file)!=meta:raise ValueError("Wrong actual full-angle prefix")
    cut=cfg["cut_index"];name=f"ring-{cut:04d}.npz"
    with zipfile.ZipFile(source_file) as z:
        with np.load(io.BytesIO(z.read("ring-0000.npz")),allow_pickle=False) as first:ctrl=first["controls"].copy()
        with np.load(io.BytesIO(z.read(name)),allow_pickle=False) as a:seed={k:a[k] for k in a.files}
    sett=prior["settings"];n=sett["angular"];K=sett["cosine_cutoff"];order=sett["waist_order"]
    mer=Shutdown(old.NegativeMaterial(ctrl,order=order))
    if (float(seed["t"])!=mer.A or not np.array_equal(seed["waist_parameters"],[.31,.21,.15,.01])
            or np.max(abs(np.asarray(mer.at(mer.A))-seed["p"]))>1e-13):
        raise ValueError("Archived cut and the exactly retained part of the material differ")
    eq=solve.Potentials(n,K,order,mer)
    with solve.wide_waist(.15):dense=bal.CircleBackground(2*n,order+8,mer)
    y=seed["full_solver_state"].copy();p0=mer.at(mer.A)
    L,M,m,raw,Q,speed=eq.shape(y,p0);e,T,N,*_=eq.frame(y,p0)
    Z=eq.bg.position(mer.A,p0)[0]
    errors=[np.max(abs(Q-seed["Q"])),np.max(abs(L/p0[0]-seed["shape"][:,0])),
            np.max(abs(m-seed["shape"][:,1])),*(np.max(norm(a-seed[k])) for a,k in ((e,"e"),(T,"T"),(N,"N"))),
            np.max(norm(eq.bg.X0+Z+y[:,12:15]-seed["X"]))]
    if max(errors)>1e-10:raise ValueError(f"The actual input was not recovered: {errors}")
    dest=out/f"wide-retained-prefix-and-new-flat-collar-{level}.zip"
    if dest.exists():raise ValueError("Existing candidate output")
    row.update(archive_name=dest.name,old_unchanged_rings=cut+1,seed_identity_errors=list(map(float,errors)),
               old_ref=meta,rings=[dict(index=i,t=float(prior["rings"][i]["t"])) for i in range(cut+1)],new_rings=[],rejections=[],new_material=dict(A=mer.A,B=mer.B,end=mer.end,
                   width=mer.width,flat_length=mer.flat_length,at_cut=list(p0),at_flat_start=list(mer.at(mer.B)),
                   at_flat_end=list(mer.at(mer.end)),parent_controls=ctrl.tolist()))
    # Keep the exact member bytes of each originally returned physical circle.
    with zipfile.ZipFile(source_file) as zz,zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_STORED) as dd:
        for i in range(cut+1):
            nm=f"ring-{i:04d}.npz";dd.writestr(nm,zz.read(nm))
    save()
    nt=cfg["transition_panels"];nf=cfg["flat_panels"]
    ts=np.r_[np.linspace(mer.A,mer.B,nt+1),np.linspace(mer.B,mer.end,nf+1)[1:]]
    steps=0;calls=0;vpeak=0.;flat=None
    for i,(left,right) in enumerate(zip(ts[:-1],ts[1:],strict=True),1):
        t=left
        while t<right:
            vv=eq.shape(y,mer.at(t))[-1]
            blocks=max(1,int(np.ceil((right-t)*max(1.,vv)/(.8*8*cfg["cfl"]*eq.du))))
            length=(right-t)/blocks
            for attempt in range(9):
                dt=length/8
                if dt<cfg["minimum_step_fraction"]*mer.T or steps+8>cfg["maximum_new_steps"]:
                    raise ArithmeticError(f"Lost timestep on new material at t={t}, h={dt}, actual speed={vv}")
                uv=y.copy();hist=deque([uv[:,12:15].copy()],maxlen=9);vp=0.
                try:
                    for z in range(8):
                        tj=t+z*dt
                        qa,qb,qc=mer.at(tj),mer.at(tj+dt/2),mer.at(tj+dt)
                        calls+=1;k1,v1=eq.rhs(uv,qa,dt,cfg["cfl"])
                        calls+=1;k2,v2=eq.rhs(uv+dt*k1/2,qb,dt,cfg["cfl"])
                        calls+=1;k3,v3=eq.rhs(uv+dt*k2/2,qb,dt,cfg["cfl"])
                        calls+=1;k4,v4=eq.rhs(uv+dt*k3,qc,dt,cfg["cfl"])
                        uv+=dt*(k1+2*k2+2*k3+k4)/6;vp=max(vp,v1,v2,v3,v4)
                        hist.append(uv[:,12:15].copy())
                    vend=eq.shape(uv,mer.at(t+length))[-1]
                    if dt*vend>cfg["cfl"]*eq.du:raise old.SmallerStep("Vertex CFL exceeds limit")
                    break
                except old.SmallerStep as exc:
                    row["rejections"].append(dict(t=float(t),h=float(dt),stage_t=float(tj),reason=str(exc),stages=calls))
                    save();length/=2
            else:raise ArithmeticError("Unresolved physical block on the new material")
            y=uv;steps+=8;vpeak=max(vpeak,vp,vend)
            t=right if blocks==1 and attempt==0 else t+length
        fields,diag=solve.ring(eq,dense,float(right),y,hist,dt)
        fields.update(full_solver_state=y,material_override=np.array("fixed shutdown at ring 68 then open cone"),
                      original_T_peak=ctrl[:2],cut_width_flat=np.array([mer.A,mer.width,mer.flat_length]))
        diag.update(index=cut+i,accepted_new_steps=steps,new_stage_calls=calls,peak_new_speed=vpeak)
        if i==nt:flat={key:fields[key].copy() for key in ("u","angular_X_six_jets","T","N")}
        if flat is not None:
            try:
                ruled,rr=physical_ruled(flat,right-mer.B,mer,fields)
            except (ValueError,ArithmeticError) as exc:
                ruled,rr=None,dict(ruled_chart=False,error=repr(exc))
            diag["straight_ruling_physical_read"]=rr
            if ruled is not None:fields.update({"ruled_"+k:v for k,v in ruled.items()})
        with zipfile.ZipFile(dest,"a",compression=zipfile.ZIP_STORED) as zipout:
            zipout.writestr(f"ring-{cut+i:04d}.npz",as_member(fields))
        row["new_rings"].append(diag);row["rings"].append(dict(index=cut+i,t=float(right)))
        row.update(accepted_new_steps=steps,physical_RHS_evaluations=calls,largest_accepted_new_speed=vpeak)
        save()
        print("NEW_PHYSICAL_RING",level,i,json.dumps(dict(t=right,profile=fields["p"].tolist(),
              raw_integrated=diag["radial_positions"]["spectral1"],angular=diag["angular_position"],
              continuous_material_sampling=diag["denser_flux"],ruled=diag.get("straight_ruling_physical_read"),
              steps=steps,calls=calls),allow_nan=False),flush=True)
    row.update(returned_requested_new_flat_end=True,genuine_requested_outlet=True,status="completed new open flat interval")


def compare(out,records,cut):
    if len(records)!=2 or not all(r.get("archive_name") for r in records):return []
    rows=[]
    with zipfile.ZipFile(out/records[0]["archive_name"]) as z0,zipfile.ZipFile(out/records[1]["archive_name"]) as z1:
        for i in range(cut+1,min(len(r["rings"]) for r in records)):
            name=f"ring-{i:04d}.npz"
            with np.load(io.BytesIO(z0.read(name)),allow_pickle=False) as a,np.load(io.BytesIO(z1.read(name)),allow_pickle=False) as b:
                if a["t"]!=b["t"] or np.max(abs(a["u"]-b["u"][::2]))>2e-14:
                    raise ValueError("The two material refinements have different labels or stations")
                row=dict(index=i,t=float(a["t"]),fixed_profile_error=float(np.max(abs(a["p"]-b["p"]))))
                for field in ("radial_X_six_jets","angular_X_six_jets"):
                    row[field]=np.max(norm(a[field]-b[field][:,::2]),axis=1).tolist()
                for field in ("F","H","J","Q"):
                    row[field]=float(np.max(abs(a[field]-b[field][::2])))
                row["shape"]=float(np.max(norm(a["shape"]-b["shape"][::2])))
                if "ruled_jets" in a.files and "ruled_jets" in b.files:
                    # The ruled material map differs at finite precision. Read
                    # the finer position at the actual material labels of the
                    # coarser one, using the period lift, never the ruling index.
                    y=b["ruled_u"];Y=b["ruled_jets"]
                    yy=(a["ruled_u"]-y[0])%(2*np.pi)+y[0]
                    spline=CubicSpline(np.r_[y,y[0]+2*np.pi],np.concatenate((Y,Y[:,:1]),axis=1),axis=1,bc_type="periodic")
                    row["ruled_six_jets_on_shared_moving_material_labels"]=np.max(norm(a["ruled_jets"]-spline(yy)),axis=1).tolist()
                rows.append(row)
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):parser.add_argument("--"+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=bal.metadata(Path(__file__))["sha256"],levels=[],
             old_PDE_steps_repeated=0,original_prefix_material_retained=True,changed_metric_beyond_cut=True,
             identical_new_profile_for_both_levels=True,whole_prefix_and_tail_continuum_Gram_certified=False,
             global_reach_certified=False,closed_surface=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        parent=cfg["parents"][0];base=args.parents/"0";summary=base/"summary.json"
        if (bal.metadata(summary)!=dict(name="summary.json",bytes=parent["summary_bytes"],sha256=parent["summary_sha256"])
                or cfg["cut_index"]!=68 or cfg["product_width_flat"]!=[1/128,1/64] or cfg["external_waist"]!=[.31,.21,.15,.01]):
            raise ValueError("Wrong official parent or physical material design")
        prior=json.loads(summary.read_bytes())
        if (prior["source_sha256"]!=parent["source_sha256"] or len(prior["levels"])!=2
                or [r["genuine_requested_outlet"] for r in prior["levels"]]!=parent["complete"]
                or prior["external_waist"]!=cfg["external_waist"]):
            raise ValueError("The archived material comparison is different")
        doc["external_waist"]=prior["external_waist"];doc["intrinsic_controls"]=prior["intrinsic_controls"]
        for level,prev in enumerate(prior["levels"]):
            file=parent["files"][level]
            if prev["checkpoint"]!=file or len(prev["rings"])<=cfg["cut_index"]:
                raise ValueError("Incomplete actual input identity")
            row=dict(level=level,settings=prev["settings"],genuine_requested_outlet=False,
                     returned_requested_new_flat_end=False,status="entered stored physical cutoff")
            doc["levels"].append(row);save()
            try:
                one(cfg,level,prev,base/file["name"],out,row,save)
            except Exception as exc:
                row.update(status="partial development on the fixed new metric",error=repr(exc),traceback=traceback.format_exc())
                print("NEW_COLLAR_PARTIAL",level,row["error"],row["traceback"],flush=True)
            finally:
                name=row.get("archive_name")
                if name and (out/name).exists():row["checkpoint"]=bal.metadata(out/name)
                save()
        doc["new_circles_same_label_comparison"]=compare(out,doc["levels"],cfg["cut_index"]);save()
        if doc["new_circles_same_label_comparison"]:
            print("NEW_FIXED_FLAT_COMPARISON",json.dumps(doc["new_circles_same_label_comparison"][-1]),flush=True)
        if not all(r["genuine_requested_outlet"] for r in doc["levels"]):
            raise ArithmeticError("At least one new collar remains partial; each available circle was retained")
        doc["status"]="both continuations reached the end of the same new open flat interval";save()
    except Exception as exc:
        doc.update(status="incomplete fixed-new-metric comparison",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
