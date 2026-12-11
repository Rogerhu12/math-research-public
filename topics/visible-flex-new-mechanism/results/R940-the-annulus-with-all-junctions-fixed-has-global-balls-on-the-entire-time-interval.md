# The fixed-junction return is embedded and has both ordered normal balls at radius .914 for the entire path

On the [21.5-unit construction](./R940-a-continuous-return-with-every-ruling-direction-and-material-junction-fixed-on-the-whole-time-interval.md) the continuous family consists of embeddings and satisfies
$$
 2R|\langle N(P),Q-P\rangle|\le |P-Q|^2,\qquad R=.914
$$
for every ordered pair at every phase. The initial annulus has diameter below $8.39$. A closed extension retaining this initial annulus and satisfying the required reach would have $D_0>8.9058$. The diameter of the initial set of centers $P-.92N(P)$ plus $1.84$ is below $8.958$. That last comparison is only a geometric size bound for a subset at a specified shift. We have not used a $.92$-ball assertion for the whole surface.

## Computation on the continuous path

The [script](../scripts/r940_uniform_normal_balls_and_diameter_bounds_for_the_actual_nine_stationary_rulings.cjs) and [parameters](../computations/20261211-true-balls-against-both-moving-plates-with-stationary-junctions.json) for run 48697527532 use stationary.json of run 48697010808, SHA-256 30e0869c78767917f2265d6d7ee0a96fdbc9d787511a1b6af8c6a39037603393. Use Node with the parameters and an output directory, supplying that file at the configured input path. Output bounding.json has SHA-256 9f38392e6c11d1f344b5a7df22b93d66a261a301db0616a2993feb953f492205. The box calculation rechecks every transverse contraction using the physical prescription of the parent. All 2,048 time cells passed without further time subdivision. There were 2,825,298 tests of individual pieces or pairs including attempted parents. Before the final arithmetic reservations the smallest plate and remote return margins exceed $.00003829$ and $.00001005$, respectively. The axial lower bound is greater than $-.728$.

Use the [continuous center enclosures](./R940-both-translated-sheets-of-the-exact-moving-annulus-are-separated-and-bound-the-initial-diameter.md) with these changes. Work on the entire signed interval. Take material corners at $v=\pm.06$. For dyadic interior cuts use the same half-ramp displacement and exact plateau rotations. Even $L/32>.00072$, so the positional vertex allowance $.0000008$ and the end-cell angular allowance $.00078$ suffice as before. The rolling coefficient bound $1.070$ is below the interpolation bound $1.078$ used there. Use the same midpoint tightening with transverse radius $3.1\cdot10^{-6}$, computing derivatives on the original full-time cell and using its central predictor with $10^{-12}$ padding for the midpoint evaluation. Endpoint predictors have magnitude below 20. The arithmetic slack for unit support directions, the projected interval formulas, the length tests and the dyadic corner bounds are as in that calculation. In particular an unrounded strict support margin of $.00001$ more than covers the rounding in extracting scalar extrema from the interval balls.

## Pairs on the return

For remote patch pairs separate centers at $+R$ on one patch from centers at $-R$ on the other, at distance **strictly greater** than $2R$ in both orders by the four-corner supports. This implies the required ordered inequalities by the triangle inequality and precludes coincident positions. Index connectors and turns alternately, starting with connector zero, and merge the two halves of the middle connector. A pair spanning at most two turns, including outer planar portions, uses the [two-turn comparison](./R940-one-common-planar-projection-separates-opposite-centers-across-any-two-successive-cylinders.md). Its hypotheses hold since each curved section length is at most $.70$, its total angle at most $.70(1.070)<\pi/4$, and each connector between unequal slopes is at least $.06|q_i-q_{i-1}|+.003$. The merged central connector has length $.006$ and identical slopes. The projection proof applies when a whole turn happens to have zero curvature. It gives a strictly positive separating tangential component for positions on the two turns across a gap, using the same $x_i$ argument without shifting either point. Within a single cylinder including planar extensions, projection on the mid-angle and the ruling separates any two different labels. This proves injectivity also in the local comparisons.

## Both plates, including the regions of large width

The new first cut is $u=a=3.915$ at every time. At its center $P_0$ use the frame $T_0,V_0,N_0$ of the closure proof. Enlarge the right plate to
$$
 P_0+\xi T_0+\eta V_0,\qquad \xi\le0,\quad -\infty<\eta<\infty .
$$
It contains the entire straight right plate by the affine formula there. For every return patch beyond the first connector and first turn take $(h,k)=(\pm R,0),(0,\pm R)$. Project each translated vertex $P+hN$ onto the pair of coordinates
$$
 (T_0\cdot(P+hN-P_0),\ N_0\cdot(P+hN-P_0)-k).
$$
These are moving directions. Enclose both dot products by interval arithmetic and add both radii to the vertex uncertainty, plus $10^{-11}$ for forming the translated center. A unit-ball support vector with nonnegative first coordinate bounds the entire shifted half-plane above by zero. Lower support of the patch must exceed $R$ after subtracting the interpolation allowances. This proves both orders and strict separation. The fixed half turn handles the left plate.

The adjacent connector is coplanar and meets the plate along just its starting section. For the first turn, use the single-section calculation of the two-turn comparison. Starting from the initial ruling of that turn, for section distance $l$ into the turn let $x$ be the section coordinate of the point or its signed translate, $0\le x\le2l$. Its $T_0$ coordinate relative to $P_0$ equals
$$
 g_1-q_1v + (x+q_1^2l)/\sqrt{1+q_1^2}.
$$
This is at least $.003+x$ since $2(\sqrt{1+q_1^2}-1)\le q_1^2$. Its normal coordinate is the section's own normal coordinate. Thus every opposite-center comparison against the plate follows from the single section comparison against its starting point, with extra tangential separation, regardless of the plate's width. This also separates unshifted positions.

The curved core, including up to $|x|=1.725$ in directrix coordinates, has axial coordinate below $-2.35$ for unshifted positions and both translates, by the original directrix estimate. Both translates on the return are above $-.728$, hence so are unshifted positions by averaging. The difference exceeds $R$. This covers both ordered ball comparisons and rules out coincidence. On the entire central portion including the plates the directrix itself has monotone turn below $\pi$ and curvature at most one. Use the single extrusion estimate as before. Compactness now upgrades the injective immersions to embeddings.

## Initial diameter

Use the [initial center and chord calculation](./R940-both-translated-sheets-of-the-exact-moving-annulus-are-separated-and-bound-the-initial-diameter.md) on the new return with its current width and corner enclosures. The initial phase is $-.43$, so for the central extrusion alone negate the axial extrusion coordinate $Y$ in the earlier positive-angle calculation, including on the witness at directrix coordinate $1.514$. This does not reflect the new asymmetrical return. The core cover with the larger old width is valid by inclusion. The base witness at $Y=-3.163$ has $|u|<3.18$, $|v|<2.2445$ as before, unaffected by the narrowing. The script uses 1,256 vertices for the upper estimates, giving upper bounds $8.38632$ on diameter and $8.95752$ on center spread plus $1.84$. The iterative lower bounds from the base and actual return feet, allowing either inward orientation and using the reach requirement at each step, exceed
$$
 8.14428,\ 8.83179,\ 8.89794,\ 8.90505,\ 8.90581,\ 8.90589.
$$
The initial diameter budget for a closure using this certificate and the existing material lower bound can therefore be sought between $8.9058$ and $9.14$. This is a target interval for further construction. Neither the annular ball inequalities nor these size comparisons give the missing disk-to-disk or disk-to-band tests.