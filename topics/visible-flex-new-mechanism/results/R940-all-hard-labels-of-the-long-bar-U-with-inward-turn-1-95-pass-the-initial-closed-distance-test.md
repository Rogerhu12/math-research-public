# All hard labels on a long middle bar with inward-pointing ends

**Proved.** In the [moving U with a middle ring](R940-a-rigid-transverse-annulus-and-a-plane-of-independent-end-translations-on-the-tall-U.md), let each arm turn through $1.95$ radians and retain a straight central span of at least $2.58$. There are smooth closed carriers with
$$
 D_0<9.97,\qquad \inf_t \operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.014,\qquad \delta_{\rm E}>1.06.
$$
The exact common region includes the complete two end caps, a full central annulus, and longitudinal walls on **both** sides reaching transverse arclength $.10$ to each side of the plane. The central annulus in this assertion may be narrow. For any chosen $\epsilon>0$, all those hard labels simultaneously satisfy
$$
                 |X_t(i)-X_t(j)|\le(1+\epsilon)d_{G_0}(i,j)
$$
for **all** times, with the actual initial metric and the distance on the complete closed body. This permits a loss smaller than the one-ppm chord budget. The limiting piecewise smooth model has no loss. We do not have the common metric on the four open disks.

### Dimensions and normal geometry

Take
$$
 \delta=1.95,\quad B=2.24,\quad b=1.01,\quad H=1.30,\quad
 E=1.24,\quad P=1.29,\quad L=2.20,\qquad h=.10 .
$$
On the right half in the axis plane, start at zero along the positive horizontal, use a straight length $c=P+tL$, a circular turn of radius $B$ through $\delta$, and a straight length $P+E+L-c$. Reflect in the vertical axis for the left half. The height $y$ is orthogonal to this plane. Use the tall U section of radius $b$ extruded over $[-H,H]$. Let $\ell=E+L$, $r=B-b$, $R=B+b$.

Write $C=(C_x,C_z)$ for the initial endpoint on the right. Its coordinates are
$$
 C_x=P+B\sin\delta+\ell\cos\delta>2.097,\qquad
 C_z=B(1-\cos\delta)+\ell\sin\delta .
$$
At the initial time the axis lies in the convex hull of the two disks of radius $B$ centered at $(\pm P,B)$ and the two endpoints. The diameter of the hull is at most
$$
 \max(2(P+B),\,2C_x,\,B+\sqrt{(P+C_x)^2+(C_z-B)^2})<7.501 .
$$
Extrusion and the remaining radius cost at most $\sqrt{7.501^2+4H^2}+2b<9.96$ in total. The horizontal increase in half separation of the end marks is $L(1-\cos\delta)>3.014$. The terminal separation of the two outer marks on the end rims is above $12.10$.

Here is a normal check allowing the total turning to exceed $\pi$. In one half, with a straight continuation at the far end, two different signed planar offsets of the axis at different stations cannot meet for absolute offset through $2.02$. Indeed project the chord onto the unit tangent of the mean of the two turning angles. For angular difference $d\le\delta<\pi$, subtracting the two offsets costs at most $4.04\sin(d/2)$, whereas the axis chord contributes at least $2B\sin(d/2)$ by integration. At zero angular difference the chord is a nonzero straight segment. The same inequality works with a slightly smaller curvature radius than $B$. It gives disjoint normal disks in space too, by projection. On the circular turn the horizontal position of every such offset exceeds $P+(B-2.02)\sin\alpha$ or equals this lower bound, with $\alpha$ the turning angle. On the last straight it is at least $C_x-2.02$ since the end moves rightward. The round cap and its offsets stay within distance $b+1.004+o(1)$ of that end. Thus all these coordinates remain strictly on their own side of the mirror, except for the common central section. For the forward cone at the last station use the [open-end argument for this same axis](R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md). A chord arriving with negative terminal tangent projection has normal displacement at least twice the curvature radius bound, and otherwise the additional forward offset only increases distance. The radial and axial cap argument of [the tall U construction](R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md) now applies with room through radius $1.004$. The initial straight across the mirror and the position margins keep the check valid on smoothing.

