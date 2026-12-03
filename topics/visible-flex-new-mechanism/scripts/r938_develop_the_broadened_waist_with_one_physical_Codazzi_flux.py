"""Develop one broadened physical waist on the previously selected rotational metric.

The three even periodic potentials F,H,J vanish at the waist. With D the
same Fourier derivative at every occurrence, M=D F, L=k+D^2 H+J, m=M/p^2,
ell=L/p. The only nonlinear flux is Q=P[(M^2/p^2-p*p'')/L]. Evolve F_t=Q,
H_t=F/p^2, J_t=(p'/p)Q and use n=Q/p in Euclidean transport. Thus
M_t=D(p n), L_t=Dm+p'n hold as coefficient identities. Only Gauss needs
projection, and its actual unprojected residual is measured on two grids.
The true external width is .15 on BOTH refinements. Old narrow-waist
states supply only the two intrinsic material parameters.
"""
import argparse
from collections import deque
from contextlib import contextmanager
from fractions import Fraction
import io
import json
from pathlib import Path
import time
import traceback
import zipfile

import numpy as np
from scipy.signal import resample
import r938_balanced_negative_development_from_the_true_circular_sector_background as bal
import r938_recover_the_whole_negative_position_from_an_orthonormal_angular_frame as angular

old = bal.old
norm = bal.norm
dot = bal.dot
mul = angular.times


@contextmanager
def wide_waist(width):
    # The old constructor reads the physical width while constructing the
    # true, nontruncated mollifier and its first two derivatives. It copies
    # all results. The intrinsic NegativeMaterial reads B, never EPS.
    original = old.EPS
    try:
        if width != .15 or original != .04:
            raise ValueError("The external boundary selection differs")
        old.EPS = width
        yield
    finally:
        old.EPS = original


