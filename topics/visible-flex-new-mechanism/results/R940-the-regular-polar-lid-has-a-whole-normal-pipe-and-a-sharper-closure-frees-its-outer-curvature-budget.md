# The returned regular-polar lid has a continuous closed normal pipe, and a sharper closure frees the outer-profile curvature budget

The same returned upper lid now has a continuous directed geometry certificate:
\[
 |\kappa_i|<2.428958230,\qquad h<2.523364645,
\]
and its original outward closure has
\[
 \operatorname{reach}\ge .4,\qquad D<3.950863158.
\]
The certificate covers the smooth ODE-defined profile, the smooth coefficient
functions, the pole, and the complete outward closure.

There is also a useful change of closure. Keep this entire upper lid and use
outward shell radius \(7/20=.35\). A sharper cross-distance argument gives
\[
 \operatorname{reach}\ge .35,\qquad
 D<\frac{1731}{500}=3.462,\qquad .35-D/10>.0038.
\]
This is a different closed shell around the same upper graph. It does not
inherit a nonlinear bending or a common-metric certificate. More generally,
the same bound holds for the physical profile class below, with meridian
curvature allowed up to \(2.82\). This extra room is used in the next actual
outer-profile optimization.

## 1. Continuous enclosure of the returned upper graph

The exact input is the underlying smooth profile and the frozen decimal
coefficients in
[the actual regular-polar shooting result](R940-two-regular-polar-modes-match-a-positive-cut-target-inside-a-physically-constrained-high-excess-lid.md).
Its core is represented by the linear equation
\[
 r_{XX}=2a r_X+(X^2-A)r,\quad
 a^2=18/5,\quad A=7/5,\quad
 r(0)=51/100,\quad r_X(0)=(7/2)(51/100).
\]
With \(V=r_X\),
\[
 w=\lambda e^{-2aX}V,\qquad
 w_r=\lambda e^{-2aX}(X^2-A)r/V.
\]
The normal slope and its radial derivative then follow without numerical
differentiation.

The native proof uses 256-bit Arb arithmetic, degree-20 Taylor polynomials,
step \(1/32768\), whole-cell Gronwall tubes, and Taylor remainders evaluated
on those tubes. The two blend radii are also computed with validated steps.
Every smooth step and trigonometric coefficient is enclosed on its entire
cell. Near the flat ends of the step, the explicit exponential bound on its
derivative avoids a false singular interval.

The first attempt left a slope interval crossing one. This was an unresolved
interval enclosure, not a witnessed violation by the profile. The successful
attempt keeps the input unchanged and intersects the direct interval with
\[
 \nu(r_{\rm mid})+
 [-1,1]\sup_{\rm cell}|\nu_r|\,
 \sup_{\rm cell}|r-r_{\rm mid}|.
\]
The midpoint and the derivative interval are both validated. This removes
dependency between the many oscillatory summands.

The run encloses 2,719 control cells and performs 10,175 validated core steps,
including endpoint and midpoint steps. Its returned bounds are:

| Continuous quantity | Directed bound |
| --- | ---: |
| Maximum platform normal slope | \(<.9998473452117953\) |
| Maximum platform meridian curvature | \(<2.428958229720593\) |
| Maximum platform parallel curvature | \(<2.284291442483664\) |
| Maximum curvature of the entire upper graph | \(<2.428958229720593\) |
| Entire upper-graph height | \(<2.523364644224745\) |
| Entire upper-graph focal product at radius .4 | \(<.9715832918882371\) |
| Complete original-shell diameter | \(<3.950863157965069\) |
| Complete original-shell reach divided by diameter | \(>.1012436989100943\) |
| Complete original-shell reach minus one tenth diameter | \(>.0049136842034931\) |

The pole addition contributes at most \(21\cdot10^{-5}\) to the old
meridian-curvature bound outside the controlled platform. Its height cost
is less than \(10^{-7}\). The whole-profile rolling-circle lemma and the
outward-closure separation argument apply to the actual signed graph.
Thus these bounds are not merely focal estimates or finite pairs of feet.

## 2. A sharper diameter bound for a whole physical profile class

Use outer radius \(R=1\), shell radial rounding \(\eta=1/1000\), core shell
height \(H_0=1/100\), and shell normal radius \(\rho=7/20\).
Retain the original rising ramp with
\[
 K=12/5,\quad s=1/50,\quad \epsilon=1/1000,\quad p=199/200.
\]
The tiny positive pole addition is allowed. Let
\[
 c=s+p/K+\epsilon,\qquad
 d=499/500-p/K-\epsilon.
\]
Consider any smooth upper graph with:

* total height at most \(H=51/20=2.55\);
* normal slope at least \(19/20=.95\) throughout \([c,d]\);
* nonnegative normal slope after \(d\), and the original flat outer collar;
* continuous meridian-curvature magnitude at most \(141/50=2.82\).

These are properties of the full profile, not just of an optimization grid.
Since the slope vanishes at the pole, the parallel curvature obeys the same
bound. The upper normal pipe has radius \(\rho\), with focal product at most
\[
 \rho(141/50)=987/1000<1.
\]
The same outward shell gives a complete closed normal pipe.

It remains to price its actual cross-distance more carefully. For a point
at radius \(r\) and height \(u(r)\), its distance from the shell is at most
\[
 \rho+\sqrt{(r+R+\eta)^2+(u(r)+\rho+H_0)^2}.
\]
One must retain the relationship between \(r\) and \(u(r)\); replacing them
independently by \(R,H\) loses the needed margin.

