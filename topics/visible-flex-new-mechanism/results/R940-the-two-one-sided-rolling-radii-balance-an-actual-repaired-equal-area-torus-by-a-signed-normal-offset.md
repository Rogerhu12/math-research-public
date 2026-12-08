# Balance the two directed rolling radii of a repaired equal-area torus

The [23-direction correction](R940-two-complementary-period-energies-exclude-every-continuously-registered-conformal-realization-of-the-actual-thick-torus-end-images.md) passed its two displacement thresholds but violated the required radius at $t=7/8$. We restored its geometry with a second compact ambient map. On each of 17 time knots each contact site supplies a normal displacement with a C⁴ radial cut-off, and a separate displacement multiplied by the squared tangent-plane distance from its center. The latter has a freely chosen normal Hessian there and leaves the center and tangent plane fixed. Applying the true whole-area scale after each trial, 73 nonzero steps gave a sampled minimum focal radius .93779695, up from .92058717, and a remote radius .94235882, up from .92558704. On the 49 held phases, marked and unmarked lower witnesses were 2.91589166 and 1.27807212. The marked-period error rose to .0056453 and the five harmonic-character discrepancy reached .04397021. The radius requirement still exceeds .94790584. Source `842286dcabdfc36a86cf4b9c3e21377658429d7d`, run `48129846307`, job `147702754114`, artifact `16199328514`, 26921 bytes, SHA-256 `504bfd70503205407435f5b6655984f5b640f2790d38c856f5d5cde64c96b9a3`.

The [parallel-area formula](R940-parallel-surfaces-and-dilations-give-two-exact-global-normalizations-of-an-entire-moving-torus.md) determines the scale once a surface offset is chosen. Here the two signed radii choose the offset. For an outward normal $N$ let $r_-$ and $r_+$ be the limiting radii of interior and exterior empty tangent balls. For a signed regular parallel $X_d=X+dN$ within the corresponding one-sided normal tube, the interior and exterior capacities are at least $r_-+d$ and $r_+-d$. For $d\ge0$ the outer parallel body is the Minkowski sum with the radius-$d$ ball. Every original interior tangent ball grows by $d$. Each exterior ball of radius $R$ at the old boundary still contains no new body in its concentric open ball of radius $R-d$. Both new spheres touch the parallel boundary at $X+dN$. For $d<0$ interchange the two sides, or recover the original solid as the outer parallel of its regular inner core. Only nonnegative signed capacities are used. Its diameter becomes $D(d)=D(0)+2d$. For an outer parallel this follows directly from the support functions of the sum. For an inner parallel the inverse sum is valid up to the original inward reach. In this application the initial offset has absolute value at most .22 and the original initial reach is at least .94835, so that inverse is available at the initial time.

With $J=\int H\,dA$ in the convention $B_{ij}=N\cdot X_{ij}$, the target-area radius furnished by those two ball families is proportional to
$$
 \frac{\min(r_-+d,r_+-d)}{\sqrt{A-2dJ}}.
$$
On a prescribed interval on which the parallel is embedded and both numerator branches and the area are positive, the square of this expression is the smaller of two quadratic-over-linear functions. Each branch is convex and the active branch changes only at $d=(r_+-r_-)/2$. Thus its maximum on that interval occurs at an endpoint or at this crossing. This is an exact scalar optimization when the inputs are the actual one-sided capacities. Sampled focal and remote pairs instead give upper tests and a reproducible candidate. The proposed movie checks its own offset curvatures $k_i/(1-dk_i)$, genuine offset positions, regularity, two-sided contact geometry, total area and both displacements. Only the initial diameter scales the required radius and displacement thresholds. All later geometry must hold on the same fixed choice of offsets.

If only continuous one-sided capacities are available, a proposed continuous offset may be clipped into the interval $[-r_-/2,r_+/2]$. The capacities depend continuously in the $C^2$ topology by maximizing the signed tangent-ball quotient on the compact material pair space resolved at its diagonal. This prescription guarantees an embedded offset before area normalization. Agreement with an independently computed candidate, a sufficiently large tube, common metric and both displacements require their own bounds.

