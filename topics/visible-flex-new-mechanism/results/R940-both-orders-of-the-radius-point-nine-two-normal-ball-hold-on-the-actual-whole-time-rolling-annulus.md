# Both ordered normal-ball inequalities at radius .92 on the entire moving annulus

On the [continuously closed 21-unit family](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md), at every signed phase, every two points $P,Q$ and every choice of unit surface normal $n_P$ satisfy
$$
  2(.92)\,|(Q-P)\cdot n_P|\ \le\ |Q-P|^2 .
$$
This holds all the way to both rims. It concerns the surface normals and does not claim reach for the annulus as a set with boundary.

## Computation and proof

Apply the [four-corner test](./R940-four-corner-enclosures-for-the-complete-annular-ball-test-including-the-oblique-gaps.md) directly to the **same** 1,672 transverse intervals. The [script](../scripts/r940_test_both_ordered_balls_on_every_time_box_of_the_closed_rolling_annulus.cjs) and [parameters](../computations/20261211-uniform-normal-balls-on-the-two-plates-and-all-turns-of-the-rolling-return.json) for run 48683178715 take family.json with SHA-256 7a0ff8592946a376f90b923d4cfbe8eabe03910d568466e55a95d4033fef491a from the continuous closure calculation. The output annulus.json has SHA-256 4afe53c8146397c0e3a46698c59bafc480e85191f9be5efe3d663a32034d7658. Use Node with the parameters followed by the output directory as arguments. No new interpolation, root estimates or refitted controls intervene. The four-jet box code is imported from the closure calculation. Position, tangent, second tangent and normal at every joining ruling are retained as balls in the exit-centered frame. On the second half, reflect positions and normals by the same half turn. In the material label use $z\mapsto 2S-z$, with $S$ the midpoint value and the two extreme $v$ values interchanged as a set.

For each time box the first half has nine planar connectors each followed by a turn, and a final half-gap. Number the resulting 38 patches in their full order from zero. The program checks the individual spreads and the reverse separation condition for all ordered patch pairs. For the remaining forward differences it uses the support margins of the four-corner test. Direction proposals come from normalized differences of the averaged translated patch vertices, and candidate multipliers from the sixteen linear inequalities. Candidate multipliers are checked by re-evaluating the margins. For the positive exit plate, take
$$
 J=(\cos\gamma,0,\sin\gamma),\qquad N_0=(\sin\gamma,0,-\cos\gamma).
$$
Use the half-plane supports on patches 2 through 35 inclusive, hence also on the far side of the return. Check the opposite plate by symmetry. The other four patches against both plates follow from the [actual first-turn comparison](./R940-the-first-turn-has-both-tangent-balls-even-against-the-whole-oblique-flat-wing.md). All core pairs and all mixed pairs involving the curved core follow from the [core and plate reduction](./R940-all-mixed-normal-ball-tests-of-the-even-roll-reduce-to-two-flat-graphs.md).

The direct distance test and the four translated tests are alternatives. On failure the patch is split in the midline fraction, first using the longer side when both can be split, to depth at most three on each side. A pass uses a margin greater than $10^{-5}$. For $R=.92$ there were no unresolved time boxes, with the following minima of the accepted lower tests.

|test|lower margin before final rounding allowance|one-based box|zero-based patch indices|
|---|---:|---:|---|
|exit plane|$.00002249$|1668|3, fraction $[1/4,1/2]$|
|other return patches|$.00007476$|359|29 and 36|

The table rounds down. The first accepted radius already covers all smaller radii by monotonicity.

## Numerical safeguards

All turn and ruling vertices use the same ball operations and Taylor bounds as the continuous closure proof. The sum of coordinate radii bounds the Euclidean uncertainty. Interpolation and substitution errors are those of the four-corner proof. In the support tests a computed direction has squared norm checked below $.99999999999$ and the plate support's first coordinate is nonnegative. A multiplier is used only in $[0,10]$ and all inequalities using it are checked anew. In particular, no precision assumption is made about an optimizer for directions or multipliers.

The plate test uses center values for $\sin\gamma,\cos\gamma,X_0$, checking their radii below $10^{-8}$. Positions and labels at vertices are checked within 30 in each coordinate, normal components within 2, and position and normal radius sums below one. Thus in the two planar dot products the total error from these three frame quantities is below $2\cdot10^{-6}$: each planar component uses two factors of error at most $10^{-8}$ against coordinates of magnitude below 35, plus the origin error. The units and original exit coordinate satisfy $|X_0|<1.1$. Other arithmetic after the ball evaluations is on short sums and products with bounded magnitudes. For each recomputed linear support bound, fewer than 200 binary64 additions or multiplications on absolute term sums below $10^4$ cost less than $10^{-9}$ in absolute error. A standalone longitudinal exclusion uses $2.809999$ in place of $2.81$, as does the stronger constrained test. These allowances fit inside the acceptance margin. Finally, the local straight-segment proof uses the curvature of the exact root family and drops all longitudinal differences below $2.81$ without discretization.

This verifies the ordered balls for the given subset in any closed extension that preserves it. All terms involving new material in either cap, as well as the common metric on those caps, remain separate requirements.
