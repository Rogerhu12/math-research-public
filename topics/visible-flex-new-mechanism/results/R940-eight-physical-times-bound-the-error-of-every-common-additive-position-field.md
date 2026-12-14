# Eight time slices bound the error of every common additive position field

**Proved.** Keep the physical positions, labels and spatial frame of the [eleven-patch quartic motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). For each candidate let $Y_t=F_t+P$, with any one $C^2$ vector field $P$ from the closed material sphere to $\mathbb R^3$. Let $h$ be any positive definite common metric. These candidates have a strictly positive lower bound on their uniform relative spectral error if their initial diameters are bounded and their initial spheres have reach at least one tenth of their respective diameters. Both $P$ and $h$ may change along a proposed refining sequence. The diameter bound follows already from the required material displacement ratio for this additive ansatz.

## Temporal cancellation and an area bound

At a given material site choose finitely many times $i$ and signed real weights $a_i$ satisfying
$$
\sum_i a_i=0,\qquad \sum_i a_i\,dF_i=0,\qquad \sum_i|a_i|=1.
$$
The weights may depend on the site. With $Q=\sum_i a_i\,dF_i^\top dF_i$, expansion gives $Q=\sum_i a_i\,dY_i^\top dY_i$. If every induced form lies between $(1-e)h$ and $(1+e)h$, then $-eh\preceq Q\preceq eh$. Consequently, in any material chart,
$$
\sqrt{|\det Q|}\le e\sqrt{\det h}.
$$
The left side times coordinate area is a density even for an indefinite $Q$. It can be integrated on any measurable set of sites, using measurable choices of weights. Write $I$ for this integral. The initial metric comparison gives
$$
I\le \frac{e}{1-e}\operatorname{Area}(Y_0).
$$

A closed embedded $C^2$ sphere of diameter $D$ and reach at least $D/10$ has area at most $(107/75)\pi D^2$. Indeed, take $0<s<D/10$. Normal integration on both sides of the surface and Gauss–Bonnet give tube volume $2sA+8\pi s^3/3$. The tube has diameter at most $D+2s$, so the Euclidean isodiametric inequality bounds its volume by $\pi(D+2s)^3/6$. Let $s$ increase to $D/10$. Thus
$$
e\ge \frac{I}{(107/75)\pi D^2+I}.
$$
In the additive family the material displacement after optimal registration at any time is no larger than $\sup_p|F_t(p)-F_0(p)|$, using the identity as a competitor. A required ratio of $0.3$ bounds the new initial diameter by $(10/3)\max_{t,p}|F_t(p)-F_0(p)|$, independently of $P$.

A sharper area comparison applies if $Y_0$ is within pointwise distance $\eta$ of $F_0$. For $s<\operatorname{reach}(Y_0)$ and $s+\eta<\operatorname{reach}(F_0)$, its $s$-tube is contained in the $(s+\eta)$-tube of $F_0$. The same volume formula gives
$$
\operatorname{Area}(Y_0)
 \le (1+\eta/s)\operatorname{Area}(F_0)
 +\frac{4\pi}{3s}\big((s+\eta)^3-s^3\big).
$$

## A nonzero determinant on the actual material sphere

Use the left angular cell 6 and radial cell 50, outside the eleven position changes. The source retains the original 285 coefficient records of the eleven-patch motion and the entire compact-pulse and cubic history. The test site is $x=-306890212/10^9$, $f=103048978/10^9$ in the local angular coordinate and radial fraction. Use the original spatial positions at these first-half knots.
$$
0,\quad12,\quad29,\quad39,\quad43,\quad49,\quad58,\quad71 .
$$
For each of these knots the two derivative columns are given in the same native frame. The interior-cell columns are the radial derivative divided by $L$ and the angular derivative divided by $C$, with the common spatial scale removed. Passing to actual chart coordinates multiplies the area density by a fixed strictly positive Jacobian on this cell.

At every site form the $7\times8$ matrix with columns $(1,\operatorname{vec}(dF_i-dF_0))$. Multiply on the left by the same seven-by-seven matrix chosen at the center. Compute its eight signed maximal minors and divide by the sum of their absolute values. A positive denominator implies rank seven, hence invertibility of the left multiplier. Cofactor expansion gives exactly the three weight conditions above. In computing $Q$ one may replace $dF_i$ by $dF_i-dF_0$ after the weights are obtained. This removes a common affine term. Numerical selection of the times and the left multiplier precedes the interval verification. Every entry of that multiplier is taken at its exact binary64 value during the interval calculation.

The [interval script](../scripts/r940_balance_eight_actual_position_differentials_and_verify_a_nonzero_area_stress.py) at commit 329666975f24785268d7ca25cba119e834137287 gave the following determinant in the native frame.
$$
-1.81524938087093058340\,10^{-9}\ \pm\ 4.41\,10^{-30}.
$$
The [strict rectangle test](https://github.com/Rogerhu12/math-research-public/actions/runs/49377236999) at commit 58ed5c4ff51ed6454d03f084e4bec21da93a20fc used half-width $10^{-11}$ in both local coordinates. Throughout the rectangle it enclosed $|\det Q|>1.67738\,10^{-9}$ and $\sqrt{|\det Q|}>4.09558\,10^{-5}$ in the native frame. Positivity at the center also gives such a rectangle by continuity. Integration on any sufficiently small such rectangle gives $I>0$. This proves the claimed error floor. It also excludes a literal identity $dY_t^\top dY_t=h$ on all eight times without any area or reach hypothesis.

## Magnitude measured on wider regions

The [whole-sphere numerical test](../scripts/r940_project_the_true_time_jets_against_a_common_position_change_and_integrate_the_area_cost.py) used 143 first-half clocks and continuous real weights selected by a singular value decomposition at each site. It sampled all eight material octants by mirror symmetry of the original maps. With $D\le2.986596$ the two integration grids gave 6.222 and 6.253 ppm on the diameter-only comparison. With $s=.2985$, $\eta=.000075$ and the corresponding sampled initial areas, the two estimated lower bounds were 10.777 and 10.835 ppm. These are quadrature estimates in [run 49375646943](https://github.com/Rogerhu12/math-research-public/actions/runs/49375646943). Establishing a bound above 1 ppm from this integral requires enclosing its contribution on a larger part of the sphere. Time-dependent physical fields alter the cancellation equations and remain available for the macro motion.
