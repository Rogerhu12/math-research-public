# Full motion at a fixed realized middle after a Cartesian correction of the old positions

**Proved by interval verification.** The closed motion below has the following bounds on the whole sphere at all clocks.
$$
         D_0<2.9864625,\qquad {\rm reach}\ge .29869>.100014D_0 .
$$
There is one time with $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. The comparison is the induced metric of a position of the same motion.

* With the unmodified physical middle metric $H_0$, the maximum relative squared-speed error is **below 111 ppm**.
* With the [specified physical repair](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md) and that same fixed $H_1$, the maximum is **below 111.127073 ppm**. In this version the physical motion itself also contains the indicated repaired middle.

The two comparisons have different metrics near two short supports. The second estimate improves the previous full 120.127074 ppm upper bound at the same $H_1$. This neither attains one ppm nor gives convergence to zero. The [necessary movement at the waist](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#the-two-old-initial-waists-must-move-by-more-than-0002642-at-this-comparison) remains much larger than this particular correction for exact realization on that belt.

## Position and exact controls

Use the [interval source](https://github.com/Rogerhu12/math-research-public/blob/fb0f57366fd865c22c035d284a7a943c70fdfb14/topics/visible-flex-new-mechanism/scripts/r940_enclose_the_changed_cartesian_positions_and_every_link_at_the_fixed_repaired_middle.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/fb0f57366fd865c22c035d284a7a943c70fdfb14/.github/workflows/angular-projection-at-seventeen-spheres.yml) at fb0f57366fd865c22c035d284a7a943c70fdfb14, [run 49397544020, job 152038154598](https://github.com/Rogerhu12/math-research-public/actions/runs/49397544020/job/152038154598). The base family is the [forty-span physical motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), using the physical position controls including the compact and successive updates and the lifted-pressure layer. Start from the twenty-step numerical proposal of the [fixed comparison search](../notes/R940-the-actual-142-link-position-solves-on-the-fixed-repaired-middle.md). Its role is to select integers. We use **new** positions reconstructed from those integers, with their own full tests.

In the first half of the clock, store the records in physical-knots.npz. Each has indices $(t,k,j)$ for integer clock, radial knot and angular knot, followed by the 27 entries of the Cartesian vector derivatives
$$
             10^{14}(.005)^{i}(\pi/480)^h
                    \partial_v^i\partial_\phi^h W_t,\qquad 0\le i,h\le2 .
$$
The order after the three indices is component, $i$, $h$, the last one running fastest. Read the stored values as integers exactly. Set absent records to zero. There are 20032 nonzero records with integer times between 0 and 42 and radial indices between 0 and 93. The initial data generator uses tensor cubic splines in a transformed radial variable and the angular coordinate, rounds, sets all required odd mirror terms to zero including the two angular endpoints, fixes the axial positions at $v=0$ and clears the polar neighborhood. The full integer array digest below determines the input to the proof separately from all optimizer tolerances.

On each of the $240\times102$ spatial cells use tensor quintic Hermite interpolation. For one variable of normalized length $w$ the two triples $(z,p,q),(y,u,v)$ give Bernstein values
$$
 z,\quad z+wp/5,\quad z+2wp/5+w^2q/20,\quad
 y-2wu/5+w^2v/20,\quad y-wu/5,\quad y .
$$
Here $w=1$ in angle and $w=200$ times the actual radial cell width in the radial variable. Interpolate in angle first, then radially. Adjacent cells have the same two-jets on every edge, by univariate uniqueness applied to the normal derivatives up to order two. Reflection through each mirror gives $C^2$ agreement by the imposed parities. Near the pole the correction is zero. Add $W_t$ to the original integer positions and use affine interpolation for this change on each old link. Reverse and exchange the two horizontal coordinates and angular arguments for the other half of the motion. Since all corrections vanish from 43 through 71 in the first half, the old 28 cubic links there are unchanged. The new positions form a continuous $C^2$ motion. They remain unchanged at each axial waist mark.

## Whole-domain metric and curvature checks

Test both halves simultaneously by pairing angular cells $j,239-j$, $0\le j<120$, at every radial cell. The first block of 36 radial Bernstein coefficients in the derivative array is replaced by the two scaled derivative columns of the **actual last cubic endpoint**. They determine the exact comparison $H_0$. It is invariant under the material reversal and horizontal exchange. The other blocks give actual position derivatives on both halves, with the sign for angular reversal applied before any products. The usual nonsingular rescaled derivative basis from the forty-span construction is used through the last radial interval.

On each angular box write an entry as a polynomial of degree at most three plus its full residual evaluated by interval arithmetic over the closed box. Add that residual interval to **each** of the four cubic Bernstein coefficients. To justify products and further subdivision, fix a point in the box and select the actual residual there as a constant added to the cubic. This gives a representative whose value at that point is exact. Every later product and de Casteljau subdivision encloses this representative. This reasoning is applied separately to the already differentiated arrays. It does not differentiate a chosen residual representative.

Multiply the two first derivative columns in the Bernstein basis by the exact product weights
$$
             \binom ni\binom nj/\binom{2n}{i+j}
$$
in each variable with original degrees $3,5$ and $1$ or $3$ for angle, radius and clock. This gives the Gram coefficients of degree $6,10$ and $2$ or $6$ respectively. At each coefficient apply both positive definite tests
$$
       \epsilon H_0\ \pm\ (G-H_0)\succ0 .
$$
The time-constant comparison has the same coefficient at all time indices. Certify positive diagonals and determinant by strict interval lower bounds. The tensor Bernstein weights are nonnegative and sum to one, so success gives both pointwise tests. On an unresolved box cycle through the three axes for bisection to depth 18, with up to three additional angular bisections that recompute the residual enclosure. Higher ceilings are allowed on a cell only after complete retesting under the new ceiling. The observed distribution was

| Strict ceiling in ppm | Successful paired cells |
|---:|---:|
| 105 | 12235 |
| 108 | 4 |
| 111 | 1 |

All 12240 pairs succeeded, with 1744524 accepted metric leaves. Immersion follows from the strict comparison with the realized metric. This proves the whole-domain comparison with $H_0$.

For displacement, bound each component by its largest absolute angular enclosure over the six radial Bernstein coefficients of the additional position. Take the Euclidean sum of squares before comparing, and maximize over all affected integer times. The additional field is affine in time. This gave less than $.00000125$ for the whole family. There were 12097 individual spatial cells incident to nonzero records, with 21922 incident cell and time combinations. On these cells repeat both principal curvature signs over all first-half links using the same [curvature verifier](../scripts/r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound.py) as for the original physical family, now at radius $.29869$. The reflected cells in the second half have the corresponding same principal curvature magnitudes.

For clarity, that test uses the interval Gram and normal acceleration directly, or an affine lower support for the Gram on each derivative box. For actual derivative columns $D$ and constant reference columns $C$ use
$$
         D^TD\succeq C^TD+D^TC-C^TC.
$$
Bound the derivative change relative to the smallest singular value of $C$ by $\delta<1$. The sine of the angle of the continued unit normal $n$ with the reference normal $n_0$ is at most $\delta$ by projecting $C$ onto $n$. Thus $|n-n_0|\le\sqrt{2}\delta$ and $1-n\cdot n_0\le\delta^2$. For each second partial $A$, any fixed two-vector $w$ and any scalar $\alpha$, the residual in replacing $n\cdot A$ by $n_0\cdot(A-Dw)$ is bounded by
$$
            \sqrt2\delta|A-Dw-\alpha n_0|+\delta^2|\alpha|.
$$
This gives affine tests with interval remainders against both signs of the second form. The source applies them in the same scaled basis, where adding tangential terms to the second derivative columns has no effect on normal acceleration. There were 2037307 successful curvature leaves with no unresolved cell. On the unchanged cells the old bound at $.298749$ suffices.

The old distance to the original base is at most $.00014$. Including the new position change stays inside the [uniform cone for the full tube](./R940-a-short-chord-growth-bound-and-a-425-millionths-position-window-through-the-whole-motion.md#a-larger-cone-from-a-monotone-vertical-field), so the new motion consists of embeddings with reach at least $.29869$. The initial diameter is below $2.98646+2(.00000125)=2.9864625$. The axial difference and symmetry argument for the original input applies anew to this initial sphere. In particular
$$
         .896484760639-.0000005>.30018(2.9864625).
$$
Choose the squared axis half-chord in that end interval away from the initial critical values of squared distance to the origin. The continuous axis motion covers this interval. Central symmetry forces congruences to identify the two origins, and the axis foot is a critical point. Hence the images are not congruent at the chosen time, and at that same time the marked gain gives the claimed material inequality.

## Using the repaired middle with fixed clock width

Set $\eta=.127058\cdot10^{-6}$. Add the same $P$ with coefficient $(1-128|t-71|)_+$ in the original link clock. On this support the newly constructed input is identical to the original one before this addition. Thus the [explicit bridge estimate](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md#an-explicit-clock-width-for-both-full-motions) applies, including the curvature and movement margins. On the affected labels before adding the field, Markov's inequality on the last cubic link bounds the relative squared-speed error against $H_0$ by $(72/128)111$ ppm in that short time interval, since the difference vanishes at 71 and has degree at most six. The extra error from the bridge is below $.187018$ ppm there. Hence the bound against $H_0$ remains below 111 ppm. Now compare this repaired motion to $H_1$, using $H_1\succeq(1-\eta)H_0$. The uniform bound in ppm is at most
$$
                   \frac{111+.127058}{1-\eta}<111.127073 .
$$
The additional displacement below $.000000595$ also fits the cone. Both endpoints and axis trajectories are unchanged by this last operation.

| Data | SHA-256 |
|---|---|
| Archive 16817385372 | 47c7bdc46d9d0caf5d7ff506c80d1d717959e42f6448a9e879fd81626ebfd8ad |
| Input retained.npz from archive 16808344788 | e8d5ac29fcedc298782e9f1b3e44249ecac2cebe2d53e3e691556086335d7954 |
| Little-endian 64-bit integer rows, lexicographic indices | 38eed2a6e2304b2a3631e854894a6d0855f63ea5881261cc195d99a1c6fc0b06 |
| physical-knots.npz | 9d9650c1a390be643cb6d5bb2162faf23354176e5a1276bb384f344cf12e5b18 |
| full-retest.json | 03c20f7b82a4603b3a6a9a5f2af23e99889c01a0ca4eb35e924974411808a437 |