## Exact criterion over the entire regular signed-offset interval

The two radii in this criterion are the true one-sided tangent-ball capacities. An outer regular offset by $d>0$ has inward capacity at least $r_-+d>d$. It can therefore be reversed by moving inward by $d$ on that same regular sheet. Applying the two ball inclusions to the reverse operation gives the opposite inequalities, hence equality. The same argument starting from an inner parallel gives throughout the interval $-r_-<d<r_+$
$$
 r_-(X_d)=r_-+d,\qquad r_+(X_d)=r_+-d.
$$
Here the radius on the opposite side need not exceed $|d|$ for the inverse operation. Only regularity of the side through which the boundary actually returns is used. For a closed embedded torus both capacities are finite: the bounded interior has finite inradius, and infinite exterior capacity would place the entire solid in every tangent supporting half-space, forcing it to be convex. The boundary of a convex solid with interior is a sphere.

Over the full regular interval the normalized radius has its unique maximum at
$$
 d_*=(r_+-r_-)/2,\qquad
 \max_d\frac{\operatorname{reach}(X_d)}{\sqrt{A(d)}}
 =\frac{r_-+r_+}{2\sqrt{A-(r_+-r_-)J}}.
$$
To see strict monotonicity on the left, write $y=d+r_->0$. There the square is $y^2/(a+by)$, with $a=A(-r_-)\ge0$ by the regular inner parallels. Its derivative is $y(a+(a+by))/(a+by)^2>0$. The right-hand part decreases by the same calculation with $y=r_+-d$. The limiting ratio is zero at either end even if the limiting area vanishes.

For a chosen initial signed offset $d_0$, the threshold on this dimensionless ratio is $[D_0+2d_0]/[10\sqrt{A_0-2d_0J_0}]$. At any time the feasible offsets form a closed interval containing $d_*$. The interval endpoints solve one scalar equality on each monotone branch. For a continuous $C^2$ movie with true capacities and area moments, these endpoints vary continuously, including at times where the interval is a single point. Indeed the capacities, areas and moments are continuous and the two functions are strictly monotone up to their common maximizer. If the threshold is met at every phase and the prescribed endpoint offsets are feasible, clipping a linear interpolation of those endpoint values to the feasible intervals supplies a continuous all-time offset. After the prescribed area dilation it gives exactly the same area and the required true reach everywhere. Conversely, failure of the displayed maximum at one time rules out all positive dilations and regular signed offsets with that initial choice and common area. The endpoint motions and the common three-component metric remain additional requirements. This criterion avoids using a coarse symmetric radius where opposite sides have different capacities.

### Ninety-seven actual signed parallels and the next fixed input

From all 49 saved raw one-sided contact tables, the radius-balancing candidate used $d_0=.02221744970425501$ and $d_1=.029333333333333322$. Its intermediate offsets reached .22. On a separate 97-time layout the smallest sampled ratio was .10181464694, with initial diameter at most 9.52793490 if the parallel remains on the regular sheet. The two actual terminal chord witnesses gave material displacement 2.91559045 and unmarked displacement 1.26498285. The sampled common area was 238.29538537. The largest two-period discrepancy rose to .19479684 and the original-registration relative three-Gram discrepancy reached .589450. The sampled rolling tests do not certify the complete tube. The independently computed global raw reach above .01391923848 alone does not justify the largest offset. Source `fae0a13abcbf4161940d1693a700e8eab26d409a`, run `48132151569`, job `147710886134`, artifact `16199544213`, 37580 bytes, SHA-256 `d9e88c0848b90ea55b9dba83174ffc6fe3744ef8927d16c51c7a4f31ec302c09`.

A different family fixes $d=17/625$ at every phase and independently scales to its actual initial offset area. Reusing the 49 saved raw contact tables gives a provisional minimum margin .0120757 over one tenth of the new initial diameter bound 9.5379. This choice uses one exact offset for the entire movie. Its complete ambient-space bound, genuine harmonic re-registration, two-point and distributed material witnesses, and unfiltered curvature-density response are evaluated separately. 

