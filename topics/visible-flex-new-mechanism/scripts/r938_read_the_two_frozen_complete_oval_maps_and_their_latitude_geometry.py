"""Read both returned maps, their true worst metric directions and reference curvature.

There is no PDE, numerical fit, new embedding or new candidate material here.
The original position basis is differentiated only at the returned worst
point; the full geometric readings use the two archived six-jet fields.
"""
import argparse
from fractions import Fraction as R
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.integrate import simpson
import r938_a_genuine_oval_outlet_and_one_closed_cartesian_cap_on_a_shared_signed_metric as core


def load(parent, record):
    path = parent / record["name"]
    if core.identity(path) != record:
        raise ValueError("Different archived file: "+str(path))
    with np.load(path, allow_pickle=False) as archive:
        return {key: archive[key] for key in archive.files}


def op(a,b,c):
    return abs(a+c)/2+np.hypot((a-c)/2,b)


def primitive(f):
    n = f.shape[1]
    k = np.fft.fftfreq(n, 1/n)
    factors = np.zeros(n,complex)
    valid = (k!=0)&(abs(k)!=n/2)
    factors[valid] = 1/(1j*k[valid])
    anti = np.fft.ifft(np.fft.fft(f, axis=1)*factors, axis=1).real
    return anti-anti[:,:1]


def exact_reference_point(t, coeff, diameter_lo):
    def ev(poly,x):
        value = R(0)
        for a in reversed(poly):value = value*x+a
        return value
    def times(a,b):
        p = [R(0)]*(len(a)+len(b)-1)
        for i,a0 in enumerate(a):
            for j,b0 in enumerate(b):p[i+j]+=a0*b0
        return p
    t = R.from_float(float(t))
    if not R(0)<=t<=R(1417,1000):return dict(in_polynomial_domain=False)
    x0,h=R(2,25),R(1,10**6)
    oldv=x0**3/50
    cut=[R(a) for a in [1,0,0,-10,15,-6]]
    acc=times(times([x0,h],[x0,h]),times(cut,cut))
    v_at=[oldv]+[h*R(3,50)*a/(i+1) for i,a in enumerate(acc)]
    va=sum(v_at);p0=1+x0**4/200+h*sum(v/(i+1) for i,v in enumerate(v_at))
    horizon,b=R(24,25),R(23,25);s=[0,0,0,0,0,21,-35,15]
    x=min(t/horizon,R(1))
    p=p0+horizon*(va*x-(va+b)*ev([R(0)]+[R(v,i+1) for i,v in enumerate(s)],x))-b*max(t-horizon,0)
    v=va-(va+b)*ev(s,x)
    pp=-(va+b)*ev([i*ss for i,ss in enumerate(s) if i>0],x)/horizon
    for c,w,C in zip(map(R,[".28",".48",".72","1.045","1.245"]),map(R,[".215",".3",".22",".24",".172"]),coeff,strict=True):
        y=(t-c)/w
        if abs(y)>=1:continue
        a=1-y*y;gain=R.from_float(float(C))
        p+=R(3,250)*gain*a**5
        v-=R(3,25)*gain*y*a**4/w
        pp+=R(3,25)*gain*(8*y*y*a**3-a**4)/w**2
    den=1-v*v
    if p<=0 or den<=0:return dict(in_polynomial_domain=True,nonregular_reference=True)
    k2=max(den/p**2,pp**2/den)
    score=k2*diameter_lo**2/100
    return dict(in_polynomial_domain=True,t_exact=str(t),p_v_pdd_float=list(map(float,[p,v,pp])),
                kappa_squared_float=float(k2),squared_kappa_times_Dlower_over_10=float(score),
                strict_initial_reach_failure=bool(score>1),
                strict_margin_rational=str(score-1))


