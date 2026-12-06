"""A uniform initial rounded filled capsule fails before any solve for its freely bending moving cap."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_certify_every_turn_duration_the_full_initial_bounding_radius_and_four_material_witnesses_of_the_shortened_closed_longitude_band as g
Q=g.Q
def main(out):
    ctx.prec=160;t=time.perf_counter();out.mkdir(exist_ok=True)
    A,B,d,z,parts,turns,eta=g.pose(F(1),F(1))
    phi,psi=parts[0];beta=parts[1][1]-arb.pi()
    capR=Q(F(2001,2000));edge=Q(F(1,250))
    turn_length=capR*arb.pi()/(2*(1-edge))
    inset=g.hull(capR,capR+turn_length*edge)
    assert inset>1 and inset<Q(F(1007,1000))
    _,terminal=g.marks(F(1,50));_,initial=g.marks(F(1))
    dx=initial-2*inset*phi.sin()
    assert dx>3 and dx<4
    forced_wall=(terminal-2*turn_length-dx)/2
    # Compute the final right-half height. At a positive offset it must stay above the negative plateau's mark.
    finish_z=z+sum(j[2] for j in turns)+A*psi.sin()-B*beta.sin()
    margin=finish_z-inset-(z+inset*phi.cos())
    assert margin>1
    ax,az=g.coords(F(1,2),F(1),F(1));px=g.co0*ax+g.P*az-eta;pz=-g.P*ax+g.co0*az
    # The positive turn from psi to pi/2 contributes at least its R-radius circular integral in both coordinates.
    qx=d+turns[0][1]+A*psi.cos()+Q(g.R)*(1-psi.sin())
    qz=z+turns[0][2]+A*psi.sin()+Q(g.R)*psi.cos()
    assert qx>px and qz>pz
    planar=(g.sq(qx-px)+g.sq(qz-pz)).sqrt()
    dmax=Q(10)/Q(.99)
    allowed=(g.sq(dmax)-g.sq(planar)).sqrt()/2
    assert planar>9 and forced_wall>Q(F(29,10)) and allowed<Q(F(5,2)) and forced_wall>allowed
    # Previously certified parallel projection gaps remain strict to |offset|=1.007.
    assert Q(F(32,1000))>Q(F(7,1000))*(2+Q(F(35,100)).tan())
    assert Q(F(62,1000))>Q(F(7,1000)) and 1-Q(F(1007,1000))*Q(.99)>0
    result=dict(rounded_arc_length_upper=str(turn_length.upper()),inset_range=str(inset),inner_disk_chord_upper=str(dx.upper()),
        soft_final_height_excess=str(margin.lower()),terminal_mark_chord_lower=str(terminal.lower()),
        necessary_straight_length_lower=str(forced_wall.lower()),planar_two_point_distance_lower=str(planar.lower()),
        allowed_uniform_height_upper=str(allowed.upper()),elapsed=time.perf_counter()-t)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('FILLED_REFERENCE',json.dumps(result),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
