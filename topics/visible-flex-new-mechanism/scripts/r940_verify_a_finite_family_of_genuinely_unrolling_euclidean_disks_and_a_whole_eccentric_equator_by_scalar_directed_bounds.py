"""Directed scalar bounds for a continuously unrolling double disk and its separate receiver."""
from pathlib import Path
import json

from flint import arb, ctx


def main():
    ctx.prec = 144
    radius = arb(1)
    material_radius = arb(16) / 5
    c0 = arb(29) / 20
    c1 = arb(5)
    height = -arb(41) / 40
    offset = arb(113) / 20
    a = arb(23) / 20
    half_length = arb(1) / 5

    # The smallest width after the angular turning passes the half-circle occurs
    # at the material diameter and at c=c0; for smaller angular lengths use Schur.
    bare_extreme = 2*c0*(material_radius/c0).sin()
    assert bare_extreme > arb(233)/100
    assert material_radius/c0 < arb.pi()
    assert (c1-1)*(c1-height) < c1*c1
    assert -2*height > 2*radius

    # The two antipodal x labels and their true horizontal reflections.
    def axial(c):
        return c*(material_radius/c).sin(), c*(1-(material_radius/c).cos())
    a0,z0 = axial(c0)
    a1,z1 = axial(c1)
    macro = ((material_radius-a0)**2+z0*z0).sqrt()
    unrolled_reference = ((a1-a0)**2+(z1-z0)**2).sqrt()
    assert macro > arb(30786)/10000
    assert unrolled_reference > arb(2249)/1000

    hard_d = 2+2*(material_radius**2+(1-height)**2).sqrt()
    # At initial time the interior disk centers have |x|<=c0-1, |y|<=S
    # and z<=c0+(c0-1), and receiver centers have radius a-1.
    horizontal = ((offset+c0-1)**2+material_radius**2).sqrt() + a-1
    vertical = 2*c0-1-height+half_length
    cross_d = 2+(horizontal**2+vertical**2).sqrt()
    receiver_d = 2+2*((a-1)**2+half_length**2).sqrt()
    assert hard_d < arb(9574)/1000
    assert cross_d < arb(9701)/1000
    assert receiver_d < arb(5)/2+arb(1)/1000
    assert macro > arb(3)/10*arb(9701)/1000

    # j increases toward the core on the upper disk, k increases away from
    # the bounded oval on the equator. Thus opposite centers here have j=k.
    gates = ((0,0,2),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,2),(-1,-1,2))
    gaps = []
    for j,k,bound in gates:
        xmax = material_radius + max(0,-j)
        assert offset-a-k > xmax
        planar = ((offset-a-k)**2+(c1-height-half_length)**2).sqrt() - (c1-j)
        assert planar > bound + arb(1128)/100000
        gaps.append(dict(j=j,k=k,margin_lower=float((planar-bound).lower())))
    row = dict(c0=str(c0),c1=str(c1),material_radius=str(material_radius),
               minimum_long_way_chord_lower=float(bare_extreme.lower()),
               initial_hard_inside_ball_diameter_upper=float(hard_d.upper()),
               initial_hard_to_receiver_inside_ball_diameter_upper=float(cross_d.upper()),
               initial_receiver_inside_ball_diameter_upper=float(receiver_d.upper()),
               all_O3_four_mark_lower=float(macro.lower()),
               aligned_material_profile_change_lower=float(unrolled_reference.lower()),
               full_time_cross=gaps)
    print('WHOLE_UNROLLING_RECEIVER', json.dumps(row),flush=True)
    output = Path('result')
    output.mkdir(exist_ok=True)
    (output/'entire-unrolling-hard-family.json').write_text(json.dumps(row,indent=2)+'\n')

if __name__=='__main__':
    main()
