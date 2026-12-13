# The entire raised middle to outer rim test across the tapered shoulder

**Proved.** On the [sphere with the concave end taper](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md), take the complete cut on the raised middle and the whole outer rim at height parameter $.70$. Every initial path between them **in their closed side disk**, including excursions arbitrarily far into the taper, pays the spatial two-normal price at all clocks. This works simultaneously on all four side disks. It includes the whole range used in the [obstruction for the former product](R940-transport-of-the-tangent-planes-rules-out-the-initial-outer-product-of-the-two-turn-sphere-at-one-ppm.md), with the actual new middle profile and actual new initial lengths. One can retain the smooth carriers with a common constant negative metric on area over $65.1$ and the other strict estimates there. This is a check on one pair of boundary arcs of each disk. It does not yet test all boundary pairs, or solve for a common filling.

For clarity the test for initial length $l$ and target positions $X_1,X_2$ and normal lines $N_1,N_2$ is
$$
 |e\cdot(X_2-X_1)|\ \le\
 \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds,\qquad
 \phi_i=\arcsin|e\cdot N_i|
                                                                 \tag{1}
$$
for every unit $e$. We use the actual target curve test or, for $l>\pi/2$, the sufficient price
$$
     \sup_{|e|=1}\left(e\cdot(X_2-X_1)+\sum_{i=1}^2(\phi_i-\sin\phi_i)\right)<l .
                                                                 \tag{2}
$$
The two arguments are as in Section 1 of the [raised-wall calculation](R940-a-unit-height-on-the-moving-inner-walls-of-the-two-turn-sphere.md). A curve of length at most $l$ with endpoint normal lines as prescribed and perpendicular unit field of angular speed below one gives (1) directly. This criterion permits equality only on a straight segment of full length, for a nonconstant curve.

## 1. The sections and the cut before the taper

Use the upper right side. The other cases follow by reflection. The planar axis has station $s$, initial turn radii $B=3.25/1.605$, $C=3.25/.345$, and lengths $.97,3.25,3.25,.78$ on the successive straight, turn, turn and straight. Use
$$
 b=1.004,\quad A=1.605,\quad J=.345,\quad R=B+b,\quad
 h(s)=\min(2.50,1.25+(5/9)(8.25-s)).
$$
The surface is the distance level $b$ of the plate of half height $h(s)$. On the upper side the outer and inner walls start at absolute heights $.70$ and $1$, respectively. The cut $M$ at $s=.10$ is on the middle cylinder. Take the terminal cut in the plane normal to the final straight at $s=8.10$, in its end chart. This is in the rigid region: the least station of a foot there is at least $8.10-b(5/\sqrt{106})>7.61$, and the low wall germs needed at that cut are rigid by the propagation bound in Section 4 of the tapered construction (the distance back to the last turn exceeds $.62$). The stationary end prescription can be kept in an open buffer. In using that bound the static sign change on the inner straight is also in the rigid end frame.

Write $m$ for distance on the outer rim $O$ measured from the beginning of the first turn. The tested range is
$$
   -.87\le m\le 2(3.25)+1.95b+.63.
$$
The first join in the initial outer arclength is $m_1=AR$ and the second cut we use is
$$
             s_0=6,\qquad \theta_0=(6-4.22)/C,\qquad
             m_0=m_1+(C+b)\theta_0 .
$$
This cut is a true meridian of the original constant-height shell. In fact on all planar projection stations from $.10$ to 6 the profile has not changed. The variable-height plate lies inside the constant-height plate, and the same core feet realize distance $b$ on the indicated meridians. Conversely a point with such a planar station can already use that station at height clamped to $[-2.50,2.50]$, which is a closest point also for the constant-height plate. The derivative change of the height at station 6 does not remove the meridian.

Use the transverse coordinate $u$ from the outer rim, and put
$$
 \begin{gathered}
   H_0=1.80,\qquad Q=\pi b,\qquad U=2H_0+Q,\qquad U_a=U-.30,\\
   \alpha(u)=\min(\pi,(u-H_0)_+/b),\qquad
   q(u)=b\cos\alpha(u),\\
   Z(u)=\min(H_0,u,U-u)+b\sin\alpha(u).
 \end{gathered}
