"""Evaluate both Codazzi fluxes on the already returned 1536 and 3072 fields.

Every operation below reads an actual retained circle. The cumulative work
uses the stored radial stations by two independent quadrature orders. There
are no new Runge--Kutta stages and the procedure does not reconstruct an
unobserved trajectory or assert a continuum truncation error.
"""
import argparse
import json
import time
import traceback
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import r938_balanced_negative_development_from_the_true_circular_sector_background as bal
from r938_compare_actual_negative_frames_as_closed_periodic_positions_on_the_same_material import restore, save_npz, info


def rms(f):
    return float(np.sqrt(np.mean(np.square(f))))


def stats(f,u,mask=None):
    ids=np.arange(len(f)) if mask is None else np.flatnonzero(mask)
    if not len(ids):return None
    q=f[ids];i=int(ids[np.argmax(abs(q))])
    return dict(max=float(abs(f[i])),signed=float(f[i]),u=float(u[i]),rms=rms(q),mean=float(np.mean(q)))


def fit(x,y):
    """Signed projection of y on x and the unaccounted RMS of y."""
    n=len(x);xx=float(x@x)/n;yy=float(y@y)/n;xy=float(x@y)/n
    if xx<1e-29 or yy<1e-29:
        return dict(x_rms=float(np.sqrt(xx)),y_rms=float(np.sqrt(yy)),coefficient=None,correlation=None,residual_rms=None)
    a=xy/xx
    return dict(x_rms=float(np.sqrt(xx)),y_rms=float(np.sqrt(yy)),coefficient=a,
                correlation=xy/np.sqrt(xx*yy),residual_rms=rms(y-a*x))


def derivative_flux(flux,state,speed,du):
    # This is exactly the signed conservative operator in e61b: -div(f).
    # The caller passes the physical conservation flux f=-p*n or f=-m.
    left=bal.flux_left(.5*(flux+speed*state))
    right=bal.flux_left((.5*(flux-speed*state))[::-1])[::-1]
    face=left+np.roll(right,-1,axis=0)
    return -(face-np.roll(face,1,axis=0))/du


def temporal_primitive(t,f,order):
    """Cumulative integral on the genuine nonuniform output grid."""
    out=np.zeros_like(f)
    for j,h in enumerate(np.diff(t)):
        if order==2:
            val=(f[j]+f[j+1])/2
        else:
            width=min(4,len(t));left=min(max(0,j-1),len(t)-width)
            ids=np.arange(left,left+width);x=(t[ids]-t[j])/h
            w=np.linalg.solve(np.vander(x,width,increasing=True).T,1/np.arange(1,width+1))
            val=np.tensordot(w,f[ids],axes=(0,0))
        out[j+1]=out[j]+h*val
    return out


def band_projection(f):
    """RMS of the real Fourier projection. Frequencies are physical radians^{-1}."""
    n=len(f);q=np.fft.rfft(f)/n
    weight=np.full(len(q),2.);weight[0]=1.
    if n%2==0:weight[-1]=1.
    bins=[(0,4),(5,16),(17,64),(65,128),(129,256),(257,len(q)-1)]
    return {f"{lo}..{hi}":float(np.sqrt(np.sum(weight[lo:hi+1]*abs(q[lo:hi+1])**2)))
            for lo,hi in bins if lo<=hi}