Exactly as in the linked U construction one can smooth and put a small positive curvature background along the active region, preserving common germs of the end and middle portions. The two planar position corrections on interior subarcs of the bend have independent normal directions, so the terminal positions can retain their exact affine variation. All these changes have arbitrarily small first-jet effect on the axis and the curvature is bounded by $1/2.23$. The almost vertical stretch and [scaled wall insertion](R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md) use strict local curvature and distant normal margins, available here since the limiting absolute curvatures are bounded by $\max(1/b,1/r)$. Choose the stretch after the smoothing. They yield the smooth geometric bounds above, an isometric inner wall with negative-curvature interior, a flat outer wall through the moving parts, and common rigid end and center germs. Shrinking the designated widths at the ends and center is allowed.

## Common coordinates for the chord tests

We work first with the ideal initial metric. As in the [earlier four-side comparison](R940-all-four-hard-sides-of-one-raised-U-quarter-pass-the-full-initial-distance-test-through-every-phase.md) call the end rim $V$, the middle ring $M$, and the inner and outer walls $I,O$. Use transverse arclength $w$ on the upper half from the outer plane point to the inner plane point and reflect for the other half. Set
$$
 W=2H+\pi b,\quad \theta(w)=\max(0,\min(\pi,(w-H)/b)),\quad
 \rho(w)=B+b\cos\theta(w),\quad
 Y(w)=\min(w,H,W-w)+b\sin\theta(w).
$$
The initial quarter metric in each straight is a product, and in the bend is $dw^2+\rho(w)^2d\alpha^2$. The walls end at height $|y|=h$. The outer and inner longitudinal lengths are $M_o=P+\ell+R\delta$ and $M_i=P+\ell+r\delta$.

At fixed $c=P+tL$, points along the outer or inner profile, measured at arclength $m$ **from the middle**, have plane coordinates
$$
 \begin{aligned}
 d&=\min(c,m),\quad \gamma=\min(\delta,(m-d)/S),\quad e=m-d-S\gamma,\\
 Z_S(m,c)&=(d+S\sin\gamma+e\cos\delta,\quad B-S\cos\gamma+e\sin\delta),
 \end{aligned}                                                        \tag{1}
$$
with $S=R$ or $r$. The target transverse coordinates on $M$ have plane position $(0,B-\rho(v))$ and height $\pm Y(v)$. All longitudinal labels on the rigid $V$ have the same planar translation. Between a point on $V$ and one on $M$ the largest chord thus occurs at $c=P$ or $c=P+L$.

We compare the costs of paths inside this half of the limiting sphere with the corresponding target chords. It suffices to include the full transverse circle with both signs. For arbitrary excursions outside the half, cut at the first and last visits to the three rigid sections of the full body. A path between different sections must make the respective complete crossings, and any further portion between two points of one rigid piece costs at least their unchanged chord. Points in either end cap use that same argument as far as the rim. This gives the full closed comparison by the triangle inequality.

## Three compact grid comparisons

The [single program](../scripts/r940_check_the_four_sides_of_the_inward_U_turning_through_1_95_radians.js) evaluates the following bounds. Details of its arithmetic are given below.

**Rim to middle.** Take $u,v$ on $V,M$ and use their unsigned transverse arclengths. At the terminal time the chord is the norm of
$$
 (P+L+\rho(u)\sin\delta+E\cos\delta,\quad
       \rho(v)-\rho(u)\cos\delta+E\sin\delta,\quad Y(u)\mp Y(v)).
$$
On the initial path each straight contributes its full longitudinal length and the bend contributes at least $\delta\rho(q)$ if $q$ is the largest unsigned transverse arclength visited. The transverse variation is at least $2q-u-v$ for the same signs. For opposite signs the path visits zero or $W$ in these unsigned coordinates. In the first case use $2q-|u-v|$, and in the second use $q=W$ and $2W-u-v$. Combine the two contributions by Euclidean norm. The grid uses 96 equal intervals for each of $u,v,q$ on $[0,W]$. Rounding to nearest preserves $q\ge\max(u,v)$. The gap costs at most
$$
        (4+\sqrt{4+\delta^2})W/(2\cdot96)<.205