$$
Here $q$ is the offset in the outward horizontal normal direction, and the height is $.70+Z$. The middle cut has label $0\le d\le U_a$ in the same coordinate. For lower bounds before the taper allow the enlarged profile $[0,U]$. Along a turn of radius $P$ and angle coordinate $\omega$ the metric is
$$
                  du^2+(P+q(u))^2d\omega^2 .
$$
In the target the cut $M$ is stationary and the rim position is the outer parallel at arclength $m$, using angles $t,1.95-t$ for $.345\le t\le1.605$.

## 2. Paths reaching the cut at station 6

Stop the path at its **first** visit to that meridian, at coordinate $u$. For the path before this visit use a lower bound $L(d,u)$ for distance in the larger rectangular band from the middle to station 6. The path after the visit can return towards the middle and cross the original cut repeatedly. It always has the lower bound given by the Euclidean chord from the station-6 point to the desired outer point in the initial position. A second lower bound, needed near the inner wall, uses the taper itself.

For any point along this remaining path, let $s$ be its planar nearest station and $q$ its signed horizontal offset, positive on the outer wall. The horizontal projection has distance at most $b$ to the axis so these coordinates exist. We are in the side between the two cuts, where stations are interior and $|q|\le b$. The metric in the ambient coordinates $(s,q,y)$ has squared element
$$
      (1+\kappa(s)q)^2ds^2+dq^2+dy^2 .
$$
The formula can be applied to rectifiable paths by arclength, including the joins by continuity in $q,y$ and the fact that $s'=0$ almost everywhere on a given join station. The station and offset are locally Lipschitz by the strict planar normal margin. Put
$$
       x=(s-6)_+,\qquad \eta=1-b/C .
$$
The speed dominates the Euclidean speed of $(\eta x,q,y)$, including all portions before station 6 where $x=0$. Let $x_m$ be $x$ at the desired rim point, taken in **initial** arclength. It is zero through $m_0$, then increases at rate $C/(C+b)$ on the second bend and at rate one on the end straight.

If $u\ge H_0+Q/2$, the remaining path must cross $q=0$. At that crossing it has height at least
$$
                         Y(x)=2.50+b-5x/9 ,
$$
since the plate point at the same station with height $h(s)$ must be at distance at least $b$. This uses the upper side. With $Z_3(l_1,l_2,l_3)$ denoting the Euclidean norm, a lower bound is therefore
$$
 \min_{0\le x\le2.25}
 \left[
   Z_3\left(\eta x,q(u),(Y(x)-.70-Z(u))_+\right)
       +Z_3\left(\eta(x-x_m),b,Y(x)-.70\right)
 \right].                                                         \tag{3}
$$
This remains valid for any number of visits to either side of station 6. Crossing the sign of the offset in a terminal cap outside the indicated disk is not included.

Take the maximum of the chord and (3) where available and otherwise just the chord. Both separate bounds are 1-Lipschitz in $u$ where used, by the unit-speed meridian, and 1-Lipschitz in $m$. The function minimized in (3) is $2\sqrt{\eta^2+(5/9)^2}<2.12$ Lipschitz in $x$. The script uses 128 equal intervals and subtracts the half-step allowance times 2.12.

## 3. Lower bounds and interpolation before the taper

The [program](../scripts/r940_price_the_full_outer_wall_against_the_raised_middle_of_the_tapered_sphere.js) uses the first-turn calculation (5) of Section 4 of the [two-turn proof](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md). Its inputs here are the lead $.87$, first radius $B$, the new transverse profile and first angle $A$. Use the same 1024-interval inner grid and a shared 64-interval grid with step $\Delta=U/64$. This first table is called **left**. For the second-turn distance between transverse labels $v,u$ at the join and at station 6 put $\rho(w)=C+q(w)$, $w_1=\min(v,u)$, $w_2=\max(v,u)$ and
$$
 \tau=\min\left(C-b,\
     \frac{\rho(w_2)^2\theta_0}
     {\sqrt{\rho(w_2)^2\theta_0^2+(w_2-w_1)^2}}\right).
$$
Take the maximum of
$$
    \sqrt{(C-b)^2\theta_0^2+(w_2-w_1)^2},\qquad
    \tau\theta_0+\int_{w_1}^{w_2}\sqrt{1-(\tau/\rho(w))^2}\,dw .
