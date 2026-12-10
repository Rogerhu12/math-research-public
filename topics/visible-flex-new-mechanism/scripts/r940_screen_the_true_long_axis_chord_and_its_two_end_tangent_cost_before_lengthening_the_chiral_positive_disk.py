"""Retire a genuinely short positive reference and certify a longer whole radial metric."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube as reference

Q=reference.Q;U=reference.U;D=reference.D;full=reference.full

def waist_long():
    ctx.prec=192;pi=arb.pi();tot=arb(0);hi=Q(14,5);lo=Q(1,4);tr=Q(1,25)
    length=(1-lo)*pi/(2*(hi-lo))
    # Use the physical tangent angle, including the actual chiral correction.
    # The additional nominal tiny term and all admitted perturbations are bounded in angle.
    def clamp(x):return arb(0).max(arb(1).min(x))
    for i in range(16384):
        phase=full(pi*i/16384,pi*(i+1)/16384)
        x=phase if i<8192 else pi-phase
        v=(x-length+tr/2)/tr;t=clamp(v)
        a=hi*x-(hi-lo)*tr*(t**4*(Q(5,2)-3*t+t*t)+(v-1).max(arb(0)))
        if i>=8192:a=pi-a
        e=clamp((phase-Q(1,20))/Q(3,10))
        a+=Q(32,5)*(e*(1-e))**4
        a+=arb(0,Q(1,1000)+Q(1,2**14))
        tot+=a.sin()*pi/(2*16384)
    return tot

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    a0=waist_long();ell=Q(141,500);delta=Q(1,625000)
    # On the whole initial negative band m^2<-K p^2 in its r,s variables:
    # n=-d^2 r s /p<0. The normal moves by at most 3.143 ell.
    angle=Q(1,1000)+Q(1,2**14)+Q(3143,1000)*ell
    assert angle<arb.pi()/2
    a=a0.lower()-delta
    # In the taper no sign of n is required. |V_l|<=3.459, hence at the
    # exit V_x>=-3.459 delta. On the opposite end central symmetry reverses x.
    eta=Q(3459,1000)*delta
    rmin=a0.lower()/5
    psi=eta.acos()
    debt=rmin*(psi-psi.sin())
    # The formula requires disjoint endpoint windows r psi. Use rmin,
    # a curvature bound implied by the actual initial diameter, not unknown r.
    assert rmin*psi<a
    before=reference.certificate();after=reference.certificate(5,4,True)
    oldupper=arb(before["length"][1])
    floor=(a/oldupper)**2-1
    print("SCREEN",D(a),D(a+debt),D(floor),before["length"],after["length"],flush=True)
    assert floor>Q(1,100) and after["length"][0]>U(a+debt)
    ref=reference.Reference(1.25)
    old=reference.Reference()
    f=next(Path(sys.argv[2]).rglob("closed-positive-radial-reference-and-true-chiral-port-data.npz"))
    olddata=np.load(f);rho=np.linspace(0,1,513)
    np.savez_compressed(out/"long-positive-chiral-reference-and-registered-parabolic-data.npz",rho=rho,reference=ref.values(rho),
                        u=olddata["u"],boundary_value=olddata["boundary_value"],boundary_inward=olddata["boundary_inward"],
                        parent=olddata["parent"],meridional_k=1.25)
    report=dict(half_chord=D(a),waist_half_chord=D(a0),normal_turn=U(angle),tangent_component_loss=U(eta),
                radius_required=D(rmin),exact_tangent_half_length_required=D(a+debt),
                previous_epsilon_floor=D(floor),previous_length_range=before["length"],new=after,
                nominal_length=ref.length,nominal_top=ref.top,nominal_pole_radius=ref.rp,
                old_length=old.length,old_scalar_parent=hashlib.sha256(f.read_bytes()).hexdigest())
    print(json.dumps(report),flush=True)
    (out/"short-target-chord-obstruction-and-long-rotational-reference.json").write_text(json.dumps(report,indent=2))


if __name__=="__main__":main()
