"""Certify the signed metric error of an archived physical potential on a complete angular circle."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import time
import traceback

import numpy as np
from flint import arb, arb_poly, ctx

import r938_directed_time_and_angular_models_for_the_combined_physical_Gauss_residual as mod


def sha(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def directed(x):
    x=x.upper()
    if not x.is_finite():
        return dict(finite=False,display_upper=None,raw=str(x))
    m,r,e=x.mid_rad_10exp(36)
    approx=float(np.nextafter(float(x),np.inf))
    return dict(finite=True,numerator=str(int(m)+int(r)),power_of_ten=int(e),
                display_upper=approx if math.isfinite(approx) else None)


def validate(d):
    m=[int(x) for x in d["mode"]]
    if (m!=list(range(0,m[-1]+1,2)) or not np.array_equal(d["waist_parameters"],[.31,.21,.15,.01])
            or np.any(d["F"][0]!=0) or np.any(d["Q"][0]!=0) or not np.all(np.diff(d["t"])>0)):
        raise ValueError("Different registered material, parity or initial condition")
    if not all(np.all(np.isfinite(d[k])) for k in ("F","Q","controls","bubble_coefficients","t")):
        raise ValueError("Nonfinite source coefficients")
    return m


def run(d,opt,save_ring):
    bits=opt["bits"];degree=opt["radial_degree"];A=opt["quarter_intervals"];M=opt["waist_harmonics"]
    if min(bits,degree,A,M)<=0 or opt["time_oversample"]<2:
        raise ValueError("Invalid positive enclosure dimensions")
    old=ctx.prec,ctx.cap
    ctx.prec=bits;ctx.cap=max(degree+3,old[1])
    try:
        m=validate(d);K=m[-1];mdegree=max(2*K,2*M+K)
        # Piecewise linear interpolation between *two* neighboring nodes:
        # t,u are independent, so a local time norm gives both endpoint
        # values; the angular interpolation remainder costs degree² h² /8.
        angular_gap=arb.pi()/(2*A)
        angerr=(mdegree*angular_gap)**2/8
        if not angerr<1:raise ValueError("Angular sampling does not norm this finite residual")
        angular_factor=(1/(1-angerr)).upper()
        field_interp=((K*angular_gap)**2/8).upper()
        waist=mod.ExactDensity(opt["density_panels"],M,opt["density_orders"])
        tail=waist.tail;kap=[waist.kappa(arb.pi()*i/(2*A)) for i in range(A+1)]
        cells=mod.profile_boxes(d,opt["time_parts"],degree)
        # All states at the nodes use the true smoothed waist value. Every
        # cell carries signed primitives before absolute enclosures are made.
        zero=arb(0)
        Z=[zero]*(A+1);I=[zero]*(A+1);J=[zero]*(A+1)
        E_Z=E_I=E_J=N_I=N_J=Zmax=zero
        arrays=[[zero]*A for _ in range(6)]
        slope,absolute,acc_I,curvature_slope,curvature_turn,acc_Jm=arrays
        accrued=ring_peak=zero;worst=None;last=-1
        native_peak=[zero]*3;time_cache={}
        for number,c in enumerate(cells):
            j=c["j"];h=c["h"];pmin=c["p"].lower()
            if j!=last:
                coefficients=mod.time_coefficients(d,j);table=mod.angle_tables(coefficients,m,A)
                native=[[arb_poly([power[i] for power in order]) for i in range(A+1)] for order in table]
                R=len(coefficients)-1
                timedegree=2*(degree+R)+2
                if timedegree not in time_cache:
                    time_cache[timedegree]=mod.cosine_nodes(timedegree,opt["time_oversample"])
                nodes,time_factor=time_cache[timedegree];last=j
            var=arb_poly([c["z0"],c["dz"]]);dt=c["native_dt"]
            aa,bb,cc,dd,ee=c["scalar"];ea,eb,ec,ed,ee_error=c["errors"]
            Ut,Uu,Uuu=mod.finite_sup(coefficients,m,c["z0"],c["dz"],dt)
            Cmax=(1/pmin).upper()
            # ||v/p|| can be obtained from the computed comparison
            # polynomial rather than introducing a second physical bound.
            Bmodel=mod.upper(bb.coeffs())
            Zmax=(Zmax+h*((Cmax**2+ea)*Uuu+Bmodel*Ut)).upper()
            E_Z=(E_Z+h*(ea*Uuu+eb*Ut)).upper()
            shape_error=(Ut*((E_Z+tail)*Cmax+(waist.K+tail+Zmax)*ec)+ed*Uu**2+ee_error).upper()
            # Replacement of the unknown Fourier truncation by true kappa
            # AT a node is an additional error paid on the finite polynomial.
            node_error=(tail*(Cmax+ec)*Ut).upper()
            old_ei,old_ni=E_I,N_I
            E_J=(E_J+h*old_ei+h*h*shape_error/2).upper()
            N_J=(N_J+h*old_ni+h*h*node_error/2).upper()
            E_I=(E_I+h*shape_error).upper();N_I=(N_I+h*node_error).upper()
            integral_error=[shape_error,E_I,E_J];node_errors=[node_error,N_I,N_J]
            site=[];maxima=[zero]*3
            for i in range(A+1):
                P=native[0][i].derivative()(var)*(1/dt)
                U=native[1][i](var);U2=native[2][i](var)
                zz=(aa*U2+bb*P).integral()*h+Z[i]
                wp=(zz+kap[i])*cc*P-dd*U*U+ee
                ip=wp.integral()*h+I[i];jp=ip.integral()*h+J[i]
                if max(wp.degree(),ip.degree(),jp.degree())>timedegree:
                    raise ArithmeticError("Declared time norming degree is insufficient")
                Z[i]=zz(1);I[i]=ip(1);J[i]=jp(1)
                v=[(time_factor*mod.maxabs_values(q,nodes)).upper() for q in (wp,ip,jp,U,P)]
                site.append(v)
                for k in range(3):maxima[k]=maxima[k].max(v[k])
            polynorm=[(angular_factor*(g+en)).upper() for g,en in zip(maxima,node_errors,strict=True)]
            # The common whole-angle comparison norm bounds the interpolant
            # curvature. Thus each physical angular interval keeps its own
            # signed history and rotations.
            local_error=[(angerr*g+e+ne).upper() for g,e,ne in zip(polynorm,integral_error,node_errors,strict=True)]
            allnorm=[(g+e).upper() for g,e in zip(polynorm,integral_error,strict=True)]
            native_peak=[a.max(b) for a,b in zip(native_peak,allnorm,strict=True)]
            for i in range(A):
                local=[a.max(b) for a,b in zip(site[i],site[i+1],strict=True)]
                W,S,P2=[g.min((v+e).upper()) for v,e,g in zip(local[:3],local_error,allnorm,strict=True)]
                mm=Cmax**2*Uu.min(local[3]+field_interp*Uu)
                nn=Cmax*Ut.min(local[4]+field_interp*Ut)
                speed=(mm**2+nn**2).sqrt().upper()
                absolute[i]=(absolute[i]+h*slope[i]+h*h*W/2).upper()
                slope[i]=(slope[i]+h*W).upper()
                curvature_turn[i]=(curvature_turn[i]+h*curvature_slope[i]+h*h*S*speed/2).upper()
                curvature_slope[i]=(curvature_slope[i]+h*S*speed).upper()
                acc_I[i]=(acc_I[i]+h*S).upper()
                acc_Jm[i]=(acc_Jm[i]+h*P2*mm).upper()
                delta=(Cmax*absolute[i].min(acc_I[i]+curvature_turn[i]).min(
                        P2+acc_Jm[i]+curvature_turn[i])).upper()
                gram=(2*delta+delta*delta).upper()
                if gram>ring_peak:ring_peak=gram
                if gram>accrued:
                    accrued=gram
                    worst=dict(cell=number,angular_interval=i,quarter_intervals=A,
                               t0=str(c["t0"]),t1=str(c["t1"]),signed_d=directed(delta))
            if number+1==len(cells) or cells[number+1]["j"]!=j:
                item=dict(index=j+1,t=float(c["t1"]),whole_cell_Gram_upper=directed(ring_peak),
                          prefix_Gram_upper=directed(accrued),all_angles_and_time_through_this_circle=bool(accrued<mod.ap(Fraction(1,10**6))),
                          attained_bound_on_cell=worst,global_W_I_J=[directed(x) for x in native_peak],
                          scalar_Taylor_error_W=directed(shape_error),waist_substitution_W=directed(node_error),
                          certified_waist_tail=directed(tail),scalar_shape_time_integration_error=directed(E_Z))
                save_ring(item)
                ring_peak=zero;native_peak=[zero]*3
        return dict(global_upper=directed(accrued),worst=worst,
                    spatial_degree=mdegree,number_of_time_cells=len(cells),
                    waist_fourier_tails={r:directed(x) for r,x in waist.tails.items()})
    finally:
        ctx.prec,ctx.cap=old


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("config","parents","out"):p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    parent=cfg["parents"][0];folder=a.parents/"0";meta=parent["files"][0]
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=sha(Path(__file__))["sha256"],fixed_definition=meta,
             repeated_PDE_steps=0,repeated_position_developments=0,continuous_new_waist_or_metric=False,
             whole_closed_surface=False,normal_tube_certified=False,readings=[])
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        summary=folder/"summary.json"
        if sha(summary)!=dict(name="summary.json",bytes=parent["summary_bytes"],sha256=parent["summary_sha256"]):
            raise ValueError("Wrong original receipt")
        prev=json.loads(summary.read_bytes());field=folder/meta["name"]
        result=prev["levels"][1]["candidates"]["physical_shape_moment"]
        if (prev["source_sha256"]!=parent["source_sha256"] or result["definition"]!=meta
                or len(result["readings"])!=2 or sha(field)!=meta):
            raise ValueError("Wrong archived physical field")
        with np.load(field,allow_pickle=False) as raw:d={k:raw[k] for k in raw.files}
        doc["existing_true_positions"]=dict(cut=result["readings"][-1]["through_cut"]["maximum_sampled_Gram"],
                                        whole=result["readings"][-1]["available_domain"]["maximum_sampled_Gram"])
        for settings in cfg["certificates"]:
            rec=dict(settings=settings,rings=[]);doc["readings"].append(rec);save()
            def capture(x):
                rec["rings"].append(x);save()
                print("COMBINED_GAUSS_PREFIX",x["index"],x["t"],x["prefix_Gram_upper"]["display_upper"],
                      x["whole_cell_Gram_upper"]["display_upper"],flush=True)
            rec["result"]=run(d,settings,capture);save()
        doc["status"]="continuous estimates returned for the frozen physical position";save()
    except Exception as exc:
        doc.update(status="partial directed enclosure",error=repr(exc),traceback=traceback.format_exc())
        save();raise


if __name__=="__main__":main()