For \(r\le c\), put \(x=(r-s-\epsilon)_+\). The unchanged rise gives
\[
 u(r)\le H-\frac{1-\sqrt{1-K^2x^2}}K .
\]
Writing \(Kx=\sin\phi\) bounds the vector inside the last square root by
the sum of a fixed vector and a circle vector of radius \(1/K\). Therefore
all these cross-distances are at most
\[
 \rho+\frac1K+
 \sqrt{(R+\eta+s+\epsilon)^2+
       (H+\rho+H_0-1/K)^2}
 =
 \frac{23}{30}+
 \sqrt{\left(\frac{511}{500}\right)^2+
       \left(\frac{187}{75}\right)^2}
 <\frac{1731}{500}.
\]
The final strict comparison is rational after squaring:
\[
 4043^2-\bigl(9\cdot511^2+400\cdot187^2\bigr)=8160>0.
\]

For \(c\le r\le d\), the rise alone has already used more than \(3/8\) of
height. Since \(d<.583\), the crude bound on this shorter interval is
\[
 \rho+\sqrt{1.584^2+2.535^2}<3.34.
\]
For \(r\ge d\), the platform additionally uses height at least
\[
 (d-c)\frac{19}{\sqrt{39}}
 >
 \frac{881}{6000}\frac{76}{25}.
\]
Consequently \(u(r)<1.73\) there, giving cross-distance less than
\[
 .35+\sqrt{2.001^2+2.09^2}<3.244.
\]
Top-to-top distances are at most \(\sqrt{4+2.55^2}<3.241\); shell-to-shell
distances are below \(2.703\). These cases prove \(D<3.462\) for the entire
closed reference class.

The already returned upper profile meets the platform lower bound as well.
The original core normal slope is at least .9948786. The absolute constant
coefficient and the four cosine/sine pair norms are respectively below
\[
 2.314,\quad2.754,\quad1.867,\quad.992,\quad1.006.
\]
Each inequality follows by squaring the exact stored decimal coefficients.
Their sum is 8.933, so the smooth envelope gives
\[
 \nu\ge .9948786-.005(8.933)=.9502136>.95.
\]
The validated height and curvature bounds above complete the hypotheses.

## 3. The actual full-field prices expose the next difficulty

The successful run also propagates the two actual regular fields from the
pole to the positive-slope cut. It normalizes each by the maximum of
\[
 |Y_j|=\sqrt{A_j^2+f_j^2},\qquad
 A_j=u_r(rf_{j,r}-j^2f_j)/(j^2-1).
\]
These are numerical prices of the whole cut fields; they are not
infinite-tail kernel estimates.

| Actual field quantity | \(j=2\) | \(j=3\) |
| --- | ---: | ---: |
| Unnormalized maximum full field | 164193.2495784 | 53368082.30968 |
| Radius attaining that sampled maximum | .9978126519505 | .5014191845703 |
| Normalized maximum height component | 1 | .947971514194 |
| Normalized maximum horizontal component | .651814115850 | .997868716820 |
| Normalized height at the outer cut | -1 | .947971514194 |
| Normalized horizontal component at the outer cut | \(2.88\,10^{-13}\) | \(1.24\,10^{-12}\) |
| Normalized unit-meridian first-derivative bound on the cut domain | 4.00876944 | 8.55043653 |
| Normalized unit-angular first-derivative maximum | 2.00438429 | 5.32566023 |

Thus merely joining a very thin flat tail would leave almost all of the
height amplitude to be removed there. If a true kernel vanishes at the
outer flat circle, its meridian derivative on a remaining segment of
length \(L_{\rm tail}\) must attain at least
\[
 |f_j(r_c)|/L_{\rm tail}.
\]
For an actual embedding with its outer circle fixed in the horizontal
plane, the same segment gives the exact distance bound
\[
 |F^z(r_c,\theta)|\le \sqrt{1+\varepsilon}\,L_{\rm tail}
\]
when the relative Gram error is at most \(\varepsilon\). A favorable
two-line residual by itself therefore does not pay the finite-amplitude
budget. This is not a universal exclusion of all nonlinear continuations;
it is a concrete reason to change the outer profile and localize the
actual modes before claiming a usable large-amplitude seed.

The next calculation retains the old returned coefficients in its baseline,
releases the real outer falling profile, preserves both positive-cut line
equalities, and directly minimizes both outer-field amplitudes. Its physical
constraints use the sharper complete-reference class above.

## 4. Actual source, input and outputs

Successful trigger **cacdd2d9f24cbd2d46ca14c19988f27ff76a8b14**.  
Actual run/job **48315338222 / 148343104472**.

Source
`scripts/r940_enclose_the_complete_regular_polar_lid_and_price_its_actual_two_cut_mode_fields.py`
at blob **f81cedc949b02c047b2ac32e555f10ff8a6e7202**.
Configuration
`computations/20261209-entire-regular-polar-reference-and-actual-mode-prices.json`
at blob **df97d7458c4bc56d5390ed6120d05e6a99f3096b**, SHA256
**eec3a91257c8e8d283de5e3108a76d05b7887500fe3fa6d19c6b085df4766a16**.
All original profile and shooting dependency blobs are checked in the native
receipt.

Artifact **16290813574**, 833,590 bytes, SHA256
**decab1f455b4c5844799fef1f016f5fd2bc88ff689e8c37ac1d62a2c1cf82468**.
Full cut-field NPZ: 831,273 bytes, SHA256
**ef74d0854bc54d36acce3da5c568c57cb76adf1f8442afd6ec337a8731505ba1**.
Summary SHA256:
**05ec60478d7cda2040dd6b78e892968aa6fb9811e804183cf6e523501a44bf75**.
Scientific runtime: 20.066858945 seconds.

The earlier unresolved interval run **48314425364 / 148339898475**,
trigger **16fecd06**, and artifact **16290357862** are retained. The
successful mean-value refinement changes the proof calculation, not the
profile. Neither run proves a nonlinear isometric family, a full
flat-tail kernel, or completion of the topic.
