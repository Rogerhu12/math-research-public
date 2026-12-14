"""Directed scalar comparisons for the complete moving spherical disk."""
from flint import arb, ctx
ctx.prec=192


def q(x):
    return arb(x)/1000


a=q(740)
v=q(1350)
d=a*v.cos()/(1-a*a*v.sin()**2).sqrt()
area=q(1870)*q(1015).sin()/arb.pi()
mark=q(2045).sin()-a*(q(2045)/a).sin()
regions=((q(1880),q(1020)),(q(2055),q(480)))
prices=[]
for i,(s,v1) in enumerate(regions):
    for t,v2 in regions[i:]:
        prices.append(a*(v1.cos()*v2.cos()).sqrt()*((s+t)/(2*a)).sin())
r=q(205)
path=2*q(220)*(r/q(220)).asin()
print('MAJORITY_CAP',dict(principal_radius_lower=str(d.lower()),
    initial_fraction_lower=str(area.lower()),marked_change_lower=str(mark.lower()),
    wrapped_chord_half_lower=[str(b.lower()) for b in prices],
    short_path_upper=str(path.upper())),flush=True)
assert d>q(233) and area>q(505) and mark>q(610)
assert min(float(x.lower()) for x in prices)>.215 and all(x>q(215) for x in prices)
assert path<q(530) and (q(1350)-q(1020))*2>path