$$
The second bound follows by a unit covector with longitudinal coefficient $\tau$ and signed transverse coefficient equal in magnitude to the integrand. This applies even to nonmonotone transverse travel. The integrand is nonincreasing, so 48 right endpoint cells suffice. Longitudinal travel in the whole rectangle may be taken monotone by clamping and the running maximum, as in the two-turn proof. In particular we may sum the two true distances and minimize in $v$.

Use the upper second derivative bound 1.1 for actual distances in either transverse endpoint. This follows from the reflected-side comparison of Section 4 of the same proof: both lengths are bounded below by the smaller of $.87+(B-b)A$ and $(C-b)\theta_0$, which exceeds 1.58, and $\coth(1.58)<1.10$. Thus minimization on the 64-interval grid in $v$ costs at most $2.2\Delta^2/8$. This gives the lower table **main** for $L(d,u)$ at its two grid labels. Linear interpolation to the required $u$ costs $1.1\Delta^2/8$.

For each tabulated $d$, sample $u$ on 1024 equal intervals, adding the bound of Section 2. Subtract $U/1024$ since both actual prefix distance and the separate tail bounds are 1-Lipschitz in $u$. Allow (3) only at samples more than half a step plus $10^{-8}$ above its threshold. Thus whenever that bound is used it applies to all the $u$ represented by that sample. Finally interpolate in $d$ with another cost $1.1\Delta^2/8$. The same upper second derivative bound is preserved by adding costs independent of $d$ and taking infima. This gives the routine **crossing**.

For a path **not** reaching station 6 use the unchanged rectangular comparisons. In particular the endpoint has $m\le m_0$. For $0\le m\le m_1$ use the first-turn distance calculation stopping at angle $m/R$. For $m_1<m\le m_0$ use the extended distance bound of Section 2 of the raised-wall calculation, with $H_o=1.80$ and the original two radii. The condition $2H_o>J(.78+J(C+b))$ there holds with room. These comparisons use true distances on the larger untapered rectangle, so leaving and returning in the transverse direction is already allowed.

For the five rectangles $0\le m\le u_*,0\le d\le d_*$ given by
$$
  (u_*,d_*)=(.52,4.04),\ (.90,3.15),\ (1.70,2.64),\
                 (2.50,2.40),\ (3.30,2.23)
$$
the comparison for paths not reaching the taper is by a target curve. The developed segment reaches the first turn on the vertical portion since $d_*u_*/(.87+u_*)<1.80$. Its length is $\sqrt{(.87+m)^2+d^2}$. For the corresponding initial lower bound use Section 3 of the raised-wall calculation. Specifically $Z_*=u_*(.87+u_*)/(bR)<4U/(U-H_0)$. For $d\ge H_0$ and maximum transverse coordinate $w\ge H_0$ on the turn, either
$$
    4w(w-d)> Z_*(w-H_0)^2
$$
or the decreasing-radius covector estimate
$$
 \frac{B+q(w)}{\sqrt{1+((d-w)_+/.87)^2}}
       \ge \frac{R(.87+u_*)}{\sqrt{(.87+u_*)^2+d^2}}
$$
is sufficient. For $H_0\le d\le d_*$ the quadratic difference is nonpositive at $H_0$ and strictly positive at $U$, so the second test is needed only on an initial interval. The routine **analyticCheck** bounds it on cells of side $.002$ with the adverse endpoints, as in that proof. For $d\le H_0$ the displayed bound on $Z_*$ suffices. For $-.87\le m<0$ the straight-lead product segment gives the comparison by clamping. If such a path reaches station 6 it costs at least $2(.87+A(B-b)+\eta(6-4.22))$, by projection in both directions up to that cut, already more than $.87+U_a$.

## 4. Whole clock and reproduction

For $m\ge0$ apply (2) for both branches, omitting the five rectangles only on the branch that stays before station 6. For the latter comparison the lengths outside those rectangles are at least the smaller of $2.23$ and $.87+3.3(B-b)/R$, which exceeds $1.98$. A visit to station 6 already requires length over 4. For the price use Section 5 of the two-turn proof with the same nine splits and rotating-direction interpolation (7). The displacement norm remains below $14$ since
$$
    .87+2(3.25)+1.95b+.63+\sqrt{4b^2+(H_0+b)^2}<14.
