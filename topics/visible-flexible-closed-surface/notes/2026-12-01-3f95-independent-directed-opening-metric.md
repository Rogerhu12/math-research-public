# Independent directed check of the actual R433 opening metric

This check consumes the original R395 metric at the exact retained cut
v_b=1261007895663739/2251799813685248, without a position-field NPZ.
It does not infer the second fundamental form of the actual 4788 archive.

The executable consumer is
[3f95_short_waist_r433_opening_volterra.cjs](../scripts/3f95_short_waist_r433_opening_volterra.cjs).
It uses the original constants R=28/25, a=3/4, c=5/4, d=9/200,
squared modal amplitude 1/320000, and the registered root enclosure
[-3883029695,-3883029692]/10^10. Every scalar operation is rounded outward
at denominator 2^112, including square roots and reciprocals.

## Actual independent recomputation

Root independently executed the complete 8192-panel consumer in the V8
runtime, separately from the originating agent. The exact executable
function body had SHA-256
16e5adb180d7e387d1347b1608e3fc0d3d6cc6826b7997f94ba9ddf5af0b60dc.
The repository executable adds CLI and recursion documentation but uses
the same coefficients and arithmetic. All five endpoint interval pairs
below agreed digit for digit.

The common denominator is 5192296858534827628530496329220096.

| Quantity | Lower numerator | Upper numerator |
| --- | ---: | ---: |
| P | 32139211727355021762098150344411865 | 32408475854403358150800366175918718 |
| Averaged P | 19300199165078846484808717236142154 | 19449689241583990976056611116002715 |
| f | 8352449609168937432194765957256233 | 8352503276870233011008823786296424 |
| f_s | 1116693292875601868086206447808135 | 1116998480466381964032348864573163 |
| K_g | 7374958868893263464390564936788276 | 7377410131760190718650323623029348 |

Thus, with outward decimal endpoints for readability,

- 1.6086232811283 < f < 1.6086336171517;
- .2150673051445 < f_s < .2151260821366;
- 1.4203654124225 < K_g < 1.4208375084783.

The decimal display is not the certificate: the integers above are.

## Why the Volterra propagation encloses the actual endpoint

The consumer propagates P and its positive F-weighted average together,
starting from P(0)=averaged P(0)=1. On each of the two original analytic
pieces, 4096 closed cells cover the full interval. Every cell checks A>=0,
positive width and 0<=F_left/F_right<1 before advancing.

Positivity gives P>=averaged P>=1 and monotonicity. If A<=A_max on a cell of
width h, its provisional P maximum is at most
P_left_upper/(1-h*A_max). The endpoint average is the convex combination
of its left value and a weighted mean of P across that same whole cell.
The consumer first encloses that average using the provisional P maximum,
then encloses the integral P increment using the resulting average interval.
It finally tightens the endpoint average using the enclosed P endpoint.
At the initial F=0 endpoint it uses this integral form, not division by F.

For g=E(v)dv^2+G(v)du^2, f=sqrt(G) and s is true meridian arclength.
The endpoint expressions are

f_s=G_v/(2 sqrt(EG)),

K_g=-G_vv/(2EG)+G_v^2/(4EG^2)+E_v G_v/(4E^2G).

These are evaluated on the propagated P and averaged P intervals, using
the same original formulas for the complete target.

## A necessary condition for an exact thick continuation

Suppose an actual C2 isometric immersion of this original fixed metric has
reach at least r=18399/50000=.36798. Its principal curvatures obey
|kappa_i|<=1/r. The Gauss equation gives
kappa_1*kappa_2=K_g>0, so the two principal curvatures have the same sign.
Their smaller absolute value is at least K_g*r. Every unit normal
curvature, being a Rayleigh quotient of this definite second form, obeys
the same lower bound.

Root separately checked the exact integer inequality

7374958868893263464390564936788276 * 18399 * 5000
>
2613 * 5192296858534827628530496329220096 * 50000.

Consequently every such normal curvature at the cut has absolute value
strictly greater than 2613/5000=.5226.

This is a necessary condition for an exact realization with the stated
tube radius. A small C0 metric defect alone does not bound its differentiated
Gauss curvature. Therefore this result is not an error floor for arbitrary
approximations, does not classify the unread actual 4788 second form, and
does not complete the closed-surface construction. The next physical test
uses that archive's actual six jets, with its actual first form for unit
normalization, before deciding whether that fixed entrance can be retained.