def compare_ring(a,i,bg):
    t=a["t"][i];p,v,pp=a["p"][i];ell,m,n=a["shape"][i].T
    L=p*ell;Ls=np.sqrt(bg.k**2-v**2);ns=-pp/Ls
    dL=L-Ls;M=p*p*m;dn=(p*m*m+pp*dL/Ls)/L
    alpha=float(np.max((abs(m)+np.sqrt(max(0.,pp/p)))/L))
    # n=ns+dn. M is exactly the same LF transported state on both sides.
    # L is the full state in the direct first conservation law, versus delta-L
    # in the actual split first law; cancel the analytical radial background
    # derivative before comparing their full L_t.
    analytic=p*pp*bg.k*bg.d/Ls**3
    fs=np.column_stack((-m,-p*dn));us=np.column_stack((dL,M))
    ff=np.column_stack((-m,-p*n));uf=np.column_stack((L,M))
    split=derivative_flux(fs,us,alpha,bg.du)
    full=derivative_flux(ff,uf,alpha,bg.du)
    split_L=split[:,0]+v*n;full_L=full[:,0]+v*n
    Ms=split[:,1]+analytic;Mf=full[:,1]
    # Pure background consistency on the same fixed material. With constant
    # zero physical n and zero M this is precisely the spurious split RHS of
    # this M equation. This control is not substituted for an observed shape.
    zeros=np.zeros_like(M)
    discrete_background=derivative_flux((-p*ns)[:,None],zeros[:,None],alpha,bg.du)[:,0]
    bg_defect=analytic-discrete_background
    spectral=p*bal.old.old.derivative(n)
    sixth=p*bal.sixth(n,1)
    gs,gf=Ms-Mf,Ms-spectral
    # Independent angular Gauss--Weingarten constraint. Isolate the analytic
    # T_* jet, whose direct differentiation is least well resolved on this waist.
    c=Ls/bg.k;Tbg=c[:,None]*bg.z-(v/bg.k)[:,None]*bg.N0
    Tubg=v*bg.Au+(v*v*bg.d/(bg.k**3*c))[:,None]*bg.z
    e,T,N=(a[key][i] for key in ("e","T","N"))
    def gw(Tu):
        return M-p*np.einsum("ij,ij->i",N,Tu-v*e)
    Tg=T-Tbg
    gw1=gw(Tubg+bal.old.old.derivative(Tg))
    gw2=gw(Tubg+bal.sixth(Tg,1))
    gw3=gw(bal.old.old.derivative(T))
    local=(bg.u+np.pi/2)%np.pi-np.pi/2
    distance=abs(abs(local)-bal.old.HALF);inner=distance<bal.old.EPS
    fields=dict(M=M,M_rhs_split=Ms,M_rhs_full=Mf,M_rhs_spectral=spectral,M_rhs_sixth=sixth,
                split_minus_full=gs,background_defect=bg_defect,nonlinear_interaction=gs-bg_defect,
                split_minus_spectral=gf,full_minus_spectral=Mf-spectral,
                L_rhs_split_minus_full=split_L-full_L,M_minus_angular_frame_GW=gw1,
                M_minus_angular_frame_GW_sixth=gw2,M_minus_angular_frame_GW_direct=gw3)
    rec=dict(t=float(t),speed=alpha,minimum_L=float(np.min(L)),maximum_n_input_roundtrip=float(np.max(abs(n-ns-dn))),
        split_minus_full=stats(gs,bg.u),at_waist_smoothing=stats(gs,bg.u,inner),
        in_other_labels=stats(gs,bg.u,~inner),localization_width=float(bal.old.EPS),
        spectral_minus_sixth=stats(spectral-sixth,bg.u),split_minus_spectral=stats(gf,bg.u),
        full_minus_spectral=stats(Mf-spectral,bg.u),constant_field_background_control=stats(bg_defect,bg.u),
        nonlinear_weight_interaction=stats(gs-bg_defect,bg.u),L_equation=stats(split_L-full_L,bg.u),
        split_difference_background_projection=fit(bg_defect,gs),modes_of_split_minus_full=band_projection(gs),
        observed_moment_mismatch=stats(gw1,bg.u),moment_differentiation_spread=rms(gw1-gw2),
        same_ring_unsplit_frame_differentiation_spread=rms(gw1-gw3))
    return fields,rec