$$
in rounding, by the unit speeds of the endpoint labels and $|\rho'|\le1$. The table gap exceeds $.462$.

**Opposite walls.** The initial metric dominates the product of transverse arclength and inner longitudinal arclength. For outer and inner marks at distances $m,n$ from the middle, compare
$$
 \sqrt{(m-2b\min(\delta,(m-P)_+/R)-n)^2+(W-2h)^2}
       \quad\text{with}\quad
 \sqrt{|Z_R(m,c)-Z_r(n,c)|^2+4h^2}.
$$
The first expression is a lower bound and the second an upper bound. The grid has 320 intervals each in $m,n,c$, over their complete ranges. Both expressions are 1-Lipschitz per material label. The derivative in $c$ of the difference of the two positions is a difference of two unit tangents, so the third rounding costs at most $L/320$. The combined loss is at most $(M_o+M_i+L)/320<.064$, against a table gap above $.0795$.

**One wall.** Within the inner wall the minimum longitudinal coefficient already suffices for all pairs. For two outer marks ordered by $m_1\le m_2$, any path staying on the flat outer face pays the required product distance. Otherwise let $\beta$ be its greatest unsigned transverse angle. With $\alpha_i=\min(\delta,(m_i-P)_+/R)$, use the norm of
$$
 \big(m_2-m_1-b(1-\cos\beta)(\alpha_2-\alpha_1),\quad 2(H-h+b\beta)\big)
$$
as lower bound. The first entry integrates the minimum longitudinal coefficient on the axial range, the second the required transverse excursion. The target upper bound uses the larger of the two endpoint-time plane distances in (1), with $2h$ for the height difference. To see sufficiency of those two times, consider the tangent-angle interval swept between the two marks. If both are in the turn, or both in a single straight, chord length is constant there. For a straight followed by a partial turn the squared chord, as a function of the turned angle $\gamma$ at fixed total length, has derivative $-2R d(1-\cos\gamma)$ with $d$ the remaining straight length. The same holds in reverse order. Thus for an interval entering the turn the length increases as the turn moves later, and for an interval leaving the turn it decreases. Where it spans the whole turn the squared chord is convex in the split of the two straight lengths. In order of increasing $c$ these regimes move from leaving the turn through the constant or convex regime to entering it. The maximum is at one of the endpoints. Use 96 intervals each on $[0,M_o]$ twice and $[0,\pi]$ once. The combined rounding loss is at most
$$
       \frac{4M_o+b\sqrt{4+\delta^2}\,\pi}{192}<.278
$$
against a table gap above $.582$.

## Inner wall to either rim

Use $m$ from the chosen rim along the inner offset and let the transverse point there be at angular distance $\beta$ from that inner side. Put $z=1-\cos\beta$ and $\sigma=b z$. With transverse circle distance $d_{\rm tr}$ and height difference $a$ from the inner mark, the direct expansion on the round part gives
$$
 d_{\rm tr}^2-a^2-\sigma^2
 \ge 2b(H-h)(\beta-\sin\beta)+b^2(\beta^2-2z).
$$
On the same flat face both sides are zero. On the opposite face $\beta=\pi$, $d_{\rm tr}\ge H-h+\pi b$ and $|a|\le H+h$, so allow a subtraction of $4Hh$ there. The last $b^2$ term alone pays this subtraction.

The travel from the selected inner corner to the wall point consists of a straight $d$, a turn $\gamma$ at radius $r$, and a possible last straight $e$ only for $\gamma=\delta$. Set $x=1-\cos\gamma$. The plane travel in initial tangent and turning normal coordinates is
$$
    (d+r\sin\gamma+e\cos\gamma,\quad rx+e\sin\gamma).
$$
The transverse mark increases the second component in the chord by $\sigma$. Subtract the squared chord from the product lower bound $m^2+d_{\rm tr}^2$. For $e=0$ the result is at least
$$
 2dr(\gamma-\sin\gamma)+r^2(\gamma^2-2x)
     +2b(H-h)(\beta-\sin\beta)-2rbxz .
