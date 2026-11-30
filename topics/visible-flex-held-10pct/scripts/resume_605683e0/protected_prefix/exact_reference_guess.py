"""An explicit exact-circle reference guess from an accepted intermediate field.

This changes the planar material reference, not the physical target metric.
The output is deliberately labelled an UNSOLVED new candidate. It does not
claim that the source native BVP accepted lambda=1.
"""
import argparse,json,sys
from pathlib import Path
import numpy as np
from family import Prefix,digest
from material_phase import FinitePhaseCurve
from smallcut_c2_representative import SharedJetQuintic

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("tensor","provenance","basis","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--width",type=float,default=.4)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    old=Prefix(a.tensor);L=np.pi/2;k=old.k;S=old.S;T=L-S
    if old.arc:raise ValueError("The supplied reference already has an exact arc")
    if not 0<a.width<=T:raise ValueError("Transition outside the material complement")
    start=T-a.width
    class Reference:
        def _phase_fields(self,u):
            u=np.asarray(u,float);x=np.clip((u-start)/a.width,0.,1.)
            w=x**3*(10-15*x+6*x*x)
            wp=30*x*x*(1-x)**2/a.width
            wpp=60*x*(1-x)*(1-2*x)/a.width**2
            f=old.curve.phase(u);f1=old.curve.phase(u,1);f2=old.curve.phase(u,2)
            difference=L+k*(u-L)-f
            return dict(phi=f+w*difference,
               kappa=(1-w)*f1+w*k+wp*difference,
               kappa_u=(1-w)*f2+2*wp*(k-f1)+wpp*difference)
    curve=FinitePhaseCurve(Reference(),old.curve.count,True,k,S)
    u=np.linspace(0,L,16385)
    kapp=curve.phase(u,1)
    if not np.isfinite(kapp).all()or kapp.min()<=0:raise ValueError("Candidate reference not numerically convex")
    psi=2*np.pi*np.arange(8192)/8192;u0=psi-old.E0*np.sin(2*psi)/2
    v=curve.evaluate(u0)["F"];ft=np.fft.rfft(v,axis=0)/len(psi)
    P=np.zeros_like(old.P);P[:old.no]=2*ft[old.odd,0].real
    P[old.no:old.iz]=-2*ft[old.odd,1].imag
    z=dict(old.data);z["jets"]=old.data["jets"].copy()
    z["jets"]+=old.data["alpha_jets"]*(P-old.P)[None,:,None]
    z["jets"][0,:,0]=P;z["jets"][1,:,0]=0.;z["jets"][1,old.iz,0]=1.;z["jets"][2,:,0]=0.
    z.update(core_projection=P,phase_jets=curve.physical_jets,phase_count=curve.count,
             phase_exact_arc=True,phase_curvature=k,phase_halfwidth=S)
    out=a.out/"protected-tensor.npz";np.savez_compressed(out,**z)
    with np.load(a.basis)as dat:base={key:dat[key]for key in dat.files}
    if base["tensor"].item()!=digest(a.tensor):raise ValueError("Different native cap basis")
    base["tensor"]=digest(out);np.savez_compressed(a.out/"cartesian-cap-basis.npz",**base)
    obs=curve.evaluate(np.array([0.,L]))["F"]
    prev=old.curve.evaluate(u)["F"];now=curve.evaluate(u)["F"]
    meta=json.loads(a.provenance.read_text())
    source_tensor=digest(a.tensor)
    meta.update(tensor_sha256=digest(out),exact_circular_window=True,
         native_solver_accepted_this_reference=False,reference_replaced_after_native_solve=True,
         previous_tensor_sha256=source_tensor,reference_blend_width=a.width,
         reference_description="Finite shared phase jets of phi_old+w*(pi/2+k*(u-pi/2)-phi_old); exact linear phase on protected arc; full material primitive retained.",
         refinement_of_same_reference=False)
    (a.out/"provenance.json").write_text(json.dumps(meta,indent=2)+"\n")
    result=dict(scope=__doc__,source_tensor_sha256=source_tensor,tensor_sha256=digest(out),
         source_accepted_protection=meta["source_metadata"]["protection_homotopy"],
         actual_reference_exact_arc=True,transition_width=a.width,curvature=k,halfwidth=S,
         sampled_core_curvature=[float(kapp.min()),float(kapp.max())],
         actual_gap=float(obs[0,0]-obs[1,1]),actual_origin_y=float(curve.Y-1/k),
         maximum_reference_position_change=float(np.linalg.norm(now-prev,axis=1).max()),
         source_native_acceptance_does_not_apply=True,continuous_certificate=False)
    (a.out/"reference-guess.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result),flush=True)
if __name__=="__main__":main()
