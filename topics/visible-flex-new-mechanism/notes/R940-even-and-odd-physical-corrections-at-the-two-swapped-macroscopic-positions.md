# Alternation at the macroscopic pair

## Six full Cartesian corrections

[Source](https://github.com/Rogerhu12/math-research-public/blob/3d47f3ba690120d339fc08785892a0733823db21/topics/visible-flex-new-mechanism/scripts/r940_alternating_the_even_and_odd_actual_position_fields_on_the_exchange_pair_of_macro_spheres.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3d47f3ba690120d339fc08785892a0733823db21/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49402248077](https://github.com/Rogerhu12/math-research-public/actions/runs/49402248077), job 152054929740. Archive 16813997225 SHA-256 6c3be7e6853273cf4d3ef5d078729f660da6fe90567df9268d7e7e384b08bb47. The exchange-bisection.npz SHA-256 is 0cb0c524870351305db54140497dc5b59011438fcab86a3fbb3c3bf491b122da, control digest 95815a70a127f205580743a06fb08c3b4bf202afcec67c4d9397f79f250d415c.

Use the first position $F$ of the original [eleven-region motion](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes), with control digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe. Compare with its material and spatial exchange $\widehat F$. These calculations use neither a diagonal length correction nor the changed turn profile of the positive waist experiment.

Apply the [alternating equations for $D,H$](../results/R940-the-even-cartesian-position-and-two-square-roots-determine-an-exchange-motion.md#affine-equations-for-alternating-physical-solves) in 36,343 physical coefficients on the 120 angular and 102 radial spans. The even subspace has dimension 18,222 and the odd subspace has dimension 18,121. The implementation uses the signed permutation $2P_+-I$ of the coefficients, with $P_+$ the orthogonal projection onto the earlier central symmetry space. A direct evaluation on random vectors from both subspaces checked parity of position and the five derivative columns, with relative errors below $2.4\cdot10^{-14}$ in the script's normalization.

Freeze the arithmetic mean $H$ for the pressure search at the beginning of each parity step. In each row the half difference $D$ varies linearly in the increment. Testing just the upper eigenvalue at *both* material feet covers both signs, since the half difference at the exchanged foot is the negative of the pullback. Accumulate active directions, all-direction curvature supports, initial radius, axial gap and displacement rows. Check candidate positions by their actual nonlinear paired price with the new arithmetic mean. There were 21 pressure rounds for each of the first two parity steps and 13 thereafter. The true initial and subsequent paired prices in ppm are as follows. The first grid is used for fitting.

| Changes | Last parity | $960\times6$ | $1200\times8$ | $1440\times11$ |
|---:|---|---:|---:|---:|
|0| |74.208|74.330|74.410|
|1|odd|46.978|51.032|50.697|
|2|even|46.663|50.911|50.579|
|3|odd|45.781|50.155|49.843|
|4|even|45.730|50.163|49.830|
|5|odd|44.866|49.082|48.822|
|6|even|44.619|49.222|48.941|

For both evaluation grids the best saved row is 5. At the latter grid this row gives a half-chord difference .896535905, maximal radius 1.493221102, displacement window .000151765 and focus .999124327. Its price peaks near $(v,\phi)=(.272991,.861756)$ with a reflected copy. The two axial Gauss curvatures are still different, approximately 8.31393 and .93765. An exact solution with the interchange as an intrinsic symmetry would have to change at least one of these two-jets. In particular these data do not give an exact exchanged pair. All prices and geometry bounds in this section are numerical samples. This paired problem has no clock connecting its endpoints and the arithmetic mean changes between steps.

## Refinement in 101423 physical coefficients

[Source](https://github.com/Rogerhu12/math-research-public/blob/fc364430f48fc598225345d4f13fb1a856fc64ff/topics/visible-flex-new-mechanism/scripts/r940_two_finer_parity_spaces_and_the_even_immersion_at_the_macroscopic_exchange.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/fc364430f48fc598225345d4f13fb1a856fc64ff/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49404074093](https://github.com/Rogerhu12/math-research-public/actions/runs/49404074093), job 152061404384. Archive 16815568876 SHA-256 e726607b3f1f4fc300e16037cd122c997bd971698d0a3ceae7a34301ddc4467e. The exchange-bisection.npz SHA-256 is 638a9afff44cc2bc2167903f6d10eb3d328e24b2eafe4eff8d47f12e774e0bda, control digest cf5d1fffa1a36e3861216a8d83fdd2137f20250ce1fc1bcea49cd5353dd58439.

**Numerical observations.** Start at row 5 from the preceding experiment. Add a second basis with 240 angular spans and 142 radial spans, inserting midpoints in original intervals 39 through 78 inclusive. Its odd and even subspaces have dimensions 50,641 and 50,782. The two normalized parity tests on all six derivative arrays gave maximum residual below $3.1\cdot10^{-14}$. Sample on $1200\times 8$ with 29 rounds for each of the first two steps and 17 for each of the last two. Reconstruct every saved field on two independent sample sets.

| Row | Change | Fit ppm | $1440\times11$ ppm | $1680\times12$ ppm |
|---:|---|---:|---:|---:|
|0|previous row 5| |48.822|49.083|
|1|odd|33.549|35.227|34.959|
|2|even|32.421|35.365|35.154|
|3|odd|31.776|34.786|34.169|
|4|even|31.560|34.714|34.298|

At row 4 on the last grid the maximum focus is .998979, the radius 1.49322489, the axial gap .896592378 and the reference displacement window .000193966. The two axes still have Gaussian curvatures about 8.24928 and .86740. The improvement changes the endpoint shapes, leaving a mismatch at the level of the second derivatives.

For the [even position test](../results/R940-the-even-cartesian-position-and-two-square-roots-determine-an-exchange-motion.md), let $A=dU,\ B=dV$ be the two differentials in the common materials. Compare $W=A^\top A$ with the current mean $H=W+B^\top B$. The minimum eigenvalue of $W$ relative to $H$ on the final $1680\times12$ mesh was .62507367. In an oriented $W$-orthonormal frame write the columns of $A$ as $X,Y$, those of $B$ as $L,M$, and $N=X\times Y$. Use
$$
 z=(L\cdot Y-M\cdot X)/2,\qquad
 \omega=(M\cdot N)X-(L\cdot N)Y+zN .
$$
This removes both normal components and the skew tangential part from $B$ by subtracting $\omega\times A$. At that same row and grid the maximum of $|\omega|$ is .774475, that of $|z|$ is .320034, and the maximum operator norm of $B-\omega\times A$ is $25.373\cdot10^{-6}$. These values are sampled diagnostics. Neither immersion of $U$ everywhere nor closeness to an exact pair follows just from these finite tests. The comparison still changes with the fields and there is no connecting clock in this experiment.

## The initial, exchanged and middle positions under paired physical updates

[Source](https://github.com/Rogerhu12/math-research-public/blob/012bab0be98a1fef8aaa8bb41ef13cc475876ba6/topics/visible-flex-new-mechanism/scripts/r940_couple_the_actual_first_and_middle_with_every_odd_and_even_exchange_field_free.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/012bab0be98a1fef8aaa8bb41ef13cc475876ba6/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49414526183](https://github.com/Rogerhu12/math-research-public/actions/runs/49414526183), job 152098473319. Archive 16823841878 SHA-256 ed7ab2cc41570409212ee3dfad8bf5d976cc321285e11569563beca395953de4. The exchange-and-middle.npz SHA-256 is 6f84f0d62cc725d6254dd5b1c88103fef9977db182ca11127ee5bd79f442f002, control digest 7e4df4961d8727111b62afe2ed30707ed593e6f95b2a874b571e4cbbab583775.

**Numerical experiment.** Return to the actual initial $F$ and actual symmetric middle $Y$ of the [eleven-region quartic motion](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). This calculation starts before the positive-turn replacement and before the corrections in the preceding sections. The third position is obtained from the first by the material and spatial axis exchange. The middle remains invariant under this exchange. Thus the errors of both outside positions relative to its true metric have equal supremum on any exchange-invariant grid.

Take the 120-span angular cubic basis on all 102 radial spans. There are 36,343 variables at the first position and 18,222 independent variables at the middle. Each of four updates accumulates 24 rounds of active directional and curvature constraints. Within one update, write $P,Q$ for their respective position changes and $G(X)=dX^\top dX$. Take the largest eigenvalues relative to the current $G(Y)$ of the two convex upper bounds
$$
 \begin{aligned}
 G(F+P)-G(Y+Q)+G(Q),\\
 G(Y+Q)-G(F+P)+G(P).
 \end{aligned}
$$
The subtracted metric in each of these expressions enters only through its affine Taylor polynomial. Both actual new positions enter the line search. At each accepted candidate recompute the maximum error against **the new** $G(Y+Q)$, as well as both curvature checks, displacement, original radius and axial gap. Reset the two linearization points after each outer stage. The stored array contains both sets of accumulated physical coefficients at the five stages. The middle coefficients already include the symmetry expansion.

| Accumulated stages | Working $960\times7$ | Independent $1200\times9$ | Independent $1440\times11$ | Endpoint-pair test on $1440\times11$ |
|---:|---:|---:|---:|---:|
| 0 | 120.212 | 120.208 | 120.280 | 74.410 |
| 1 | 62.672 | 62.899 | 63.072 | 52.767 |
| 2 | 24.912 | 26.097 | 26.060 | 22.268 |
| 3 | 16.421 | 16.711 | 17.004 | 14.515 |
| 4 | 14.508 | 14.745 | 14.937 | 12.677 |

Errors are in ppm. The last column uses the mean of the two endpoint metrics **without** the middle. On the final independent mesh at stage four the middle-reference error peaks at $(v,\phi)=(.275154545,.831213056)$. The sampled focus is .998744805, the maximum frozen-connection curvature quotient at radius .29866 is .999237275 and the maximum displacement from the geometrical reference is .000720150. The initial maximum radius is 1.493222676 and the axis difference .896445349.

The Gaussian curvatures at the two initial axis tips remain far apart, approximately $7.2066854$ and $.2541555$. Both corresponding values at the middle are $.3453057$. They would have to agree under exact isometry in this registration. Thus even the last stage is not an exact three-position input. The table concerns joint changes of the comparison and of the positions. There is no evidence here for convergence to a *fixed* tensor or for the intermediate clocks between these three positions. No global coverage certificate for the curvature, metric or thickness follows from these sampled values.

## The joint update of both parity spaces

[Source](https://github.com/Rogerhu12/math-research-public/blob/847632133ccb9779dfb8ff4bb9fb7e934c5e27f5/topics/visible-flex-new-mechanism/scripts/r940_simultaneous_updates_of_both_exchange_faces_of_the_macroscopic_cartesian_pair.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/847632133ccb9779dfb8ff4bb9fb7e934c5e27f5/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49413441891](https://github.com/Rogerhu12/math-research-public/actions/runs/49413441891), job 152094633288. Archive 16824043729 SHA-256 a12d69c353710fdb3394d205b54731a68f3fa4fa9f0848a527abc6bd082cb7a5. The exchange-joint.npz SHA-256 is 09669ee3207a41695b74e9d1156bfd385e1b61d54cbfc890eca0d18fa2f54bab, control digest f0d196b26cb386a2468dd49f7e2d5af61f29dfb00ffbf5fe4844832bf27e073d.

Take the saved 120-angle row 5 and its 240-angle correction row 4. Keep the same 102 original radial intervals plus 40 additional knots. During this test the whole position correction is free. At every material contact, a variation on the reflected face is the true linear image of the **same** coefficient increment. A random applied increment checks the two row constructions at every outer restart. Evaluate both endpoint Grams against their arithmetic mean. This gives the exact two-position pointwise minimax price because the two errors are opposite, and the worst generalized Rayleigh direction saturates the scalar two-value bound. The mean varies between trials.

On a 1200-by-8 work grid the maximum errors after four rounds of 24 updates are 26.25419, 9.83300, 6.63914 and 6.57187 ppm, starting at 31.55974. The independent checks give the following values in ppm. The last two columns use the denser check.

| Saved stage | 1440 by 11 | 1680 by 12 | True focal quotient | Original frozen connection |
|---|---:|---:|---:|---:|
| 0 | 34.714 | 34.298 | .998978 | .998601 |
| 1 | 26.353 | 26.312 | .999282 | .999064 |
| 2 | 9.781 | 9.624 | .999290 | .999141 |
| 3 | 7.497 | 7.631 | .999307 | 1.007159 |
| 4 | 7.354 | 7.407 | .999314 | 1.007092 |

The covariant guard in the optimization is reset at each outer step, while the holdout column uses the connection at the seed before the 240-angle correction. Thus the last two stages fail that original sufficient condition, even though the actual principal curvatures sampled at radius .29866 stay within bounds. At stage 4 the denser grid gives a maximum radius 1.49322501, difference of axis intercepts .8965896759 and maximum movement .000619531. The relative smallest metric eigenvalue for the arithmetic **position** midpoint is .62609435. This checks its immersion only on that grid.

A remaining exact obstruction at stage 4 is the initial pair of axis curvatures, approximately 4.52072024 and .47222448. Under exact material exchange the curvature there must agree. This two-position reduction has neither a frozen target nor a middle-position constraint. The values give no whole-domain or whole-motion certificate.

## One unchanging physical middle and the four tangent constraints

[Source](https://github.com/Rogerhu12/math-research-public/blob/a5400f76149e9e96205aeedd5f40df6ab891d39b/topics/visible-flex-new-mechanism/scripts/r940_the_fixed_middle_with_both_metric_jets_locked_and_negative_axial_crossings.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/a5400f76149e9e96205aeedd5f40df6ab891d39b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49422630139](https://github.com/Rogerhu12/math-research-public/actions/runs/49422630139), job 152126722288. Archive 16827050719 SHA-256 527400cc9fcbbe8fa2405269a7ed2f24378bae66509849a4d48e0ef51f73c2b5. The fixed-axis-position.npz SHA-256 is e7e890cadfa3be4f3a0896b7b1148914bb844e1668d7bcd98c6bfb556b99a01c, control digest 703f282392be857b40fdfc9df8b2eaceeeb6da9bb3753ead23bddf3e3e2f5e3e.

**Numerical measurement.** Take the last saved pair of the earlier three-position calculation, including its unchanged middle $Y$. On the first position use the four linear controls given by the two nonzero tangent components at each of the positive horizontal axis feet. The differences needed in the order of the two coordinates at the $x$ tip, then those at the $y$ tip, are approximately $(5.04334,-5.08485,-4.33676,-3.55946)\cdot10^{-6}$. The angular derivative at the second foot uses the original increasing angle. For control trace $L$ and energy normal matrix $A$ use
$$
           A^{-1}L^T(LA^{-1}L^T)^{-1}d.
$$
Clean the four linear equations at indices $24241,12240,24360,239$ and project each subsequent increment by $I-E(LE)^{-1}L$, where $E$ selects these columns. The initial linear residual was below $10^{-21}$. This aligns the two observed tangent components at both tips. It places no restriction on the two separate normal second derivatives at either tip.

Keep the **same** $Y$ during all five subsequent relinearizations. At each outer step allow both signs of the spectral error and put the affine lower bound of the Gram at that step's current position into the second inequality. For the comparison in the table use the actual re-evaluated Gram on each grid. These are the third numbers in the logged field mu, in ppm.

| Stage | 960 by 8 work | 1200 by 10 check | 1440 by 11 check |
|---|---:|---:|---:|
| Tangent correction alone | 15.8114 | 15.8114 | 15.8114 |
| 1 | 12.6121 | 13.4937 | 14.0155 |
| 2 | 11.6213 | 13.3614 | 13.9269 |
| 3 | 11.4541 | 13.2842 | 13.8271 |
| 4 | 11.4467 | 13.2876 | 13.8380 |
| 5 | 11.4459 | 13.2912 | 13.8417 |

The denser check stops improving at the third stage. At stage 5 it gives true focal quotient .999674154, maximum shift .000740821, maximum initial radius 1.493223007 and intercept difference .896441582. On this last grid the second entry of mu at stage 5 is **94.5385 ppm**. This is the upper estimate obtained by testing the accumulated lower affine inequality at the original starting position. The solver updates that lower support, so the accumulated bound may be much looser than the actual Gram. No comparison tensor was changed by this distinction.

The panel rows in this job are auxiliary trials using interpolation of the six sampled jets on the first cell and a wider trial correction. The table uses the actual exported **uncorrected** positions and omits those trial alterations. The [small saddle construction](../results/R940-a-certified-saddle-at-each-horizontal-axis-of-the-fixed-three-position-comparison.md) defines a second fixed comparison agreeing with $Y$ off four tiny squares. Its actual initial corrections need separate enclosures. No new all-time or whole-sphere conclusion follows from these grids.