def measure(directory,parent,output,lev):
    a,parentdoc=restore(directory,parent)
    # Restore the actual nontruncated-waist samples from the parent. Only its
    # compact curvature derivative, omitted from the archive, is evaluated.
    u=a["u"];expected=2*np.pi*np.arange(len(u))/len(u)
    if not np.array_equal(u,expected) or not np.array_equal(a["e"][0],a["true_waist_u"]):
        raise ValueError("Different complete material circle labels or inlet tangent")
    k,mi,ni=a["shape"][0].T
    if min(k)<=0 or max(abs(mi))!=0 or max(abs(ni))!=0 or a["p"][0,0]!=1.:
        raise ValueError("The retained datum is not the registered flat inlet")
    local=(u+np.pi/2)%np.pi-np.pi/2
    scaled=(abs(local)-bal.old.HALF)/bal.old.EPS;inside=abs(scaled)<1
    nodes,w=np.polynomial.legendre.leggauss(parentdoc["settings"]["waist_order"])
    mass=w@np.exp(-1/(1-nodes**2))
    deriv=np.zeros_like(u)
    deriv[inside]=-np.sign(local[inside])*(bal.old.HIGH-bal.old.B)*np.exp(-1/(1-scaled[inside]**2))/(bal.old.EPS*mass)
    N0=a["N"][0];z=np.zeros_like(N0);z[:,2]=1.
    bg=SimpleNamespace(u=u,du=2*np.pi/len(u),k=k,d=deriv,N0=N0,z=z,
                       Au=a["true_waist_u"]+(deriv/k**2)[:,None]*N0)
    rows=[];pieces=[]
    for i in range(len(a["t"])):
        f,r=compare_ring(a,i,bg);pieces.append(f);rows.append(r)
    ts=a["t"];fields={k:np.asarray([f[k] for f in pieces]) for k in pieces[0]}
    dm=fields["M"]-fields["M"][0]
    tests={}
    for k in ("M_rhs_split","M_rhs_full","M_rhs_spectral","M_rhs_sixth"):
        q4=temporal_primitive(ts,fields[k],4);q2=temporal_primitive(ts,fields[k],2)
        fields["integral_"+k]=q4
        # The saved RK endpoints are not extra RK stages. Isolating this
        # time-quadrature spread prevents an inferred pure spatial defect.
        end=dm[-1]-q4[-1]
        tests[k]=dict(endpoint_observed_M_minus_quadrature=stats(end,bg.u),
            endpoint_modes=band_projection(end),endpoint_quadrature_spread=stats(q4[-1]-q2[-1],bg.u),
            all_retained_time_spread_max=float(np.max(abs(q4-q2))))
    cum=fields["integral_M_rhs_split"]-fields["integral_M_rhs_full"]
    independent=fields["M_minus_angular_frame_GW"]
    for j,r in enumerate(rows):
        r["accumulated_split_minus_full"]=stats(cum[j],bg.u)
        r["accumulated_vs_observed_GW"]=fit(cum[j],independent[j])
        r["accumulated_vs_observed_GW_sixth"]=fit(cum[j],fields["M_minus_angular_frame_GW_sixth"][j])
    peak=max(rows,key=lambda r:r["split_minus_full"]["max"])
    terminal=rows[-1]
    arrays=dict(t=ts,u=bg.u,controls=a["controls"],**fields)
    cp=save_npz(output/f"actual-flux-comparison-{lev}.npz",arrays)
    summary=dict(level=lev,settings=parentdoc["settings"],parent=parent,field=cp,
                 inlet_source_consistency=rows[0],terminal=terminal,largest_split_difference=peak,rows=rows,
                 observed_time_balance=tests,real_Cauchy_stages_evaluated=0,
                 recovered_same_source_reconstruction=True)
    print("FULL_SPLIT_FLUX",lev,json.dumps(dict(terminal_t=terminal["t"],
        maximum=peak["split_minus_full"],at_t=peak["t"],terminal_split=terminal["split_minus_full"],
        background_at_max=peak["split_difference_background_projection"],
        terminal_cumulative=terminal["accumulated_split_minus_full"],
        terminal_moment_projection=terminal["accumulated_vs_observed_GW"],
        observed_time_balance=tests,field=cp),allow_nan=False),flush=True)
    return arrays,summary


def cross_read(a,b):
    if not np.array_equal(a["t"],b["t"]) or not np.array_equal(b["u"][::2],a["u"]):
        raise ValueError("The two physical returns do not use matching material stations")
    out={}
    for k in ("M","M_rhs_split","M_rhs_full","M_rhs_spectral","M_rhs_sixth","split_minus_full","background_defect",
              "M_minus_angular_frame_GW","integral_M_rhs_split","integral_M_rhs_full","integral_M_rhs_spectral"):
        x,y=a[k],b[k]
        # Same real angles. Comparing Fourier coefficients separately reports
        # the common smooth modes without allowing upper harmonics to alias.
        e=x-y[:,::2];idx=np.unravel_index(int(np.argmax(abs(e))),e.shape)
        p=np.fft.rfft(x,axis=1)/x.shape[1];q=np.fft.rfft(y,axis=1)/y.shape[1]
        r=p[:,:129]-q[:,:129]
        out[k]=dict(largest_same_label_difference=float(abs(e[idx])),t=float(a["t"][idx[0]]),u=float(a["u"][idx[1]]),
            terminal_same_label=stats(e[-1],a["u"]),
            common_modes_0_through_128_max=float(np.max(abs(r))),
            terminal_common_mode_errors={str(j):float(abs(r[-1,j])) for j in (0,1,2,4,8,16,32,64,128)})
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("parents","config","out"):ap.add_argument("--"+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status="entered",source_sha256=info(Path(__file__))["sha256"],
        new_nonlinear_PDE_solves=0,new_material_fits=0,directed_continuum_error_certificate=False,levels=[])
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save();levels=[]
    try:
        for i,p in enumerate(cfg["parents"]):
            A,S=measure(args.parents/str(i),p,out,i);levels.append(A);doc["levels"].append(S);save()
        if len(levels)!=2 or not np.array_equal(levels[0]["controls"],levels[1]["controls"]):
            raise ValueError("The two required actual same-material fields were not restored")
        doc["same_g_comparison"]=cross_read(*levels)
        doc["status"]="compared the observed full and split fluxes, coordinates and temporal balances";save()
        print("FULL_SPLIT_CROSS",json.dumps(doc["same_g_comparison"],allow_nan=False),flush=True)
    except Exception as ex:
        doc.update(status="partial",error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
