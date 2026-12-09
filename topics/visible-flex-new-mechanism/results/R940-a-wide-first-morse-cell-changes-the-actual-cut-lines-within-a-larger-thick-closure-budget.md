# R940 — A wide first Morse cell changes the actual cut lines, while a larger installation circle still admits a thick closed reference

## 1. The new physical input and its actual numerical return

This input changes the reference surface. It retains the original nine-control
regular-polar lid through r_c=197/200=.985 and attaches the Morse sequence at
n=1, d_1=3. On this part of the original falling ramp,

\[
 \nu(r)=\frac{12}{5}\left(\frac{399}{400}-r\right),\qquad
 \nu(r_c)=\frac3{100},\qquad
 w_c=\frac{3/100}{\sqrt{1-(3/100)^2}}.
\]

The entry width is 1/10000. The Morse cells, physical scales, wide A_next²
joins through n=199 and the already fixed logarithmic deep joins are the
same literal definitions as in the previous tail results, now starting at
n=1. In particular

\[
 s_1=(r_c+10^{-4})/r_{i,1},\quad
 \lambda_1=w_c/(s_1V_{i,1}),\quad
 \lambda_n=\lambda_1\exp[-(n^{5/2}-1)].
\]

The new first two cells and every finite bridge have been computed anew;
the old finite-prefix enclosure has not been transferred. The n≥7
infinite-cone theorem remains applicable because all consecutive lambda
ratios and the deep construction are unchanged.

Actual run **48342426791 / J148440251075** used 220 decimal digits,
both 96- and 192-panel Magnus transfers, and the three terminal cone
values .8, .85, .9 at the inner endpoint of cell seven. The values below
are numerical results, not directed interval bounds.

| New physical quantity | Actual value |
| --- | ---: |
| First radial scale | 1.41880031245039825 |
| First lambda | .167346570973029938 |
| First cell outer radius | 1.41885300392387758 |
| Second cell outer radius | 1.44386310483094515 |
| Seventh cell outer radius | 1.44403035276476595 |
| Height through that endpoint | .0111032552850532123 |
| Sampled first-cell meridian curvature | .241002096829 |
| Sampled second-cell meridian curvature | .003129698694 |
| Sampled entry-bridge meridian curvature | 2.400025736185 |
| Sampled first wide-bridge meridian curvature | .076126051431 |

The true physical smooth joins give substantially different cut directions:

\[
 (p/f)_{j=2}\simeq-651.12395448712535,\qquad
 (p/f)_{j=3}\simeq-6.703956136260447.
\]

The 96-to-192-panel changes are about 2.76e-11 and 6.45e-15,
respectively. All three terminal cone inputs agree at the 70 printed
digits. Neither observation is an interval proof of the finite prefix.

The broad-head field calculation also warns against declaring the
localization problem solved. It propagates the same state through the
first three cells, including the exact physical cell maps. Relative to
unit cut height, the sampled full field maxima on these cells are about
287.1561 and 1.99180; both occur at the outer endpoint of the third cell.
The sampled meridian height derivative divided by the corresponding
head maximum is about 11.4493 and 58.3080. These are head samples only:
the interiors of the joins and cells four onward are not included.
They cannot be used as whole-tail derivative bounds. The regular pole
has not yet been matched to the changed cut lines.

## 2. A complete diameter and pipe budget for the wider input class

The following is an analytic geometric statement, independent of the
numerical values above.

Keep the original rising ramp, with K=12/5, s=1/50, epsilon=1/1000,
p=199/200, and retain its nonnegative tiny pole correction. Put

\[
 c=s+p/K+\epsilon,\qquad d=499/500-p/K-\epsilon .
\]

Let the upper radial graph extend to a flat collar at R=29/20=1.45.
Assume its entire smooth profile satisfies:

* height H≤51/20=2.55;
* nonnegative slope magnitude w and normal slope ν≥19/20 on [c,d];
* absolute meridian curvature at most 249/100=2.49;
* upper height u(r)≤1/50=.02 for r≥1.

Use the same outward closure, with radial rounding eta=1/1000,
core shell height H_0=1/100 and normal radius rho=2/5. The previously
proved whole-profile rolling-circle and outward-shell separation
arguments apply to this entire monotone graph. Its parallel curvature
also obeys the meridian bound since ν(0)=0. The focal product is at most
(2/5)(249/100)=.996<1. Consequently the complete connected C² closed
reference has reach at least 2/5.