$$
The piecewise knots and normalized clock intervals are unchanged except for the new transverse values and the shorter tested final straight. Use the same interpolation constants 19 in $d$, 4 in $m$ (255 for varying clock endpoints), and 40 in clock angle with the same initial-arc improvement. In $m$ for the crossing branch add **half the cell width** since the infimum of the prefix plus the separate tail bound is 1-Lipschitz there. The displacement splits must be the same at all vertices of an accepted cell. The spatial comparisons used in the script all refer to the actual marked target positions and normals.

The no-argument V8 run on December 13, 2026 with script commit `8e9190aaf692bbdb449368d200909ac84fe32923` gave

~~~text
{"rectangles":23560,"inside":[0,53890,26953,4521,34392,2601],"cross":[1,7772,3894,1108,5754,2663],"stations":53,"scans":3372140}
~~~

SHA-256 including LF is `65c0bbbd38965fd75b4f4f6d6c38ee5ad3afde951d55e3f688c2435b92f1bc5e`. This was a direct run, without an Actions job. The two rows use the reporting convention of the raised-wall proof, ending in the lower gap times $10^6$ rounded down. The first quantity is the rectangular covector gap on that scale. The last two counts are distinct crossing stations evaluated and first-turn interval visits.

Use the same binary64 bounds as in Sections 3 and 5 of the raised-wall and two-turn calculations. In particular the first-turn table costs $.0011$, including four slope primitive uses, since $4U(.000033)<.00090$. Only **one** such table is used on either branch. For the second angle covectors the squared slopes again have errors below $10^{-9}$, by the same trigonometric polynomials on $[0,\pi]$, denominators above one in the radii and above 1.5 in the new choice of $\tau$. The cost after taking square roots and integrating is below $.00023$. The original price and cell allowance is $.0001$. The added chord and crossing norms have arguments formed from the same trigonometric values with errors below $10^{-9}$ in their components. The checked square root residual allows $10^{-6}$ for each norm even at zero. A further $.00005$ covers their sums, interpolation and the new endpoint arithmetic. All allowances together leave strict margins in both rows. The exclusion of grid intervals of width below $10^{-9}$ or clock span below $10^{-10}$ only removes exact repetitions and empty branches.

## 5. Smooth versions

The ideal equality paths can only be developed segments in the fixed straight lead, or segments of the middle cut. Indeed (2) is strict. For any curve comparison giving equality in (1), the target curve must be straight. It cannot travel longitudinally on a vertical wall of a genuine circular bend. Nor can it go straight through a nonconstant interval of the rounded profile of the central straight section and end on the outer rim. Equality in the initial lead projection and clamping requires exactly the corresponding segment with no additional longitudinal travel.

Retain neighborhoods of these segments with a common metric. The limiting upper height needed on the outer vertical lead at axial coordinate $x$ is at most
$$
                .70+1.80\,\frac{.97-x}{.87},
                       \qquad .10\le x\le.97 .
$$
The preparation of the connected hyperbolic strip is stationary on the central lead through $.45$ for the required heights. In fact through height 2 the horizontal speed is below $.204$ and all moving data start beyond $.94$; above the substitution use the original stationary product. The fixed sign patch does not introduce any motion there. The needed height at $.45$ is below $1.78$. Keep the horizontal Cauchy solution through height $1.85$ on the outer lead from $.43$ through a small neighborhood of $.97$, tapering by 2 and back to the lower prescribed width outside this region. The full vertical product is available past $2.4$ here. The Cauchy existence through 2, static initial buffers and first-jet convergence are exactly those in Sections 3–4 of the [connected hyperbolic construction](R940-one-hyperbolic-metric-through-both-complete-crossing-geodesics-and-all-four-moving-walls.md). Use the flat lead integral correction at height $2.22$ instead of $1.65$. There is a fixed gap to the modifications and to the shoulder. This retains the three independent corrections and the normal-chord margin.

With these choices the compactness argument of Section 6 of the two-turn proof applies. Any violating sequence approaching the ideal data has bounded lengths, hence a uniformly convergent subsequence after parametrizing the paths at constant speed. The limit is in the ideal closed side and satisfies the ideal inequality. Lower semicontinuity and monotonicity of the right hand side of (1) force equality, including for a possible constant limit. The paths must then eventually lie entirely in a common neighborhood as just specified, where preservation of length and the genuine curvature bound give (1). This proves the claim for sufficiently close preparations. Registration of the area form relative to the marked collars does not change the comparison over all paths in the side. The other boundary pairings, and the full Gram bound in the interiors, remain separate questions.
