# R940 — The wide head's first nine-control polar match fails, and a larger proven height budget permits a changed continuation

## Actual returned mismatch

The complete wide d1=3 reference has its own directed geometry
certificate, but its two new cut directions still need a regular pole.
Run **48351392924 / J148472627959** varied the original nine physical
platform controls, starting from their actual original returned values.

The target directions were −651.12395448712535 and−6.703956136260447.
The old removed fall contributes .000187574508949 to height;
the new tail was charged its directed upper bound .018369518 throughout
the optimization.

The actual 768-,1536-,3072-panel stages took106,8,6 iterations.
All ended with the optimizer's “positive directional derivative”
message. No true-ODE correction was accepted. The final independent
normalized modal residual is

\[
 (\mathcal R_2,\mathcal R_3)
 =( .7607085274379228,\,-.2342780898017558).
\]

This is a failed match, not a small residual. The independently
propagated cut p/f values are3.955289434929 and29.32831260401.
The full cut fields still peak at the cut, with normalized cut
heights approximately−.999999900 and.997104412.

The numerical physical budget is active: the conservative height is
2.549999999884694. The independent profile grid finds
nu_max=.9998500433312 and maximum meridian curvature2.480477925236.
Those slightly exceed the working limits.99985 and2.48 even though
the working sample gate printed true. The stored flag is therefore
not described as a continuous physical certificate.
The platform minimum is.9507700481583.

The exact final nine controls, which seed the changed continuation,
are:

    [-3.1850207289633277, -2.535055582944874, 1.2476790621447154,
    2.7418583384351827, 0.18340143255356678, 0.5276673594532589,
    -0.5713792577327229, -0.6032900240161322, -0.2011395139624163]

## A larger admissible complete closure class

The previous H≤2.55 class was sufficient but was not the full height
budget of this new installation circle. The same complete geometric
argument proves the following larger class.

Retain the original rising ramp and the platform conditionnu≥.95.
Use outer circle R≤1.47, shell normal radiusrho=.4, radial rounding
eta=.001 and core shell heightH_0=.01. Require on the entire smooth
upper graph

\[
 H\le2.7,\quad w\ge0,\quad |\nu_r|\le2.49,\quad
 u(r)\le.02\quad(r\ge1).
\]

The existing rolling-circle/outward-shell proof then gives reach≥.4,
since rho·2.49=.996<1. The entire closed diameter satisfies

\[
 \boxed{D_0<3.992,\qquad .4-D_0/10>.0008.}
\]

Here is the complete distance check. Upper-upper distances are at most

\[
 \sqrt{4(1.47)^2+2.7^2}=\sqrt{15.9336}<3.992,
\]

with exact squared margin.002464. Shell-shell distances are below3.743.
For upper-shell distances, the same four radial regions as in the
wide-head result give:

| Upper radius | Complete cross-distance bound |
| --- | ---: |
| r≤c | 49/60+sqrt((373/250)²+(202/75)²)<3.896 |
| c≤r≤d<.583 | .4+sqrt(2.054²+2.735²)<3.821 |
| d≤r≤1 | .4+sqrt(2.471²+2.29²)<3.769 |
| 1≤r≤R | .4+sqrt(2.941²+.43²)<3.373 |

The first comparison has exact squared numerator
4619²−2238²−4040²=4917>0.
In the third row, the unchanged rising ramp consumes more than3/8,
and the platform consumes at least
(881/6000)19/sqrt(39)>(881/6000)(76/25).
Thus u<1.88, as used in that row. The other inequalities follow by
squaring their positive rational sides. All are below3.992.

For the already used R=1.45 circle, the same assumptions give the
stronger D_0<3.963. The larger1.47 bound is useful for a finite head
whose explicitly changed bridges need slightly more radial room.
Neither class asserts that an untested profile satisfies its
continuous hypotheses.

## Changed continuation

The next input keeps the actual wide tail and the actual failed
nine coefficients, adds two radial Fourier frequencies with zero
initial coefficients, and allows thirteen genuine platform controls.
Its working height is2.699, below the new continuous class cap2.7;
its working meridian limit is2.485, below the class cap2.49.
The normal-slope ceiling is.99999. This changes the physical search
space and budget, rather than replaying the failed nine-control
optimization.

The next run must retain its actual controls, independent profile
extrema and true forward cut directions. A future numerical match
still needs a directed root, continuous changed-lid geometry,
whole-tail field costs, the all-angular inverse and the nonlinear
fixed-metric construction.

## Actual first-run receipt

Trigger **ed077bc366969ed6ffdde030a20a4616600aa410**.
Source
scripts/r940_match_the_actual_wide_morse_head_on_the_regular_polar_lid.py,
blob **87bd8e216c5f93530d4ef0c4a6a52b1df464903b**.
Input
computations/20261209-actual-wide-morse-head-regular-polar-matching.json,
blob **6a3ccb5f2f66fbd4124970d2c4750e47f6b24b4e**,
SHA256 **f4e8339041285c0ddc88f88e66d2acf70562b9e2a1ac6fc6fe10b882e1e728e3**.

Artifact **16307397883**,945,045 bytes, SHA256
**27c9f66d8ebf8d672f5157ee2c21f6d8197c7ff53eb486e77fd53e4407965691**.
Summary SHA256:
**717b168be6b90db03e5e75fb229d2f6c9032e87e22ea9ea4c003b40076700ec1**.
Actual NPZ:941,455 bytes, SHA256
**0ad94696272f1c4eb52b7bac8dc47bd6445fe08c6f002412803e39b2fc24a477**.
Scientific runtime:38.446302031 seconds.