def read(level, doc, data, cap, model, diameter):
    s,u,c=data["s"],data["u"],data["controls"]
    if not np.array_equal(c,cap["controls"]):raise ValueError("The saved XYZ and frozen material differ")
    X,T,U,SS,SU,UU=data["six"]
    p,v,pp=data["p"],data["v"],data["pp"]
    good=p>1e-7
    if not good[:-1].all() or good[-1]:raise ValueError("Unexpected polar indexing")
    r=s[good];f=p[good,None];Tt=T[good];Ut=U[good]
    E=core.dot(Tt,Tt);F=core.dot(Tt,Ut);G=core.dot(Ut,Ut)
    oldGram=op(E-1,F/f,G/f**2-1)
    a,b=np.unravel_index(np.argmax(oldGram),oldGram.shape)
    peak=float(oldGram[a,b])
    if abs(peak-doc["true_Gram_operator"])>3e-13:raise ValueError("True metric peak was not recovered")
    t=model.table(s[a:a+1],u[b:b+1])
    Y,J=t.values(c,True)
    if max(float(core.norm(x[0,0]-z[a,b])) for x,z in zip(Y,data["six"],strict=True))>2e-11:
        raise ValueError("Archived point differs from the original local basis")
    jt=J[1][0,0];ju=J[2][0,0];jp=np.zeros(model.N);jp[model.k:]=t.mat.C[0]
    grad=np.stack((2*T[a,b]@jt,(U[a,b]@jt+T[a,b]@ju)/p[a]-F[a,b]*jp/p[a]**2,
                   2*U[a,b]@ju/p[a]**2-2*G[a,b]*jp/p[a]**3))
    err=np.array([E[a,b]-1,F[a,b]/p[a],G[a,b]/p[a]**2-1])
    bound=np.r_[np.full(model.k,1.25),np.full(model.N-model.k,1.5)]
    jac=[]
    for tag,mask in (("shape",np.arange(model.N)<model.k),("shape_and_metric",np.ones(model.N,dtype=bool)),
                     ("box_interior",abs(c)<bound-1e-7)):
        mat=grad[:,mask];correction=np.linalg.lstsq(mat,-err,rcond=1e-11)[0]
        jac.append(dict(space=tag,singular_values=np.linalg.svd(mat,compute_uv=False).tolist(),
                        local_linear_least_norm=float(np.linalg.norm(correction)),
                        predicted_irreducible_linear_residual=float(np.linalg.norm(mat@correction+err))))
    eig,dirs=np.linalg.eigh(np.array([[err[0],err[1]],[err[1],err[2]]]))
    zs=Tt-Ut*(F/G)[:,:,None];lapse=core.norm(zs);g=np.sqrt(G)
    gs=core.dot(Ut,SU[good])/g;circ=np.mean(g,axis=1);cp=np.mean(gs,axis=1)
    etau=g/circ[:,None]
    etas=primitive((gs-etau*cp[:,None])/circ[:,None])
    shift=etas-F/G*etau
    # At true mirrors the seam convention eta(s,0)=0 fixes the common rotation.
    normal_growth=-core.dot(zs,UU[good])/G
    ee=lapse**2+(circ[:,None]*shift)**2
    lambda2=(ee.max(axis=1)+ee.min(axis=1))/2
    newop=op(ee/lambda2[:,None]-1,-circ[:,None]*shift/np.sqrt(lambda2[:,None]),0.)
    conorm=(lapse.max(axis=1)**2-lapse.min(axis=1)**2)/(lapse.max(axis=1)**2+lapse.min(axis=1)**2)
    # If a relative Gram epsilon<1 holds for ANY same-latitude registration
    # and common lambda(s), its E-F²/G Schur complement lies in [1-eps,1+eps].
    worst=np.argmax(conorm);bn,bu=np.unravel_index(np.argmax(newop),newop.shape)
    # Radial subdivision excludes the pole from the foliation map. Retain its
    # exact normalized limit from the original regular Cartesian pole instead.
    ell=core.norm(T)
    le=simpson(ell,x=s,axis=0);lt=np.trapezoid(ell,s,axis=0);length=model.m.end
    kmer=np.divide(abs(pp),np.sqrt(np.maximum(0.,1-v*v)),out=np.full_like(v,1/core.RS),where=abs(v)<1)
    kcirc=np.divide(np.sqrt(np.maximum(0.,1-v*v)),p,out=np.full_like(v,1/core.RS),where=p>0)
    rk=np.maximum(kmer,kcirc)
    valid=s<=1.417
    ki=int(np.argmax(np.where(valid,rk,-np.inf)))
    short=int(np.argmin(le));long=int(np.argmax(le))
    def at(i):
        return dict(index=int(i),s=float(r[i]),lapse=[float(lapse[i].min()),float(lapse[i].max())],
                    growth=[float(normal_growth[i].min()),float(normal_growth[i].max())],
                    maximum_material_angular_drift=float(abs(shift[i]).max()),circumferential_radius=float(circ[i]),
                    measured_circle_speed=float(cp[i]),original_p=float(p[i]),
                    best_common_lapse_necessary_defect=float(conorm[i]),post_registration_operator=float(newop[i].max()))
    return dict(level=level,size=[len(s),len(u)],worst=dict(s=float(s[a]),u=float(u[b]),indices=[int(a),int(b)],
                entries=err.tolist(),principal_values=eig.tolist(),worst_material_frame=dirs[:,np.argmax(abs(eig))].tolist(),
                X=X[a,b].tolist(),Xt=T[a,b].tolist(),p=float(p[a]),original_u_speed=float(g[a,b]),
                local_kinematic_jacobian=jac,strict_inside_open_cap=bool(0<s[a]<s[-1])),
                fixed_label_longitudes=dict(length_reference=length,minimum=float(le[short]),maximum=float(le[long]),
                    minimum_u=float(u[short]),maximum_u=float(u[long]),simpson_trapezoid_difference=float(max(abs(le-lt)))),
                latitude_registration=dict(worst_lapse_necessary=at(worst),old_peak_slice=at(a),
                    sampled_worst_retimed_operator=at(bn),maximum_growth_spread=float(np.ptp(normal_growth,axis=1).max()),
                    minimum_new_lambda_squared_minus_radius_prime_squared=float(min(lambda2-cp**2)),
                    sampled_angular_registration_only=True),
                frozen_initial_reference=dict(sampled_max=float(rk.max()),physical_s=float(s[rk.argmax()]),
                    polynomial_station_certificate=exact_reference_point(s[ki],c[model.k:],diameter)),
                physical_corridor=dict(waist_half_pair_over_D_upper=doc["full_labeled_comparison"]["half_pair_distortion"]/
                    doc["full_labeled_comparison"]["reference_sampleD"],sample_diameter_denominator_only=True))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for item in ("config","parent","out"):parser.add_argument("--"+item,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());parent=args.parent
    out=args.out;out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    report=dict(status="entered",levels=[],old_PDE_steps=0,new_PDE_steps=0,old_fits=0,new_fits=0,
                source=core.identity(Path(__file__)),input=core.identity(args.config))
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        temp=out/"summary.tmp";temp.write_text(json.dumps(report,allow_nan=False)+"\n");temp.replace(out/"summary.json")
    save()
    try:
        if core.identity(parent/"summary.json")!=cfg["parent"]["summary"]:raise ValueError("Different full-map physics receipt")
        prev=json.loads((parent/"summary.json").read_bytes())
        if prev["status"]!="completed the first closed-cap fit and two frozen validations":raise ValueError("Unfinished parent")
        if (prev["frozen"]!=cfg["parent"]["controls"] or prev["new_negative"]["checkpoint"]!=cfg["parent"]["negative"]
                or [r["checkpoint"] for r in prev["fixed"]]!=cfg["parent"]["maps"]):
            raise ValueError("The fixed input identities differ")
        cap=load(parent,prev["frozen"]);field=load(parent,prev["new_negative"]["checkpoint"])
        model=core.Cartesian(core.Meridian(),field,radial=9,high=7)
        if not np.array_equal(cap["spline_knots"],model.spl.t):raise ValueError("Different original Cartesian basis")
        diam=prev["frozen_reference_certificate"]["reference_D_lower"]
        diameter=R(int(diam[0]),int(diam[1]))
        upper=prev["frozen_reference_certificate"]["reference_D_upper"]
        upper=R(int(upper[0]),int(upper[1]))
        for i,old in enumerate(prev["fixed"]):
            data=load(parent,old["checkpoint"]);row=read(i,old,data,cap,model,diameter)
            row["physical_corridor"]=dict(half_pair_over_enclosed_reference_D_upper=
                    float(old["full_labeled_comparison"]["half_pair_distortion"]/float(upper)))
            report["levels"].append(row);save()
        report["status"]="read both immutable complete maps and the frozen reference witnesses";save()
    except Exception as exc:
        report.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