$$
If $\gamma>0$, $d\ge\min(E,P)=1.24$ and $d(H-h)>rb$. Apply $s-\sin s\ge(1-\cos s)^2/2$ by differentiation and complete the square. For $e>0$ the extra expression is
$$
 2e[d(1-\cos\delta)+r(\delta-\sin\delta)-\sigma\sin\delta]\ge0
$$
since $\sigma\le 2b$. This handles both rims and either height sign.

## Outer wall from the end rim

Use the same travel decomposition from the end with radius $R$. Now the transverse mark **reduces** the second component by an amount $\sigma\in[0,2b]$. Before the complete turn, the derivative of squared chord in $\gamma$ at fixed $m$ is $-2R[d(1-\cos\gamma)+\sigma\sin\gamma]\le0$. During the motion $d$ decreases and $\gamma$ cannot decrease. In the complete turn, moving a length $a>0$ from the first straight to the last changes the squared chord by
$$
       2a[(e_{\rm old}-d_{\rm new})(1-\cos\delta)-\sigma\sin\delta].
$$
Here one compares to the initial position or to first attainment of the full turn. Thus the initial chord suffices unless $e_{\rm old}>E$ and $\sigma<(P-E)(1-\cos\delta)/\sin\delta<.074$.

In that exceptional case $m>\ell+R\delta+E>11.01$, and the unsigned transverse value at the rim is below $1.70$. The target with that increase has $E\le d_{\rm new}<P$ and $3.44<e_{\rm new}\le3.49$. Its chord is less than $8.8$ by the component formula and height bound $H+b+h$. If the path stays on the flat face it costs at least $m$. Otherwise let $\beta$ be its greatest unsigned transverse angle. It pays at least the norm of
$$
      (11.01-.8 b\delta\,\beta,\quad 2H+2b\beta-1.70-h)
$$
using $1-\cos\beta\le .8\beta$ on $[0,\pi]$ (check the two stationary points of the difference). The norm exceeds $9$ by minimizing this quadratic in $\beta$.

## Outer wall to the middle ring

For a path between $O$ and $M$, first split out any portion before the last visit to $O$. Its chord has already been paid. If the remaining path hits $I$, the opposite-wall and inner-wall comparisons suffice by cutting there. Endpoints of $M$ in either wall are also handled. We may therefore assume departure at transverse arclength $h$ and arrival at $v\in[h,W-h]$ in one of the two free strips, choosing the upper one by reflection.

Let $m$ be the initial outer longitudinal arclength from $M$ at departure. For $m\le P$ the required chord is unchanged. For $m>P$ it suffices to compare with the terminal chord. Indeed, for $(x,z)=Z_R(m,c)$ its square is
$$
             x^2+(z+\rho(v)-B)^2+(Y(v)-h)^2.
$$
It is convex in $c$ during the full turn. During any partial turn its derivative in $c$ is $2[d(1-\cos\gamma)+(R-\rho(v))\sin\gamma]\ge0$, and it is constant on the straight. The initial chord is always allowed.

Use the initial material path, clamped longitudinally to the stations between those of its endpoints. This can only decrease length. Traveling from the wall to the middle one has to cross a possible straight of length $f=(m-P-R\delta)_+$, a bend of angle $a=\min(\delta,(m-P)/R)$ and a straight of length $P$. Use the bend portion from last entry to first exit, with the latter chosen first. If $f=0$, use the entire portion up to first exit. Project earlier and later excursions onto the corresponding straights by station clamping again. Write $q$ for the maximum transverse coordinate reached on that bend portion. If $q\le H$, the projected path costs at least $\sqrt{m^2+(v-h)^2}$. This pays the chord because the displacement from the outer corner of $M$ to its transverse mark has nonnegative scalar product with the displacement to the moving outer mark. Each displacement has length at most the corresponding arclength.

For $q\ge H$, choose $0\le\mu\le\rho(q)$ and put
$$
 G_q(z)=\int_z^q \sqrt{1-\mu^2/\rho(w)^2}\,dw .
