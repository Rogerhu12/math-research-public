# Coupling the two nonflat wings, the physical cap and both signs of translated centers

The [script](../scripts/r940_solve_the_new_nonflat_front_and_two_translated_center_constraints_on_the_rolling_sphere.py) and [parameters](../computations/20261211-negative-front-collars-and-normal-center-contact-in-the-entire-disk-system.json) for run 48692221633 use half-24.json of run 48674838114, SHA-256 4fe7204922d9d6eb5df916d79464aa07313517a6ea7f2efe44628948fbbcaff9. Reproduce with the parameter file and an output directory as the two arguments, from the repository root with the configured input. The saved one-disk-j.npz files in order from j=0 to 3 have the following SHA-256 digests.

- 1b728dc6265d5ab1b4f5e4964f29979e653d8f7d70066f5031f05c5590336cd6
- fc1a98250e1e7b6ff10f5c5475e5ff330d0a16e89d185c00f6a5705cdf48be45
- de591efaee6ba2e92740f1567e5976000a85632a65e9c90b0ba8b642022472b0
- d41bb2509e86acf64e8252cdc7bd8b30e35590df496b119fb09934f7f761bd81

The [two new front extensions](../results/R940-the-exact-moving-annulus-has-two-signed-nonflat-wings-with-a-common-warped-metric-and-controlled-normal-balls.md) enter through their actual position and both first and second derivatives. The two scalar primitives are integrated by a 16-panel composite Simpson rule. These approximate evaluations of a known smooth integrand belong to the finite solve. In the seam gauge the drift angle acquires a positive localized term of amplitude $.32$ where the new width decreases, and the opposite sign on the other half. Thus $\cos z-w'\sin z>0$ since $|z|\le.52$ and $w'\sin z\le0$. The free disk and its half-turn copy use the same material coordinates.

For a signed shift $h=\pm R$ let $P_h=X+hN$, where $N$ agrees with the annular normal. At every disk site find its nearest oppositely shifted center separately among the fixed annular sites, the opposite disk and the same disk. Use the positive part of
$$
 (4R^2-|P_h-Q_{-h}|^2)/(4R).
$$
Including the site itself in the last set is harmless: the self-distance is exactly $2R$. For a test vector $L$, if its tangential projection is $sA+tB$ in the two derivative columns, then
$$
 L\cdot dP_h=L\cdot dX-hN\cdot(s\,dA+t\,dB).
$$
For the transported partner pull back $L$ by the orthogonal half turn and use its own shift and derivative columns. This differentiates the active pair exactly away from a tie. At a tie the Jacobian selects one pair and the trial residual recomputes all three minima. Only the initial phase has the additional hinge on an enclosing ball for the inward centers. This sufficient target is restrictive; it is not an estimate for all possible diameters.

## Independent checks on the actual disks

Use the boundary lift and free positions from the [first disk computation](./2026-12-11-area-collapse-of-a-free-full-disk-on-the-twenty-one-unit-roll-despite-a-small-absolute-mean-square.md), with 16,384 angular boundary samples. Phase offsets are $-.43,-.215,0,.215,.43$. Rebuild the independent verification grid with 5,841 sites per fitted disk after each stage. Compare to the arithmetic tensor mean on the five phases at each stage. The focal column uses $R=0.915$ times the maximum absolute principal curvature. Area and absolute component RMS are measured after division of the two polar frame columns by 3.61 and 3.55. The last two columns are on a separate sparse physical point cloud with both half turns. They record a sampled initial diameter lower estimate and the largest sampled $2R|N_p\cdot(q-p)|/|q-p|^2$ in the tested orders, not upper certificates.

|stage|relative peak|focal|least area|absolute RMS|initial chord|ball ratio|
|---:|---:|---:|---:|---:|---:|---:|
|0|1.3245250|4.3359686|0.4692626|0.6926681|8.5703903|2.8587224|
|1|1.1070325|5.6577913|0.4194665|0.2632385|9.1559225|2.3679142|
|2|0.9935308|2.9913142|0.3035238|0.2409526|9.2104539|1.7171907|
|3|0.8792155|1.4105788|0.4775211|0.2362792|9.2194639|1.1378956|

At labels 42, 126, 210, 294 use the true new boundary lifts and cubic interpolation of the final free coefficients, compared against the **unchanged** five-phase final mean. This gives relative peak 0.7158229, focal ratio 2.2996580 and least area 0.4799829. The largest absolute discrepancy in the three centered checks on a directional derivative of the objective was 1.8817e-6. Replacing only the angular boundary input by every other sample at fixed final coefficients and comparison tensor gives relative peak 0.8791647 and focal ratio 1.4106536. The largest change among the three fieldwise second derivative sup estimates is 2.2239134. Thus a small change in a sampled spectral peak would not ensure resolution of the second derivatives.

The cap now has initial sampled chord 9.2195, down from 11.1501 on the [older geometry without these constraints](./2026-12-11-the-principal-curvatures-and-both-spectral-ends-in-the-complete-free-rolling-disk.md). This is not a diameter certificate and the initial enclosing-ball target is too restrictive even on the known annular samples. With the specified center at distance 2.9 on the half-turn axis the maximum inward-center distance there plus $R$ is 4.643118, exceeding half of 9.11. This diagnostic is separate from the one-sided disk site costs. The validation still fails focal, two-point and common-metric tests. The radius 4.643118 is an estimate at the chosen center only. In particular it does not contradict the bound on the spread of the initial centers of the narrower annulus.
