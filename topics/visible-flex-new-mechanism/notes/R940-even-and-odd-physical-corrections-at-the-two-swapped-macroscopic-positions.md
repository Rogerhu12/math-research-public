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