$$
On the bend, length dominates $\mu|d\alpha|+\sqrt{1-\mu^2/\rho(w)^2}\,|dw|$. Splitting at a visit to $q$ gives a total lower bound
$$
 \begin{aligned}
 &a\mu + F + \min_{h\le z\le q}\big(\sqrt{P^2+(z-v)^2}+G_q(z)\big),\\
 &F=G_q(h) \quad (m\le P+R\delta),\\
 &F=\min_{h\le z\le q}\big(\sqrt{f^2+(z-h)^2}+G_q(z)\big)
                                           \quad (m\ge P+R\delta).
 \end{aligned}                                                       \tag{2}
$$
The overlapping endpoint allows either bound.

Two cheaper estimates are useful. Set $A=f+a\rho(q)$, $u=q-h$, $u'=(q-v)_+$, $d_v=v-h$. Project the bend at constant radius $\rho(q)$ and bound transverse variation. This gives
$$
 \sqrt{(A+P)^2+\max(d_v,2u-d_v)^2},
 \qquad
 \min_{0\le x\le A}\big(\sqrt{x^2+u^2}+\sqrt{(A+P-x)^2+u'^2}\big).
$$
Here $x$ is the projected longitudinal coordinate at a visit to $q$, measured from the wall. Both bounds increase weakly with $A$ by truncation, and the second is increasing in the two transverse costs. When $uP\ge Au'$ the minimum is at $x=A$.

### Finite boxes for (2)

Divide either range $[P,P+R\delta]$ or $[P+R\delta,M_o]$ for $m$, and the common range $[h,W-h]$ for $v,q$, into $n=4096$ intervals each. The program starts on both full cubes and bisects all three ranges together only if necessary. Each cube has lower indices $i,j,k$ with side $d$ in the respective grid units. It can be discarded for $q_{\max}<H$. The terminal chord is evaluated at the center and increased by the sum of the half widths in $m,v$, valid by unit speed. In the two cheaper estimates use the lower ends for $f,a,u,d_v$, the upper end for $q$ in $\rho(q)$, and the upper end for $v$ in $u',2u-d_v$.

The program tries up to 32 values of $\mu$ given by multiples in $[0,1]$ of $\rho(q_{\max})$. Write $\Delta=(W-2h)/n$. At each grid point $z$ take the right Riemann sum $G$ from $z$ to $q_{\max}$, with step $\Delta$. In (2) subtract its value at $q_{\min}$ from both primitive terms. This is a lower bound for $G_q(z)$ at grid points $z\le q_{\min}$, since the integrand decreases. Beyond $q_{\min}$ the bound is nonpositive. For a minimum term round $z$ to the nearest grid point through $q_{\max}$ and subtract $\Delta$ to pay for both 1-Lipschitz terms. Equivalently the difference of sums defines a 1-Lipschitz piecewise linear minorant up to $q$, continued through $q_{\max}$. Replace $f$ by its lower bound and $|z-v|$ by the distance to the entire interval for $v$. The discrete minimum is convex in the grid index because $G$ has increasing differences and the leg cost is distance to a segment.

### Arithmetic and replay

With Node or ordinary V8, run the linked JavaScript as one script. The output is

```
{"grid100000":[46210,7955,58218],"n":4096,"boxes":1448562,"leaves":1265885,"packets":2920,"minimum100000":200}
```

The first three integers and the last are floors in units of $10^{-5}$, before rounding allowances. SHA-256 of the ASCII line with one LF is `3298a4f5f01692aa9b4756ec8a8f7a9771ec0e8e9bfa492e03ac483c0b5a3170`.

Here are loose absolute error bounds. In binary64 the sine and cosine polynomials through degrees 25 and 24 on $[0,\pi]$ have truncation errors below $10^{-12}$ by the next term. The sum of absolute terms is below 24. Fewer than 100 successive rounded operations on these terms and the grid arguments cost less than $10^{-10}$ in each trigonometric value, including the last-bit choice of $\pi$. The check on each square root gives a squared residual at most $2.1\cdot10^{-14}(1+x)$ including rounding for radicand $x$. Ordinary chord norms can be bounded using the norm Lipschitz inequality for their components and a root error below $3\cdot10^{-7}$ even at zero. This allows $10^{-5}$ on each compact comparison or cheap bound. In the conditional use of $uP\ge Au'$, allow a comparison uncertainty of $10^{-9}$. If $u'>0$ then $u\ge\Delta$ and the unconstrained optimizer is $(A+P)u/(u+u')$, so the same test uncertainty costs at most $2\cdot10^{-9}/\Delta<2\cdot10^{-6}$. If $u'=0$ the conditional formula is always valid.

For (2), $\rho\ge1.23$ and $\mu\le\rho$. Substitution in $1-(\mu/\rho)^2$ costs less than $10^{-9}$ by these same error bounds. Clipping and taking a square root therefore cost less than $3.3\cdot10^{-5}$ in each integrand value, including at contact. The reverse cumulative maximum of slopes preserves this bound since the true slopes are monotone. Freeze these computed slopes as exact coefficients of a convex surrogate primitive. Summing 4096 terms of total size below 5.58 costs less than $10^{-11}$ on this surrogate. In the discrete leg cost a nonzero length has at least one component above $.0008$ and the zero value is exact. Thus the direct root residual and rounded leg inputs give error below $2\cdot10^{-10}$. The selected index is checked against both available neighbors to within $10^{-10}$. On the exact surrogate this allows a neighbor improvement below $3\cdot10^{-9}$, hence by monotone differences a missed minimum below $4096\cdot3\cdot10^{-9}$. The four uses of a primitive in (2) cost at most $4\cdot5.58\cdot3.3\cdot10^{-5}$ from slope changes. Together with both searches and the ordinary arithmetic these estimates fit within $.001$ overall. The program requires a box gap above $.002$.

## Smooth transfer

Take the widths of the central and end collars tending to zero with the smoothing. Use the [compactness and material chart argument](R940-all-four-hard-sides-of-one-raised-U-quarter-pass-the-full-initial-distance-test-through-every-phase.md) with these new fixed lengths. More explicitly, if a sequence of failing pairs stays a fixed intrinsic distance apart, pass to a convergent subsequence of both endpoint placements and times and of bounded-speed initial minimizing paths. Their limits are admissible for the ideal comparison, including the caps. Lower semicontinuity contradicts a fixed positive loss.

For pairs coalescing in intrinsic distance use $x=s+a(w)\alpha_t(s)$ with $s$ axis arclength, $a$ the signed outward profile offset and $\alpha_t$ the tangent angle. The metric in these coordinates is
$$
                  (dx-a'(w)\alpha_t(s)\,dw)^2+dw^2
$$
before the small splices. There is a uniform positive lower bound on $1+a\kappa$. At the walls freeze $a$ in the coordinate change to the corresponding signed radius, cutting it back to the original within the nearly vertical plateau. The resulting errors in the displayed coefficients and those of the exact wall insertion tend uniformly to zero by taking the stretch after the axis smoothing. On paths shrinking to the walls $a'$ tends to zero, and on paths shrinking to either rim or the middle the angle has the same limit for all times. Hence on those paths the metric ratio tends uniformly to one, including across the rigid seams by splitting the length integral. This excludes a fixed positive loss also in the coalescing case.

## Why the shorter turn was changed

For $\delta=1.90$, $B=2.04$, $b=1.01$, $H=1.08$, $E=1.45$, $P=1.37$, $L=2.27$, already the outer plane mark $m=7.20$ and middle mark $v=3.20$ give a terminal chord above $6.7424$ by (1), using height zero at the outer mark. There is an initial path shorter than $6.715$. Travel the first straight $.035$ while moving transversely from zero to $.075$. On the bend interpolate the following transverse values linearly over 12 equal angular steps,
$$
 .075,\ 1.106,\ 2.026,\ 2.597,\ 2.935,\ 3.150,\ 3.294,\ 3.392,\ 3.457,\
 3.495,\ 3.510,\ 3.503,\ 3.473.
$$
Finish linearly over the final straight $P$ to $v$. For a direct upper sum subdivide each angular step into 16 and use $\sqrt{(\Delta w)^2+(\delta\rho(w_{\min})/192)^2}$ on each subinterval, with the smaller endpoint value $w_{\min}$. Including the two straight lengths by the product formula gives less than $6.7141$ with the same polynomial and root bounds as above. The gap survives small smoothings. This rules out keeping that initial metric with those marks even at one ppm.
