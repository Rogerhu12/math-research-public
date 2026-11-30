"""Measure the full reflected planar support separation associated with a protected material marker."""
import argparse
import json
from pathlib import Path

import numpy as np

from metric_ring_test import geometry
from solve import write


def calculate(core,k,S,N,A):
    u=2*np.pi*np.arange(N)/N;P=core.evaluate(u)["F"][:,:2].real
    Y=float(core.evaluate(np.array([np.pi/2]))["F"][0,1].real)
    X=float(core.evaluate(np.array([0.]))["F"][0,0].real)
    G=X-Y;O=Y-1/k;t=2*np.pi*np.arange(A)/A;n=np.c_[np.cos(t),np.sin(t)]
    H=np.empty(A);indices=np.empty(A,int)
    for j in range(0,A,64):
        dots=P@n[j:j+64].T;ii=dots.argmax(axis=0)
        H[j:j+len(ii)]=dots[ii,np.arange(len(ii))];indices[j:j+len(ii)]=ii
    eps=np.pi/N;best=None;rows=[]
    for step in range(1,int(A*k*(2*S-.01)/(2*np.pi))+1):
        alpha=2*np.pi*step/A;phase=alpha/k;w=2*S-.01-phase
        if w<=0:continue
        # The two opposite normal directions have equal anisotropy and opposite translation.
        # The circumscribed support error of a uniform material polygon is at most pi/N
        # because every original ring point is within that distance of a sample.
        b=np.array([O*np.sin(alpha),O*(1-np.cos(alpha))])
        anis=H-np.roll(H,step);translate=n@b
        magnitude=abs(anis)+abs(translate);ix=int(magnitude.argmax())
        deq=float(magnitude[ix])-eps;old=float(np.linalg.norm(b));chord=2*np.sin(k*w/2)/k
        # Allow the marker bump on either endpoint, even if an equator-only witness is used.
        D=min(10*(deq-2e-6),5*chord)
        data=dict(G=G,Y=Y,O=O,phase=float(phase),rotation=float(alpha),material_window=float(w),window_chord=float(chord),
                  support_direction=float(t[ix]),left_material_angle=float(u[indices[ix]]),
                  right_material_angle=float(u[indices[(ix-step)%A]]),sampled_anisotropy=float(abs(anis[ix])),
                  exact_center_term_at_witness=float(abs(translate[ix])),full_translation=old,
                  polygon_allowance=eps,equator_distance_lower_numerical=deq,
                  design_D_if_exact_marker_and_true_reach=float(D))
        rows.append((alpha,deq,old,chord,D))
        if best is None or D>best[0]:best=(D,data)
    direct=sorted(rows,key=lambda q:min(10*(q[2]-2e-6),5*q[3]),reverse=True)[0]
    return best[1],dict(translation_only_D=float(min(10*(direct[2]-2e-6),5*direct[3])),
                        best_rotation=float(direct[0]),sampled_support_lipschitz_padding=eps,
                        sampled_center_symmetry=float(abs(P+np.roll(P,N//2,axis=0)).max())),np.array(rows)


def main(a):
    a.out.mkdir(parents=True,exist_ok=False)
    r,obj,flow,_,_=geometry(a.source,a.seed);k=r["target_curvature"];S=r["material_halfwidth"]
    results={};arrays={}
    for N,A in ((4096,1024),(8192,2048)):
        best,old,rows=calculate(obj._core,k,S,N,A);results[str(N)]=dict(best=best,previous=old);arrays["rows"+str(N)]=rows
    out=dict(raw=r["raw_sha256"],lambda_core=r["protection_homotopy"],k=k,S=S,G=r["axis_support_gap"],
        exact_protection=(r["protection_homotopy"]==1.),physical_curve_curvature_residual=r["core_arc_curvature_residual"],
        complete_true_meridian_peak=r["peak"],actual_numerical_support=results,
        scope="Each calculation uses the true parameterized input equator. A nonexact protected inlet only gives a geometric design diagnostic; final every-time reach and a rigorous same-field marker witness remain necessary.")
    write(a.out/"whole-equator-marker.json",out);np.savez_compressed(a.out/"support-witness-scans.npz",**arrays)
    print(json.dumps({"full_convex_equator_separation":out}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    main(p.parse_args())
