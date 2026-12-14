"""Directed full-area bounds for the actual initial capped body."""
from flint import arb, ctx

ctx.prec = 120
B = arb("0.796")
RHO = arb("0.204")
V = arb("1.04")
T = B * V.sin()
HEIGHT = arb("0.475") * B * V.cos()
PI = arb.pi()
CELLS = 8192


def marked_distance(q):
    u = q/B
    return 2 * (B * (u.acos() + (1-u*u).sqrt()) + RHO*PI - arb("1.70"))


def piece(q, c, lo, hi, flat):
    answer = arb(0)
    step = (hi-lo)/CELLS
    for i in range(CELLS):
        z = lo + step * (arb(i) + arb("0.5", "0.5"))
        face = -HEIGHT if flat else q-c*z*z
        slope = arb(0) if flat else -2*c*z
        second = arb(0) if flat else -2*c
        radius = (B*B-z*z).sqrt()
        y = (radius*radius-face*face).sqrt()
        w = (1+slope*slope).sqrt()
        angle = (face/radius).acos()
        edge_angle = ((-face+z*slope)/(B*w)).acos()
        edge_speed = (w*w+((z+face*slope)/y)**2).sqrt()
        answer += 4 * step * (B*angle + y*w
                               + RHO*(2*angle+y*second/(w*w)+edge_angle*edge_speed))
    return answer


def whole_area(q, c):
    if c == 0:
        integral = piece(q,c,arb(0),T,False)
        face, slope, crease = q, arb(0), arb(0)
    else:
        zc = ((HEIGHT+q)/c).sqrt()
        assert 0 < zc and zc < T
        integral = piece(q,c,arb(0),zc,False)+piece(q,c,zc,T,True)
        face, slope = -HEIGHT, arb(0)
        crease = 4*(B*B-zc*zc-HEIGHT*HEIGHT).sqrt()*(2*c*zc).atan()
    radius = B*V.cos()
    y = (radius*radius-face*face).sqrt()
    angle = (face/radius).acos()
    plates = 2*(radius*radius*angle-face*y)
    cap_edges = 4*(radius*angle*(T/B).acos()+y*(slope/(1+slope*slope).sqrt()).acos())
    return integral + plates + RHO*(crease+cap_edges) + 4*PI*RHO*RHO


def corridor_prices(q_left):
    limit, sn, cs = arb("1.115"), arb("1.70").sin(), arb("1.70").cos()
    x = q_left/B
    y = limit-sn + ((limit-sn)**2+2-limit**2-2*x*cs).sqrt()
    z2 = (limit-sn)*(limit+sn-2*y)
    s = (x/(1-z2).sqrt()).acos()
    a, r = arb("0.66"), arb("0.201")
    separation = (a*(1-z2).sqrt()+r*(1-a*a*z2).sqrt())*(s/a).sin()
    print("extra_sphere_y_z_longitude_outer_height",y,z2.sqrt(),s,separation)
    assert y > arb("0.975") and z2.sqrt() < arb("0.14")
    assert s < arb("1.7472") and separation > arb("0.404")
    # Without the corridor cut these two propagated feet force a short path.
    lat, angle, r = arb("0.34"), arb("1.753"), arb("0.20")
    foot = B*lat.cos()*angle.cos()
    chord = 2*lat.cos()*angle.sin()
    leg = a*lat.cos()*(PI-angle/a).tan()
    cells = 256
    cost = sum(2*leg/cells*r/(2*r-(r*r+(leg*i/cells)**2).sqrt())
               for i in range(1,cells+1))
    print("uncut_foot_x_chord_tangent_cost",foot,chord,leg,cost)
    assert foot > arb("-0.13811") and leg < r*arb(3).sqrt()
    assert chord > arb("1.85") and cost < arb("1.50")


def main():
    q_left, q_right = arb("-0.13816"), arb("-0.13811")
    qs = arb("-0.138135", "0.0000251")
    assert qs.contains(q_left) and qs.contains(q_right)
    corridor_prices(q_left)
    lower = whole_area(qs, arb(0))
    upper = whole_area(qs, arb("0.25"))
    top = whole_area(qs, arb("1.15"))
    eta = arb("0.001")
    loss = (1-(1-eta)**3)*4*PI/3*(B+2*RHO)**3/(2*RHO)
    print("uncut_top_area_and_trimming_loss",top,loss)
    assert top-loss > arb("10.96")
    longitudes = arb("-0.475").acos()
    print("whole_area_at_c_zero", lower)
    print("whole_area_at_c_quarter", upper)
    print("two_mark_lengths", marked_distance(q_left), marked_distance(q_right))
    print("largest_spherical_longitude", longitudes)
    assert lower < arb("10.90") and upper > arb("10.95")
    assert marked_distance(q_left) > arb("2.22803")
    assert marked_distance(q_right) < arb("2.22797")
    assert longitudes < arb("0.66")*PI-arb("0.007")
    assert 2*(arb("1.70").sin()**2+T*T).sqrt() > arb("2.40")


if __name__ == "__main__":
    main()