class Potentials:
    def __init__(self, size, cutoff, order, prof):
        self.size = size
        self.cutoff = cutoff
        self.prof = prof
        self.mode = np.arange(size//2+1)
        # The exact input is even and pi-periodic. An even cosine projection
        # removes roundoff in unused material parity without altering the law.
        self.keep = (self.mode <= cutoff) & (self.mode % 2 == 0)
        with wide_waist(.15):
            self.bg = bal.CircleBackground(size, order, prof)
        self.du = 2*np.pi/size

    def derivatives(self, state):
        cf = np.fft.rfft(state[:, :2], axis=0)
        cf = np.where(self.keep[:,None],cf.real,0.)
        return (np.fft.irfft(1j*self.mode*cf[:, 0], n=self.size),
                np.fft.irfft(-self.mode**2*cf[:, 1], n=self.size))

    def shape(self, state, pr):
        p, v, pp = pr
        if pp < -1e-10 or not np.isfinite(state).all():
            raise old.SmallerStep("Nonfinite state or wrong intrinsic curvature sign")
        M, Huu = self.derivatives(state)
        L = self.bg.k+Huu+state[:, 2]
        if np.min(L) <= 0:
            raise old.SmallerStep(f"Positive physical L chart lost, minimum {np.min(L)}")
        raw = (M*M/p**2-p*pp)/L
        coeff = np.fft.rfft(raw)
        Q = np.fft.irfft(np.where(self.keep, coeff.real, 0.), n=self.size)
        m = M/p**2
        speed = float(np.max((abs(m)+np.sqrt(max(0., pp/p)))/L))
        if not np.isfinite(speed) or not np.isfinite(Q).all():
            raise old.SmallerStep("Nonfinite physical flux or characteristic speed")
        return L, M, m, raw, Q, speed

    def frame(self, state, pr):
        p, v, pp = pr
        k = self.bg.k
        Ls = np.sqrt(k*k-v*v)
        ts = mul(Ls/k, self.bg.z)-mul(v/k, self.bg.N0)
        ns = mul(Ls/k, self.bg.N0)+mul(v/k, self.bg.z)
        return (self.bg.e0+state[:, 3:6], ts+state[:, 6:9],
                ns+state[:, 9:12], ts, ns, -pp/Ls)

    def rhs(self, state, pr, h, limit):
        p, v, pp = pr
        L, M, m, raw, Q, speed = self.shape(state, pr)
        if speed*h > limit*self.du:
            raise old.SmallerStep(f"Actual speed {speed}, CFL {speed*h/self.du}")
        e,T,N,ts,ns,nc = self.frame(state, pr)
        n = Q/p
        change = n-nc
        rhs = np.empty_like(state)
        rhs[:, 0] = Q
        rhs[:, 1] = state[:, 0]/p**2
        rhs[:, 2] = (v/p)*Q
        rhs[:, 3:6] = mul(m,N)
        rhs[:, 6:9] = mul(change,N)+mul(nc,state[:, 9:12])
        rhs[:, 9:12] = -mul(m,e)-mul(change,T)-mul(nc,state[:, 6:9])
        rhs[:, 12:15] = state[:, 6:9]
        # The second position is centered by the physical, orthogonal unit
        # transverse velocity. Reflection and half-turn leave only its z mean.
        E = angular.reflected(e,"e")
        E /= norm(E)[:,None]
        W = angular.reflected(T,"T")
        W -= mul(dot(W,E),E)
        sw = norm(W)
        if np.min(sw)<.2 or not np.isfinite(sw).all():
            raise old.SmallerStep("Orthogonal time-direction pivot lost")
        rhs[:, 15] = np.mean(W[:,2]/sw)
        return rhs,speed

    def dense_flux_read(self,state,pr,dense_bg):
        p, v, pp=pr
        L, M, m, raw, Q, speed=self.shape(state,pr)
        n2=2*self.size
        h2=resample(self.derivatives(state)[1],n2)
        m2=resample(M,n2)
        l2=dense_bg.k+h2+resample(state[:,2],n2)
        if np.min(l2)<=0:
            return dict(minimum_dense_L=float(np.min(l2)),dense_positive=False)
        raw2=(m2**2/p**2-p*pp)/l2
        q2=resample(Q,n2)
        ks=np.arange(n2//2+1)
        projected2=np.fft.irfft(np.where((ks<=self.cutoff)&(ks%2==0),
                                        np.fft.rfft(raw2).real,0.),n=n2)
        gauss=l2*(q2-raw2)/p**2
        ix=int(np.argmax(abs(gauss)))
        return dict(minimum_dense_L=float(l2.min()),dense_positive=True,
                    true_dense_Gauss_max=float(abs(gauss[ix])),worst_dense_label=ix,
                    angle=float(2*np.pi*ix/n2),dense_flux_quadrature_shift=float(np.max(abs(q2-projected2))),
                    dense_speed=float(np.max((abs(m2/p**2)+np.sqrt(max(0.,pp/p)))/l2)))


def read_jets(jets,p,u,expectedT,expectedN):
    X,Xt,Xu,Xtt,Xtu,Xuu=jets
    e1=dot(Xt,Xt);f1=dot(Xt,Xu)/p;g1=dot(Xu,Xu)/p**2
    normal=np.cross(Xt,Xu)/p;area=norm(normal);ok=area>1e-12
    d=e1-1;g=g1-1
    op=abs(d+g)/2+np.hypot((d-g)/2,f1)
    j=int(np.argmax(op))
    out=dict(relative_entries=[float(np.max(abs(a))) for a in (d,f1,g)],
             relative_operator=float(op[j]),worst_Gram_label=j,worst_Gram_angle=float(u[j]),
             worst_signed_entries=[float(a[j]) for a in (d,f1,g)],relative_area_min=float(np.min(area)),
             two_reflected_shoulders_diameter_lower=float(2*np.max(norm(X))),
             single_upper_ring_antipodal_chord_max=float(np.max(norm(X-np.roll(X,len(X)//2,axis=0)))),
             rank_failures=int(np.sum(~ok)),Xt_minus_transported=float(np.max(norm(Xt-expectedT))))
    if np.any(ok):
        ii=np.flatnonzero(ok);N=normal[ii]/area[ii,None]
        a=dot(N,Xtt[ii]);b=dot(N,Xtu[ii])/p;c=dot(N,Xuu[ii])/p**2
        H=(e1[ii]*c+g1[ii]*a-2*f1[ii]*b)/(2*area[ii]**2)
        K=(a*c-b*b)/area[ii]**2
        peak=abs(H)+np.sqrt(np.maximum(0.,H*H-K))
        k=int(np.argmax(peak));idx=int(ii[k])
        out.update(actual_principal_max=float(peak[k]),principal_label=idx,
                   principal_angle=float(u[idx]),worst_principal_signed_Gauss=float(K[k]),
                   true_normal_minus_transported=float(np.max(norm(N-expectedN[ii]))))
    return out


def ring(eq,dense_bg,t,state,hist,h):
    pr=eq.prof.at(t);p,v,pp=pr;bg=eq.bg
    L,M,m,raw,Q,speed=eq.shape(state,pr);e,T,N,ts,ns,nc=eq.frame(state,pr);n=Q/p
    mt=old.old.derivative(Q)/p**2-2*v*m/p
    z=state[:,12:15]
    Z,xub,xuub,xtub=bg.position(t,pr);X=bg.X0+Z+z
    frame=np.stack((e,T,N),axis=1)
    Lu=old.old.derivative(m)
    Lt=old.second_angular(state[:,0]/p**2)+(v/p)*Q
    DtM=old.old.derivative(Q)
    output=dict(t=np.array(t),p=np.asarray(pr),u=bg.u,waist_parameters=np.array([old.R,old.B,.15,.01]),
                F=state[:,0],H=state[:,1],J=state[:,2],Q=Q,unprojected_Q=raw,
                shape=np.column_stack((L/p,m,n)),X=X,e=e,T=T,N=N,
                displacement_from_true_waist=X-bg.X0,position_residual_from_circular_bg=z)
    audit=dict(t=float(t),min_L=float(L.min()),speed=speed,raw_Gauss=float(np.max(abs(L*(Q-raw)/p**2))),
               projected_Codazzi_roundoff=[float(np.max(abs(Lt-Lu-v*n))),
                                          float(np.max(abs(DtM-p*old.old.derivative(n))))],
               transported_GW_angle=[float(np.max(norm(old.old.derivative(T-ts)+xtub-v*e-mul(p*m,N)))),
                                      float(np.max(norm(old.old.derivative(e-bg.e0)+mul(bg.k,bg.N0)+v*T-mul(L,N))))],
               frame_orthogonality=float(np.max(abs(frame@frame.transpose(0,2,1)-np.eye(3)))),
               prescribed_principal_peak=float(np.max(abs(L/p+n)/2+np.hypot((L/p-n)/2,m))),
               denser_flux=eq.dense_flux_read(state,pr,dense_bg),radial_positions={})
    for key,d1,d2 in (("spectral",old.old.derivative,old.second_angular),
                     ("local6",lambda a:bal.sixth(a,1),lambda a:bal.sixth(a,2))):
        xu=xub+d1(z);xuu=xuub+d2(z)
        for stride in ((1,2) if hist is not None else (1,)):
            if hist is None:
                zt=np.zeros_like(z);ztt=np.zeros_like(z)
            else:
                past=[hist[-1-i*stride]-z for i in range(1,5)]
                hs=h*stride
                zt=(-48*past[0]+36*past[1]-16*past[2]+3*past[3])/(12*hs)
                ztt=(-104*past[0]+114*past[1]-56*past[2]+11*past[3])/(12*hs**2)
            jets=np.stack((X,ts+zt,xu,mul(nc,ns)+ztt,xtub+d1(zt),xuu))
            audit["radial_positions"][key+str(stride)]=read_jets(jets,p,bg.u,T,N)
            if key=="spectral" and stride==1:output["radial_X_six_jets"]=jets
    # Six jets of the independent position built by integrating its normalized
    # true angular field. The time derivatives come from precisely the projected
    # common flux, including the DQ term in m_t.
    Er,Et,Ett=[angular.reflected(s,"e") for s in (e,mul(m,N),mul(mt,N)-mul(m*m,e)-mul(m*n,T))]
    Tr,Tt=[angular.reflected(s,"T") for s in (T,mul(n,N))]
    E,E_t,E_tt=angular.normalize(Er,Et,Ett)
    Eu_raw=mul(bg.k,bg.N0)+old.old.derivative(Er-bg.e0)
    Eu=(Eu_raw-mul(dot(E,Eu_raw),E))/norm(Er)[:,None]
    a=dot(E,Tr);at=dot(E_t,Tr)+dot(E,Tt)
    perp,perpt=angular.normalize(Tr-mul(a,E),Tt-mul(at,E)-mul(a,E_t))
    Ya=bg.X0+angular.angular_primitive(p*E-bg.e0)
    Ya[:,2]+=state[0,15]
    Ytu=v*E+p*E_t
    Yt=angular.angular_primitive(Ytu);Yt[:,2]+=np.mean(perp[:,2])
    Ytt=angular.angular_primitive(pp*E+2*v*E_t+p*E_tt);Ytt[:,2]+=np.mean(perpt[:,2])
    jets=np.stack((Ya,Yt,p*E,Ytt,Ytu,p*Eu))
    output["angular_X_six_jets"]=jets
    audit["angular_position"]=read_jets(jets,p,bg.u,perp,N)
    audit["difference_between_positions_and_their_six_jets"]=[
        float(np.max(norm(a-b))) for a,b in zip(jets,output["radial_X_six_jets"],strict=True)]
    return output,audit


def one_level(cfg,level,controls,parent_field,out,rec,save):
    settings=cfg["levels"][level]
    n=settings["angular"];K=settings["cosine_cutoff"];order=settings["waist_order"]
    if n%4 or not 4<=K<n//3 or K%2 or not .1<cfg["cfl"]<1:
        raise ValueError("Unresolved Fourier representation or invalid timestep guard")
    prof=old.NegativeMaterial(controls,order=order)
    rec["original_intrinsic_profile_comparison"]=prof.fixed_input_error(parent_field)
    eq=Potentials(n,K,order,prof)
    with wide_waist(.15):
        dense_bg=bal.CircleBackground(2*n,order+8,prof)
    rec.update(initial_waist_closure=eq.bg.closure,initial_angular_compatibility=eq.bg.initial,
               dense_waist_difference=float(np.max(norm(dense_bg.X0[::2]-eq.bg.X0))),
               true_waist_quarter_semiaxis_difference=float(eq.bg.X0[0,0]-eq.bg.X0[n//4,1]))
    panels=settings["radial_panels"]
    cuts={Fraction(i,panels) for i in range(panels+1)}|{Fraction(9,200),Fraction(9,100),Fraction(91,100)}
    stations=prof.T*np.array(sorted(cuts),float)
    state=np.zeros((n,16));accepted=0;calls=0;peak=0.
    archive=out/f"wide-potential-{level}-whole-rings.zip"
    if archive.exists():raise ValueError("Destination already contains a physical ring archive")
    rec.update(archive_name=archive.name,rings=[],rejections=[],status="in progress")
    def keep(it,t,hist,h):
        fields,diag=ring(eq,dense_bg,t,state,hist,h)
        diag.update(index=it,accepted_steps=accepted,stage_calls=calls,largest_accepted_native_speed=peak)
        if it==0:
            fields.update(controls=controls,true_waist=eq.bg.X0,true_waist_u=eq.bg.e0,
                          true_waist_uu=mul(eq.bg.k,eq.bg.N0))
        fields["full_solver_state"]=state
        if it==len(stations)-1:
            ix=np.array([0,n//4]);p,v,pp=fields["p"];L=p*fields["shape"][ix,0]
            m=fields["shape"][:,1]
            d1=old.old.derivative(m)[ix];d2=bal.sixth(m,1)[ix]
            gain=np.sqrt(1-v*v)/L
            fields["negative_outlet_axis_gain"]=np.stack((gain,-gain*d1/L,2*v*gain*d1/(p*L)))
            diag["axis_flat_gain_candidate"]=fields["negative_outlet_axis_gain"].tolist()
            diag["axis_m_u_spectral_minus_local6"]=(d1-d2).tolist()
        buf=io.BytesIO();np.savez_compressed(buf,**fields)
        with zipfile.ZipFile(archive,"a",compression=zipfile.ZIP_STORED) as z:
            z.writestr(f"ring-{it:04d}.npz",buf.getvalue())
        rec["rings"].append(diag);save()
        print("WIDE_POTENTIAL_RING",level,it,json.dumps(dict(t=t,minL=diag["min_L"],
              Gauss=diag["denser_flux"],radial=diag["radial_positions"]["spectral1"],
              angular=diag["angular_position"],GW=diag["transported_GW_angle"],
              accepted=accepted,stages=calls),allow_nan=False),flush=True)
    keep(0,0.,None,0.)
    for it,(lo,hi) in enumerate(zip(stations[:-1],stations[1:],strict=True),1):
        t=lo
        while t<hi:
            previous=eq.shape(state,prof.at(t))[-1]
            blocks=max(1,int(np.ceil((hi-t)*max(1.,previous)/(.8*8*cfg["cfl"]*eq.du))))
            interval=(hi-t)/blocks
            for attempt in range(cfg["maximum_block_attempts"]):
                h=interval/8
                if h<cfg["minimum_step_fraction"]*prof.T or accepted+8>cfg["maximum_steps"]:
                    raise ArithmeticError(f"Resolved time step failed at t={t}, h={h}, speed={previous}")
                y=state.copy();hist=deque([y[:,12:15].copy()],maxlen=9);vmax=0.
                try:
                    for j in range(8):
                        tj=t+j*h;a,b,c=prof.at(tj),prof.at(tj+h/2),prof.at(tj+h)
                        calls+=1;k1,v1=eq.rhs(y,a,h,cfg["cfl"])
                        calls+=1;k2,v2=eq.rhs(y+h*k1/2,b,h,cfg["cfl"])
                        calls+=1;k3,v3=eq.rhs(y+h*k2/2,b,h,cfg["cfl"])
                        calls+=1;k4,v4=eq.rhs(y+h*k3,c,h,cfg["cfl"])
                        y+=h*(k1+2*k2+2*k3+k4)/6
                        vmax=max(vmax,v1,v2,v3,v4);hist.append(y[:,12:15].copy())
                    end_speed=eq.shape(y,prof.at(t+interval))[-1]
                    if h*end_speed>cfg["cfl"]*eq.du:
                        raise old.SmallerStep(f"Accepted vertex would have CFL {end_speed*h/eq.du}")
                    break
                except old.SmallerStep as exc:
                    rec["rejections"].append(dict(t=float(t),stage_t=float(tj),h=float(h),
                                                  attempt=attempt,stage_calls=calls,reason=str(exc)))
                    save();interval/=2
            else:raise ArithmeticError(f"Unable to keep a resolved positive-L step near t={t}")
            state=y;peak=max(vmax,end_speed,peak);accepted+=8
            t=hi if blocks==1 and attempt==0 else t+interval
        keep(it,float(hi),hist,h)
    rec["status"]="complete to the genuine requested radial outlet"
    rec["genuine_requested_outlet"]=True;save()


def cross_fields(out,records):
    # Same smooth boundary, same g, true common material labels and t knots.
    reads=[]
    if len(records)!=2 or min(len(r.get("rings",[])) for r in records)==0:return reads
    names=[out/r["archive_name"] for r in records]
    with zipfile.ZipFile(names[0]) as archive0,zipfile.ZipFile(names[1]) as archive1:
        for i in range(min(len(r["rings"]) for r in records)):
            nm=f"ring-{i:04d}.npz"
            with np.load(io.BytesIO(archive0.read(nm)),allow_pickle=False) as a,np.load(io.BytesIO(archive1.read(nm)),allow_pickle=False) as b:
                if a["t"]!=b["t"] or np.max(abs(a["u"]-b["u"][::2]))>2e-14:
                    raise ValueError("Fixed material labels or radial knots differ")
                row=dict(t=float(a["t"]),index=i)
                for field in ("radial_X_six_jets","angular_X_six_jets"):
                    row[field]=np.max(norm(b[field][:,::2]-a[field]),axis=1).tolist()
                for field in ("shape","e","T","N"):
                    row[field]=float(np.max(norm(b[field][::2]-a[field])))
                for field in ("F","H","J","Q"):
                    row[field]=float(np.max(abs(b[field][::2]-a[field])))
                reads.append(row)
    return reads


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):parser.add_argument("--"+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=bal.metadata(Path(__file__))["sha256"],levels=[],
             same_intrinsic_profile=True,changed_external_waist=True,old_04_boundary_refinement=False,
             old_PDE_repetitions=0,continuous_metric_certified=False,whole_closed_surface=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start;tmp=out/"summary.tmp"
        tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        parent=cfg["parents"][0];base=args.parents/"0";meta=parent["files"][0]
        if bal.metadata(base/"summary.json")["sha256"]!=parent["summary_sha256"] or bal.metadata(base/meta["name"])!=meta:
            raise ValueError("Wrong official intrinsic source")
        src=json.loads((base/"summary.json").read_bytes());row=src["levels"][parent["source_level"]]
        if row["checkpoint"]!=meta:raise ValueError("Wrong actual clock selection")
        with np.load(base/meta["name"],allow_pickle=False) as dat:
            state={k:dat[k] for k in ("controls","negative_t","negative_v","negative_p")}
        if not np.array_equal(state["controls"],np.asarray(row["controls"])):
            raise ValueError("Different physical material controls")
        if cfg["external_waist"]!=[.31,.21,.15,.01] or old.EPS!=.04:
            raise ValueError("Wrong selected broadened external geometry")
        doc.update(intrinsic_controls=state["controls"].tolist(),external_waist=cfg["external_waist"])
        for i,settings in enumerate(cfg["levels"]):
            rec=dict(level=i,settings=settings,genuine_requested_outlet=False);doc["levels"].append(rec);save()
            try:
                one_level(cfg,i,state["controls"],state,out,rec,save)
            except Exception as exc:
                rec.update(status="partial independent development",error=repr(exc),traceback=traceback.format_exc())
                print("WIDE_LEVEL_FAILURE",i,rec["error"],rec["traceback"],flush=True)
            finally:
                name=rec.get("archive_name")
                if name and (out/name).exists():rec["checkpoint"]=bal.metadata(out/name)
                save()
        doc["fixed_boundary_cross_levels"]=cross_fields(out,doc["levels"]);save()
        if doc["fixed_boundary_cross_levels"]:
            print("WIDE_FIXED_INPUT_COMPARISON",json.dumps(doc["fixed_boundary_cross_levels"][-1]),flush=True)
        if not all(r["genuine_requested_outlet"] for r in doc["levels"]):
            raise ArithmeticError("At least one physical refinement is partial; every completed ring was retained")
        doc["status"]="both independent developments of one broadened waist returned";save()
    except Exception as exc:
        doc.update(status="incomplete fixed-boundary comparison",error=repr(exc),traceback=traceback.format_exc())
        save();raise


if __name__=="__main__":
    main()
