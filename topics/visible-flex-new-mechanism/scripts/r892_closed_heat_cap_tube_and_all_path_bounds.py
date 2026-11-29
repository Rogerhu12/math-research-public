"""Continuous four-component cap bounds for both thermal directions and the R891 basis."""
from fractions import Fraction as Q
from r891_separator_open_geometry_certificate import tube as previous_tube
from r892_physical_heat_support_and_whole_cap_shape import EXTRA


def halves(row):
    left, right = [row[0]], [row[-1]]
    while len(row)>1:
        row = [(x+y)/2 for x,y in zip(row[:-1],row[1:],strict=True)]
        left.append(row[0])
        right.append(row[-1])
    return left, right[::-1]


def bernstein_bound(row):
    cells = [row]
    for _ in range(4):
        cells = [half for cell in cells for half in halves(cell)]
    return max(abs(v) for cell in cells for v in cell)


def derivative(row):
    n = len(row)-1
    return [n*(y-x) for x,y in zip(row[:-1],row[1:],strict=True)]


def column_bounds():
    # Enclose the literal constants as well as their stated decimal values.
    width, c, r = Q(1,2**19), Q(1,4), Q(11,100)
    onset, den = Q(99,10**6), Q(19,100)
    scale = den*onset**3
    f, p, h = width**5/scale, 5*width**4/scale, 20*width**3/scale
    # Angular enclosures |A|, |A+A''| <= 1,2 and |R|,|R'|,|R''| <= 1,1,2.
    h0 = (1+c)*f+r*(c*p)**2/2
    h1 = (1+c)*p
    h2 = (1+c)*h
    hr = (2+3*c)*f+3*r*(c*p)**2/2
    neck = (h0,h1+6*h0/width,h2+12*h1/width+108*h0/width**2,hr)
    row = [Q(0)]*11
    row[6] = Q(1,210) # x**6*(1-x)**4 exactly in degree ten.
    b0 = bernstein_bound(row)
    b1 = bernstein_bound(derivative(row))/Q(43,100)
    b2 = bernstein_bound(derivative(derivative(row)))/Q(43,100)**2
    amount=max(Q(1,10),Q.from_float(.1))
    body = tuple(amount*x for x in ((1+c)*b0,(1+c)*b1,(1+c)*b2,(2+3*c)*b0))
    return neck,body


def tube(labs,q,basis):
    old = previous_tube(labs,q,basis)
    costs = list(map(Q,old["exact_support_bounds"]))
    bounds = list(map(Q,old["limits"]))
    qs = {tuple(k):Q.from_float(float(v)) for k,v in zip(labs,q,strict=True)}
    columns = column_bounds()
    for key, norms in zip(EXTRA,columns,strict=True):
        costs = [x+abs(qs.get(key,0))*n for x,n in zip(costs,norms,strict=True)]
    checks=[a<b for a,b in zip(costs,bounds,strict=True)]
    h,ht,_,_=costs
    sep=Q(689,1000)-h-Q(105,1000)*ht
    horizontal=max(Q(0),2*sep-Q(777,1000))
    route=horizontal**2+Q(545,1000)**2
    old.update(
        exact_support_bounds=list(map(str,costs)), passed_by_component=checks, strict=all(checks),
        separator_support_about_moving_center=str(sep),minimum_horizontal_variation=str(horizontal),
        every_route_squared_lower=str(route),
        all_paths_longer_than_far_chord_if_regular=route>Q(old["far_chord_squared_upper"]),
        exact_thermal_amplitudes=[str(qs.get(key,0)) for key in EXTRA],
        exact_thermal_column_bounds=[list(map(str,c)) for c in columns],
        material_error_certified=False)
    return old