### A single embedded equal-area parallel for the whole time interval

The fixed offset is $d=17/625$. Integer range tests on all 190691 world cubes cover the compact fields at every temporal interpolation endpoint. The transfer bound gives reach greater than .08537845 on the unscaled surface before the offset. Hence the constant parallel is regular and embedded for every time, with reach greater than .05817845 before its equal-area dilation. The resulting positive dilation is continuous. The bound certifies the definition of the movie across the full interval. The required radius is measured from the actual initial diameter and is substantially larger. Native `48136110473`, job `147724912497`, artifact `16202420737`, 1689 B, SHA-256 `65b34e6655a0ba9f06b4898b03b8dc1ece022dfa25fbbff8352d1b3187b0a7c0`.

### Directed endpoint geometry after the actual equal-area dilation

For $d=17/625$ the integral of $d^2K$ vanishes by Gauss–Bonnet. Let $C=X_s\times X_u$, use the original knot-patch material units, and choose the outward normal $-C/|C|$. The increment relative to the independently enclosed pre-repair area density is the sum of the true compact-field change in $|C|$ and

$$
d\frac{G_{uu}(X_{ss}\cdot C)-2G_{su}(X_{su}\cdot C)+G_{ss}(X_{uu}\cdot C)}{|C|^2}.
$$

The directed evaluation of the first term uses $(C_{\rm new}-C_{\rm old})\cdot(C_{\rm new}+C_{\rm old})/(|C_{\rm new}|+|C_{\rm old}|)$, with the change in the cross product computed directly from the two compact displacement derivatives. The six exact Bernstein jets of each rational patch pass through every saved physical layer. On compact-support boundaries the first and second derivatives are those of the positive fifth power on the whole interval. The two actual endpoint integrations used 1549797 leaves in eight chunks. Every leaf attained the requested directed width. Adding the independent initial and terminal baseline enclosures gives

$$
238.719317277224\le A_0\le240.234749940705,\qquad
238.339443165027\le A_1\le239.847934892319.
$$

Thus $.997644448259\le\sqrt{A_0/A_1}\le1.003968192855$. The original material-mark chord on the parallel initial image is at most 2.68889357849. On the unscaled terminal parallel it is at least 8.54919540651. The true raw normals at the two material marks have errors bounded using the certified raw reach $>.08$ and the Lipschitz bounds of the two actual intervening physical maps. The initial diameter obeys $D_0\le9.4835+2d=9.5379$. The terminal pair therefore gives $\delta_{\rm mat}\ge2.920081877948>.3D_0$. A second pair has unscaled terminal separation at least 12.08620943687, giving $\delta_E\ge1.259919872594$ on the same terminal image. These bounds use the registered labels on the repaired raw world before the separate harmonic re-registration. Both whole-time positive reach at the required radius and a single coincident intrinsic metric are open for this input.

Native `48137586207`. The eight immutable compact output artifacts are `16202561587,16203900235,16202616835,16203850353` at time zero and `16202353965,16201014315,16202122802,16203505490` at time one in increasing patch order. Each output gives its outward-rounded additive bounds as signed integers of denominator $10^9$; parts zero also contain directed label intervals.

### Both complete signed endpoint focal pencils

At time zero the raw inward and outward focal tests use radii .927 and .9811. At time one the raw tests use .929 and .984. They use the actual six native jets transformed by all physical fields, both signed $2\times2$ curvature inequalities, and the true orientation of the raw torus. On the constant outward parallel and after the proved area scaling these radii put both endpoint focal radii above .95379. The independent material covers passed 5311330 leaves in eight jobs with zero unresolved boxes. These endpoint tests do not bound the intervening time slices or the remote normal chords. Native `48138877468`; artifacts in patch order at time zero are `16203078373,16203921545,16202673004,16203652192`, and at time one `16204725064,16201884747,16203108997,16204980233`.