Its diameter is less than 1931/500=3.862. To verify the claim, separate
upper-upper, shell-shell and upper-shell distances. The first two obey

\[
 D_{tt}\le\sqrt{4R^2+H^2}
       =\sqrt{1193/80}<1931/500,\qquad D_{ss}<3.703 .
\]

The first squared margin is 159/62500. The shell bound follows because
2rho=.8 and
2.903²-[2.902²+.01²]=.005705>0.

For an upper point at radius r and height u(r), the cross-distance is at
most

\[
 \rho+\sqrt{(r+R+\eta)^2+(u(r)+\rho+H_0)^2}.
\]

For r≤c, the unchanged rising ramp gives the circle-vector bound

\[
 D_{ts}\le\frac{49}{60}
 +\sqrt{(184/125)^2+(763/300)^2}<3.756.
\]

After bringing the square-root comparison to denominator 1500, its
strict squared numerator is
4409²-2208²-3815²=9792>0.
For c≤r≤d<.583, the rise has already consumed more than 3/8 of
height. Thus D_ts<.4+sqrt(2.034²+2.585²)<3.690.
For d≤r≤1, the additional platform drop
(d-c)19/sqrt(39) gives u(r)<1.73 and
D_ts≤.4+sqrt(2.451²+2.14²)<3.654.
Finally r≥1 gives
D_ts≤.4+sqrt(2.901²+.43²)<3.333.
All cross-distance bounds are smaller than the upper-upper bound.

Therefore this entire class satisfies

\[
 \operatorname{reach}\ge.4,\quad D_0<3.862,\quad
 .4-D_0/10>.0138 .
\]

These hypotheses will have to be verified continuously for any new
member. The actual first-cell computation in Section 1 has favorable
samples but has not yet supplied that verification.

## 3. What is retained and what changes next

The original whole regular-polar lid already has the directed
curvature bound 2.428958230, height bound 2.523364645, and platform
normal slope greater than .95. If the new tail is proved to have
w≤.04 and endpoint below1.45, its added height is at most
.04(1.45-.985)=.0186. This suffices both for H<2.55 and for
u(r)<.02 at r≥1. The remaining geometric tasks are the actual first
two cells, entry bridge, first two wide joins, and the uniform remainder.
The old thin-tail whole-geometry certificate is not substituted for them.

The field prices separately require a stable backward price of the
entire finite prefix. If the later narrow cells remain expensive, the
finite joins and their positive slopes may be changed before n=7,
while retaining the already proved infinite continuation from a later
matching cell. Such a changed input must receive new actual transfers,
geometry and field prices. No nonlinear family or common fixed metric
is claimed here.

## 4. Reproducibility

Trigger **097ecab767ff5f3088246a60a6c8e529f88f0bc1**.
New source
**9a9768db454dfa9b63258f96d843c0efa9fcd5d6**:
scripts/r940_compute_the_wide_first_morse_cell_and_its_actual_physical_tail.py.
Configuration
**4557101185fcb51a652e6777366e8e275bd0e55a**:
computations/20261209-wide-first-morse-cell-and-actual-physical-tail.json,
SHA256 **71619cb20b455c3712155d9b1830e166c33fd93ebf8395e7dd1ba20e1fffd030**.
The old executable definitions are pinned at
**0ab8554d147dec75ac32edea1d629ada6a85736f**.

Artifact **16304146298**, 9,863 bytes, SHA256
**eee1dd81a01f685cb30dac5cfecbd77ea54f56b9b1b1ed1dcd3696353a389cad**.
The complete numerical report is 30,081 bytes, SHA256
**bf53bd3cc792be88df662a4b1b2f4e26800fa443932470733205e2de80c3b151**.
Actual scientific runtime: **35.65745726 seconds**.


## 5. The same wide head now has a complete continuous geometry certificate

The missing continuous checks in Section 3 have now passed on the same
physical input, without changing its cells or joins. The new directed
run is **48345137642 / J148450018643**. It proves

\[
 R_\infty<1.444237927,\quad
 0<w<.04,\quad
 \Delta h<.018369518,\quad
 H_{\mathrm{new}}<2.541734163.
\]

The whole new upper graph has absolute principal curvature below
**2.428958230**. The entry curvature is below 2.400041253, and the
two exceptional wide joins have |w_r| below .505969468 and
.001153316. Thus the class proved in Section 2 applies to this actual
new reference:

\[
 \boxed{\operatorname{reach}\ge .4,\qquad D_0<3.862.}
\]

This is a complete closed reference certificate. It is not a matched
regular-pole kernel or an isometric motion.

### Directed method and coverage

The signed hypergeometric series now permits -1<a with b>a>−1 and b>0,
instead of assuming the positive-term small-z case used by the old thin
prefix. At every call, 0≤z<6 and N=320. After that index the absolute
term ratio is at most z/(N+2). The explicit geometric-series remainder
encloses the entire tail, including the first negative term when a<0.
All exact radius fundamental solutions have Wronskian one.

For the first two positive/initial-negative wells, a degree-20 Taylor
scheme covers every X interval of width at most1/128, using 2,048-bit
Arb arithmetic. On each interval, a whole linear-ODE Gronwall tube
encloses r and V. Taylor coefficients evaluated on that tube give the
Lagrange remainder. The entire polynomial interval, not just its
endpoint, is used to certify positivity and |lambda rho r/V|.
The two wells require **1,184 and 4,156** cells. The computed right
endpoint enclosures contain exactly r=1 and V=.01 A^5.

The entire long negative ramp uses rho in [−B,0], r≤r_o and
V≥.01 A^5. Its derivative bound is lambda B r_o/(.01 A^5).
The first whole cell has |w_r|<.245451256 and w<.037407581;
the second has |w_r|<.003178959 and w<.000020751.

At the entry, the original affine normal slope is exact. The other germ
has an analytic disk of radius7/4 in its scaled radial coordinate.
Its degree-160 expansion has whole real value error below7.803e−41
and physical derivative error below1.267e−34. Derivatives of the
discarded Cauchy tail are bounded by
M R^(−N−1)[(N+1)/(1−1/R)+(1/R)/(1−1/R)^2].
Both real germs and the smooth step are enclosed on **4,096 complete
entry intervals**. This is the source of the continuous entry bound,
not an extrapolation from the earlier 192-panel samples.

For the two exceptional wide joins, the left negative-potential germ
satisfies

\[
 V_o\le V(r)\le
 \sqrt{V_o^2+B\,\Delta r(2r_o+\Delta r)}.
\]

For the right germ, a first-exit argument on
[X_i−delta,X_i] uses delta=.1 and .01, respectively.
With rho_* the explicit absolute negative-potential bound, put
V_*=V_i−rho_*r_i delta. Both V_*>0 and
delta V_*>A_next² hold strictly. They enclose the entire required
right radial extension. The smooth blend obeys

\[
 |w_r|\le\max(|w_{L,r}|,|w_{R,r}|)
       +5\sup|w_R-w_L|/\ell .
\]

The rest of the tail begins at the unchanged n=3 Morse model.
Its exact new lambda is below7.726e−8. The already proved uniform
n≥3 hypotheses and the literal deep joins apply with these new
scales. The radius product and scalar derivative estimates are
evaluated with the actual new cell-three entry. They give the
displayed finite R_infinity and a remaining-wide-join derivative
below1e−5. No infinite number of finite samples is invoked.

Finally the conservative height bound is .04(R_infinity−.985);
adding it to the old directed upper-graph height still gives H<2.55.
For every r≥1, the remaining upper height is below.02.
The unchanged platform lower slope and rising-ramp inequalities
complete every hypothesis of Section2.

### Actual certificate receipt

Trigger **a8fc16eaf4ea3b3419ccf3217dfafcd547637f15**.
Source
**6a9814c8332d89e3e361e03bb3d5e5d9ddab9cca**:
scripts/r940_enclose_the_wide_first_morse_head_and_its_entire_thick_reference.py.
Input
**875742a35bd247ea0d380b37a3b1108cd0bd79d1**:
computations/20261209-directed-wide-first-morse-head-and-entire-thick-reference.json,
SHA256 **f5753e3ff832dd7fbb281c1928552457cead55c003321fd603a25e3ad6f53b8e**.
The directed Morse definitions are pinned at
**6cb1d9e3bab786a3d614b7ab0063cf363d54e171**.

Artifact **16306201118**, 11,930 bytes, SHA256
**3c99186d3e411dce851b154473d1fa713d8ff0c64c3491f662275e659742261b**.
The complete certificate report is 50,030 bytes, SHA256
**139e660f56a879273ade73c9d1bd46f7b34999fbd1372b047317f0a37336b2a2**.
Actual scientific runtime: **3.893512973 seconds**.
