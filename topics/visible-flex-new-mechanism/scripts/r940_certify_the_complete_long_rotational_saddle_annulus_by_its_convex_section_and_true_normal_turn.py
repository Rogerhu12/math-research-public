"""Directed full-domain thickness test for the two long, common-metric Cauchy shoulders."""
import json
import sys
from pathlib import Path
from flint import arb, ctx

ctx.prec = 144
out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
c = arb(3)/25
edge = arb(43)/100
d0 = c*edge
r = arb(118)/125
rc = 1/(1+arb(4)/25*(arb(10)/13)**5)

def first(v):
    j, derivative, term = arb(1), arb(0), arb(1)
    for n in range(1, 15):
        term *= c*c*v**4/((4*n)*(4*n-1))
        j += term
        if v != 0:
            derivative += 4*n*term/v
    # For 0<=v<=.43 every successive term and derivative ratio is below .001.
    return j+arb(0, '1e-54'), derivative+arb(0, '1e-53')

jc, jp = first(edge)

def radial(i):
    v = arb(i)/10000
    if i <= 4300:
        j, derivative = first(v)
        d = c*v
        a = c*v*v/2
    else:
        t = d0*(v-edge)
        j = jc*t.cosh()+jp*t.sinh()/d0
        derivative = jc*d0*t.sinh()+jp*t.cosh()
        d = d0
        a = c*edge*edge/2+d0*(v-edge)
    z = 300*j/(1-(300*derivative)**2).sqrt()
    return j, z, d*d*z, a

results = {}
h = arb(1)/10000
theta = arb(0)
tangent_speed = arb(0)
tangent = arb(0)
vertical = arb(0)
for i in range(1, 11001):
    j, z, m, a = radial(i)
    theta += h*m
    tangent_speed += h*m*a
    tangent += h*tangent_speed
    vertical += h*(1-theta.cos())
    if i not in (10000, 10500, 11000):
        continue
    assert theta+a < arb.pi()/2
    assert r+tangent < rc
    longest_arc = 2*rc*((r+tangent)/rc).asin()
    near_path = j*((2*r+(4*tangent*tangent+vertical*vertical).sqrt())**2
                   +longest_arc**2-4*(r+tangent)**2).sqrt()
    assert max(float(1/rc),float(m)) < 1/float(r)
    assert 1/rc < 1/r and m < 1/r and near_path < arb.pi()*r
    result = dict(zip(('J','Riemann_upper','max_negative_curvature','max_positive_curvature',
                       'meridian_turn','angular_frame_turn','horizontal_tangential_drift',
                       'vertical_clock_defect','maximum_waist_arc','maximum_near_intrinsic_path'),
                      map(str,(j,z,m,1/rc,theta,a,tangent,vertical,longest_arc,near_path))))
    results[str(i/10000)] = result
    print('full common metric strip at width',i/10000,result,flush=True)
(out/'directed-entire-long-negative-curvature-shoulders.json').write_text(json.dumps(results,indent=2))
