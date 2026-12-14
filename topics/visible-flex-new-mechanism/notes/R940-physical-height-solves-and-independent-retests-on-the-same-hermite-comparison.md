# Physical height solves on one Hermite comparison

**Numerical experiments.** Use the same [calibrated 40-span controls and Hermite comparison](./R940-square-densities-and-the-shear-of-the-physical-octants.md#solving-omitted-clocks-separately-with-the-unchanged-hermite-tensor). Each calculation recovers an actual spatial height, two inverse material coordinates and a scalar restoring the physical area by quadrature. The comparison is held fixed. Each independent retest uses the actual inverse-map differential and physical two-jet. The common Hermite data describe the numerical comparison in the chosen chart. No all-space smoothness or complete spectral certificate is inferred from these finite tests.

The angle count is the number of intervals in one quadrant. The radial count gives sites per each of the 102 spans. The focal margin is $1-.29871\max_i|k_i|$ for the corrected position. The movement is the maximum sampled norm after the final area adjustment. The slope is the maximum sampled operator norm of the graph differential on the old tangent plane before that adjustment. The peak coordinates are given on the original side of the inverse material map. Unless stated otherwise the scalar area adjustment is recomputed separately on each test grid.

Keep the same parent graph archive 16759963874 SHA-256 2895ba83fca678d7b8b5ad9d209bf327b9c84bea6092807f38b46e848c5a9722, retained.npz SHA-256 c476ed439e6c2f825dfd492c428fc0fbb1c8cda6bd695baa8bf601f07aa6989a. Input hashes and the full restoration paths are in the workflows.

## Doubled angular grid with cumulative spatial labels

[Script](../scripts/r940_angular_doubling_and_active_spatial_revisits_at_five_real_graphs_with_one_fixed_hermite_metric.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/20cae9f349260ff1de2fc9902566667cdb28cfc4/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 20cae9f349260ff1de2fc9902566667cdb28cfc4, [run 49304005064](https://github.com/Rogerhu12/math-research-public/actions/runs/49304005064), job 151703484612. Train at 1920 angular intervals and four meridian samples per cell. Always keep the old 960 angle grid. Before each projection group add all labels above $\max(45,\min(63,p-9))$ ppm, where $p$ is the new nonlinear peak. Retain all earlier labels. Recompute the nonlinear constant term and fit the same spatial Jacobian for 260, 160 and 140 steps, respectively. The highest independent price at clock 30 on the 1200 by 7 test is now 87.08140 ppm. It was 84.99073 before. Both maxima occur at $v=.2699$ and $\phi$ about .59167. Thus this angular-only refinement has not reduced the worst test error. The different retests of the same coefficients also show that the maxima need resolution in the meridian variable.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 76.49574 | 0.2855400 | 0.7592182 | 0.0004012 | 0.00001906 | 0.00037839 |
| 30 | 720 | 5 | 82.68662 | 0.6208000 | 0.5868670 | 0.0005858 | 0.00003676 | 0.00087803 |
| 35 | 720 | 5 | 81.32394 | 0.6208000 | 0.5868670 | 0.0009276 | 0.00003170 | 0.00072543 |
| 54.5 | 720 | 5 | 67.96490 | 0.2855400 | 0.8661196 | 0.0080391 | 0.00005819 | 0.00122689 |
| 60 | 720 | 5 | 64.97585 | 0.3421728 | 0.8290314 | 0.0102952 | 0.00005442 | 0.00144885 |
| 0 | 1200 | 7 | 78.03762 | 0.2699000 | 0.3691371 | 0.0003977 | 0.00001906 | 0.00037844 |
| 30 | 1200 | 7 | 87.08140 | 0.2699000 | 0.5916666 | 0.0005846 | 0.00003675 | 0.00087882 |
| 35 | 1200 | 7 | 85.72762 | 0.1783000 | 0.8534660 | 0.0009274 | 0.00003170 | 0.00072547 |
| 54.5 | 1200 | 7 | 67.14917 | 0.2869000 | 0.7513642 | 0.0080388 | 0.00005841 | 0.00123400 |
| 60 | 1200 | 7 | 66.44996 | 0.2869000 | 0.8181231 | 0.0102394 | 0.00005442 | 0.00146026 |
| 0 | 1680 | 6 | 76.95334 | 0.2704667 | 0.3693241 | 0.0003979 | 0.00001906 | 0.00037844 |
| 30 | 1680 | 6 | 83.20669 | 0.2704667 | 0.5909186 | 0.0005857 | 0.00003676 | 0.00087886 |
| 35 | 1680 | 6 | 83.14875 | 0.1785167 | 0.8536530 | 0.0009266 | 0.00003170 | 0.00072552 |
| 54.5 | 1680 | 6 | 69.89731 | 0.2863333 | 0.8667430 | 0.0080386 | 0.00005835 | 0.00123175 |
| 60 | 1680 | 6 | 63.42647 | 0.2863333 | 0.8667430 | 0.0102008 | 0.00005442 | 0.00145715 |

| Object | SHA-256 |
|---|---|
| Archive 16762808466 | 608058c2f42e19fee281e77af56add09c4171e8584421df63bd1d8f394f755d1 |
| retained.npz | f6b63af5bede02c0423852e67a38a450fde0f49d0b097118de0ab3c0c91d6313 |
| retested.npz | 39a1360628e1fefdcd11c2527349d4a85113738f0039e073405b0b86a483d841 |
| Tables | 6d5c956cd7604617daf2991105e85155a91d2aa43169840f09694e974b54df3d |

## A second height with its material compensation

[Script](../scripts/r940_a_compensated_axial_height_and_the_same_fixed_hermite_target_with_real_material_retests.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/79fd13100c08ce531da624ac3ad547a532ca7fd2/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 79fd13100c08ce531da624ac3ad547a532ca7fd2, [run 49305964359](https://github.com/Rogerhu12/math-research-public/actions/runs/49305964359), job 151710362789. Keep the parent graph and add a new physical direction $F-.70e_z$ on the upper half, reflected on the lower half. Remove one additional radial control at the waist, so the new height vanishes through the second spatial jet there. The inverse chart receives $u e$ in coordinates with $e=h^{-1}d(|F-.70e_z|^2/2)$. Compute its first derivatives from the cubic Hermite basis, the comparison splines and the full positional two-jet, with complex differentiation of the pointwise algebraic frame. This is the [finite coordinate version](../results/R940-an-exact-height-and-registration-square-at-a-fixed-metric-on-the-physical-142-link-motion.md#the-finite-coordinate-update-including-the-area-correction) of the compensated height. Only the new column in the linear strain matrix eliminates slope. All nonlinear comparisons use the actual finite inverse coordinate sum and both physical position changes.

There are 19266 coefficients. Use 960 angular intervals and four meridian points per span with projection groups of 240, 150 and 110 iterations. The minimum sampled $q^2$ at clocks $0,30,35,54.5,60$ before the update is respectively about $.192466,.233880,.236732,.384830,.495416$. These belong to the calibrated numerical charts and are distinct from the full-time bound on the uncalibrated sphere. At 54.5 one training trial reached 49.49808 ppm with slope .00199901 outside the intended .0015 window. An accepted intermediate step reduced the training error there to 51.24339 ppm and the 1200 by 7 retest to 66.61865. On that retest the clock 30 error was 87.07262, so the overall worst value again exceeded the parent result.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 79.77390 | 0.2954000 | 0.7810348 | 0.0001515 | 0.00001957 | 0.00041860 |
| 30 | 720 | 5 | 83.50808 | 0.6208000 | 0.5868670 | 0.0001715 | 0.00004137 | 0.00103559 |
| 35 | 720 | 5 | 83.52963 | 0.6208000 | 0.5868670 | 0.0006894 | 0.00002876 | 0.00075003 |
| 54.5 | 720 | 5 | 65.20585 | 0.2855400 | 0.8661196 | 0.0081147 | 0.00006554 | 0.00134723 |
| 60 | 720 | 5 | 64.77783 | 0.3421728 | 0.8290314 | 0.0103918 | 0.00005292 | 0.00147012 |
| 0 | 1200 | 7 | 78.08095 | 0.2699000 | 0.3691371 | 0.0001516 | 0.00001958 | 0.00041864 |
| 30 | 1200 | 7 | 87.07262 | 0.2699000 | 0.5916666 | 0.0001651 | 0.00004139 | 0.00103571 |
| 35 | 1200 | 7 | 84.90224 | 0.1783000 | 0.8534660 | 0.0006870 | 0.00002876 | 0.00075002 |
| 54.5 | 1200 | 7 | 66.61865 | 0.1868000 | 1.2644910 | 0.0081147 | 0.00006566 | 0.00135091 |
| 60 | 1200 | 7 | 66.49383 | 0.2869000 | 0.8181231 | 0.0103372 | 0.00005292 | 0.00147839 |
| 0 | 1920 | 5 | 79.28370 | 0.2954000 | 0.7804894 | 0.0001515 | 0.00001957 | 0.00041863 |
| 30 | 1920 | 5 | 83.68053 | 0.6208000 | 0.5882305 | 0.0001715 | 0.00004139 | 0.00103582 |
| 35 | 1920 | 5 | 83.68835 | 0.6208000 | 0.5882305 | 0.0006894 | 0.00002876 | 0.00074999 |
| 54.5 | 1920 | 5 | 66.32293 | 0.2855400 | 0.8663923 | 0.0081147 | 0.00006554 | 0.00134723 |
| 60 | 1920 | 5 | 64.87413 | 0.3421728 | 0.8287587 | 0.0102704 | 0.00005293 | 0.00147079 |

| Object | SHA-256 |
|---|---|
| Archive 16764535304 | 915c8a9c5a42f29799a51e3cccc77ba044ad19e66bb6d22e839f03b4fd2ddb05 |
| retained.npz | 2b14b6a66a5f57cf6b23b846cf65aea1d4ccddbd8439b1e86537a5502ea2f7fb |
| retested.npz | d8075339a8c4badd79740f109f61424b70e7a6f6b25b0824567e755e3a993305 |
| Tables | 58fd3c3dc60dd532e18a6223a78f53d3131a174b1433308e88856a6737059776 |

## Radial refinement on all 102 intervals

[Script](../scripts/r940_retain_the_radial_middles_of_all_102_true_meridian_intervals_under_one_hermite_metric.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/9a9028f0e415e40ebe3a893ab03063ee5399b3cc/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 9a9028f0e415e40ebe3a893ab03063ee5399b3cc, [run 49306635319](https://github.com/Rogerhu12/math-research-public/actions/runs/49306635319), job 151712735450. At the training stage this run retains the four original radial sites and adds four intermediate ones, with 960 angles. The largest independent test falls to 75.93973 ppm. It occurs at clock 30 and $v=.42$, at a different latitude from the 87.08 ppm peak of the two-centre run. At clock 35 the two finer angular tests already see nearly the same secondary peak next to the waist. All listed focal margins are positive. As in the previous test, the scalar area correction is re-evaluated on each test grid. These are five sampled positions under an unchanged metric, with no bound between the clocks or off the sampled labels.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 75.15863 | 0.9376000 | 0.1025381 | 0.0001595 | 0.00002220 | 0.00068356 |
| 30 | 720 | 5 | 75.68165 | 0.4256600 | 1.1366457 | 0.0003392 | 0.00003323 | 0.00077105 |
| 35 | 720 | 5 | 74.29628 | 0.4156000 | 0.4406956 | 0.0002456 | 0.00003516 | 0.00077138 |
| 54.5 | 720 | 5 | 68.41332 | 0.2855400 | 0.8661196 | 0.0079483 | 0.00005191 | 0.00116255 |
| 60 | 720 | 5 | 63.71297 | 0.2855400 | 0.8661196 | 0.0103226 | 0.00005249 | 0.00146825 |
| 0 | 1200 | 7 | 72.21672 | 0.3702357 | 0.0615229 | 0.0001607 | 0.00002221 | 0.00068357 |
| 30 | 1200 | 7 | 75.93973 | 0.4200000 | 1.1296644 | 0.0003392 | 0.00003323 | 0.00077113 |
| 35 | 1200 | 7 | 74.85423 | 0.0020000 | 0.0759218 | 0.0002465 | 0.00003516 | 0.00077134 |
| 54.5 | 1200 | 7 | 62.81940 | 0.2869000 | 0.8665560 | 0.0079471 | 0.00005191 | 0.00116909 |
| 60 | 1200 | 7 | 61.23675 | 0.1256714 | 1.0642145 | 0.0102627 | 0.00005259 | 0.00147785 |
| 0 | 1920 | 4 | 71.38273 | 0.0210000 | 1.0038370 | 0.0001660 | 0.00002221 | 0.00068357 |
| 30 | 1920 | 4 | 75.47646 | 0.4200000 | 1.1298280 | 0.0003392 | 0.00003323 | 0.00077116 |
| 35 | 1920 | 4 | 74.74596 | 0.0020000 | 0.0760854 | 0.0002541 | 0.00003516 | 0.00077133 |
| 54.5 | 1920 | 4 | 58.32655 | 0.1770000 | 0.0024544 | 0.0079474 | 0.00005191 | 0.00116717 |
| 60 | 1920 | 4 | 57.52780 | 0.1770000 | 1.5683420 | 0.0102240 | 0.00005249 | 0.00147613 |

| Object | SHA-256 |
|---|---|
| Archive 16765205966 | 5013cdf765386d776eb200234380a591e9b37678b91e1d244426701e84fbd18e |
| retained.npz | cb26148ed2d59aadae34d4fbfdeac04b407581c646bdfccb51f8e6d37575206e |
| retested.npz | 3b3fc93a76fd972e06dc710d066ccd0eff706aaea66699c18d4235536f1ee21e |
| Tables | 2d4cb94fca242f80df60b88995841088cf6a3de3d1ce1eaa0764304ca0724ecb |

## Two spatial grids with a frozen area correction

[Script](../scripts/r940_solve_the_coarse_and_hermite_peak_rows_jointly_with_one_actual_area_correction_on_every_retest.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/509413968f2e7aa9895dc36fedf047a4f600781e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 509413968f2e7aa9895dc36fedf047a4f600781e, [run 49310383471](https://github.com/Rogerhu12/math-research-public/actions/runs/49310383471), job 151726038293. For each clock train on the full $4\times960$ grid and a growing selection from the $7\times1200$ grid, with four groups of 180, 140, 115 and 95 iterations. Start from the parent graphs of the original comparison. Recompute the area correction in each step only on the latter grid, then use that same scalar on **all** other grids. The maximum among both training grids and the five final graphs is 72.57658 ppm. The largest independent value is 78.79489 ppm. At 30, 35 and 54.5 the finest radial retest peaks at precisely the same latitude $v=.42393125$, absent from either training grid. The interpolated target and the poses both have to be checked at intervening radial labels. All the focal margins in the three tables are positive. This does not lower the all-time bound.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 76.21079 | 0.2954000 | 0.7810348 | 0.0002794 | 0.00002025 | 0.00045487 |
| 30 | 720 | 5 | 73.93737 | 0.2760200 | 0.5628687 | 0.0005712 | 0.00002955 | 0.00065791 |
| 35 | 720 | 5 | 73.89542 | 0.1788200 | 0.6195919 | 0.0004100 | 0.00003338 | 0.00076535 |
| 54.5 | 720 | 5 | 62.48260 | 0.2855400 | 0.8661196 | 0.0079884 | 0.00005397 | 0.00108243 |
| 60 | 720 | 5 | 58.70212 | 0.2988000 | 0.7613999 | 0.0102732 | 0.00005524 | 0.00147953 |
| 0 | 1680 | 6 | 72.25174 | 0.1246333 | 0.7835282 | 0.0002795 | 0.00002025 | 0.00045490 |
| 30 | 1680 | 6 | 74.14109 | 0.2744333 | 0.5638037 | 0.0005659 | 0.00002956 | 0.00065777 |
| 35 | 1680 | 6 | 76.38634 | 0.2744333 | 0.5638037 | 0.0003993 | 0.00003338 | 0.00076643 |
| 54.5 | 1680 | 6 | 63.52059 | 0.2863333 | 0.8667430 | 0.0079880 | 0.00005397 | 0.00108869 |
| 60 | 1680 | 6 | 60.70521 | 0.2976667 | 0.7713732 | 0.0101803 | 0.00005524 | 0.00148358 |
| 0 | 1200 | 8 | 72.16750 | 0.2694750 | 0.3704461 | 0.0002845 | 0.00002025 | 0.00045487 |
| 30 | 1200 | 8 | 78.14862 | 0.4239313 | 0.4306600 | 0.0005777 | 0.00002956 | 0.00065768 |
| 35 | 1200 | 8 | 78.79489 | 0.4239313 | 0.4306600 | 0.0004024 | 0.00003338 | 0.00076614 |
| 54.5 | 1200 | 8 | 68.59526 | 0.4239313 | 0.4306600 | 0.0079881 | 0.00005405 | 0.00108821 |
| 60 | 1200 | 8 | 60.70519 | 0.2983750 | 0.7670722 | 0.0102167 | 0.00005527 | 0.00148717 |

| Object | SHA-256 |
|---|---|
| Archive 16769391317 | fbee7b424e1cb63e6d979b628931cafd6ab9bc78c2475c78797073b0a2d9f94c |
| retained.npz | 0b3d2c287d828b057db7ffde20e58e2ac0bc202d1cb9674f22f2430170f64cbe |
| retested.npz | a300f19a01844c5623920f568ac048f2570170bc40bb562779acca11f0870110 |
| Tables | f765067073bcdb8163a879aea3de318f901b642a633c5ed1b135ef5386f73632 |

## A nested physical graph with all radial knots and 80 angular spans

[Script](../scripts/r940_prolong_the_same_fixed_metric_graphs_to_every_radial_knot_and_eighty_angular_spans.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/09deddf43326468f8108bd6972b78e4ebf3c8708/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 09deddf43326468f8108bd6972b78e4ebf3c8708, [run 49313740430](https://github.com/Rogerhu12/math-research-public/actions/runs/49313740430), job 151737970579. Start from the radial eight-site graphs in archive 16765205966 above. Retain the material basis and prolong the physical graphs by radial and angular collocation in the nested cubic space, checking the collocation residual below $10^{-11}$. There are 23581 coefficients per pose. Train on the same $8\times960$ grid and redetermine the spatially active rows in four groups. Use the single trained area correction of each pose unchanged on all tests. The 0 and 60 inputs remain the prolonged graphs. At clock 0 all proposed training errors exceed 70.83199 ppm. At clock 60 the last full proposal would have reached 53.9731 ppm on the training grid but has slope .0020891. The shortened proposal still exceeds .001778 in slope. Both are rejected by the merit test. The highest retained independent error is 76.0179 ppm at clock 30 and a different latitude from the two-grid calculation. The listed focal margins are positive. No uniform decrease follows.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 75.15863 | 0.9376000 | 0.1025381 | 0.0001595 | 0.00002220 | 0.00068356 |
| 30 | 720 | 5 | 74.76915 | 0.4256600 | 1.1366457 | 0.0003791 | 0.00003310 | 0.00095289 |
| 35 | 720 | 5 | 73.58437 | 0.2855400 | 0.9861110 | 0.0006047 | 0.00003334 | 0.00094061 |
| 54.5 | 720 | 5 | 66.58455 | 0.2855400 | 0.8661196 | 0.0079624 | 0.00005049 | 0.00139260 |
| 60 | 720 | 5 | 63.71275 | 0.2855400 | 0.8661196 | 0.0103226 | 0.00005249 | 0.00146825 |
| 0 | 1200 | 7 | 72.21675 | 0.3702357 | 0.0615229 | 0.0001607 | 0.00002221 | 0.00068357 |
| 30 | 1200 | 7 | 76.01791 | 0.3757886 | 1.5446164 | 0.0003483 | 0.00003311 | 0.00095382 |
| 35 | 1200 | 7 | 74.17206 | 0.0020000 | 0.0759218 | 0.0005336 | 0.00003334 | 0.00094466 |
| 54.5 | 1200 | 7 | 60.91023 | 0.2869000 | 0.8665560 | 0.0079617 | 0.00005050 | 0.00139241 |
| 60 | 1200 | 7 | 61.23674 | 0.1256714 | 1.0642145 | 0.0102627 | 0.00005259 | 0.00147785 |
| 0 | 1440 | 6 | 72.45340 | 0.1246333 | 0.7832165 | 0.0001590 | 0.00002221 | 0.00068357 |
| 30 | 1440 | 6 | 73.45636 | 0.2704667 | 0.6283185 | 0.0003564 | 0.00003311 | 0.00095392 |
| 35 | 1440 | 6 | 74.40219 | 0.0057500 | 0.1690788 | 0.0005871 | 0.00003334 | 0.00094410 |
| 54.5 | 1440 | 6 | 66.65567 | 0.2863333 | 0.8661196 | 0.0079620 | 0.00005049 | 0.00138350 |
| 60 | 1440 | 6 | 62.61428 | 0.2863333 | 0.8661196 | 0.0102089 | 0.00005254 | 0.00147537 |

| Object | SHA-256 |
|---|---|
| Archive 16767872187 | 77e30abd33346f6dbee99557e3966a9e2edb3d841ce8bc8967d3874a5de1fa43 |
| retained.npz | 13198b7c3fc409a6c07e5929c531c5c1b0844455305687b77f8b0d426c3a0203 |
| retested.npz | 132fc195cf401d705ba885932065720ea48e94bbfc071b6005306edc73af9752 |
| Tables | dbcf0581d112e8f9e7e025804f5d3dcdf03ce7f822f61e92c8621217af8f5b21 |

## Opening the three mirror arcs and recovering the four integral data

[Script](../scripts/r940_unlock_all_three_mirrors_by_four_simultaneous_constraints_and_recover_the_physical_lengths_and_area.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/434dcdc3d25824e1c5c34af16f696fc0d0f289ca/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 434dcdc3d25824e1c5c34af16f696fc0d0f289ca, [run 49314204600](https://github.com/Rogerhu12/math-research-public/actions/runs/49314204600), job 151739629899. The new graph has all 102 meridian spans and 80 angular spans with free mirror values. Its joint dimension with the material chart is 24262. Prolong the same five inputs from archive 16765205966. At each step enforce four first variations by a Schur complement. These are the surface area and the physical lengths at the equator and the two coordinate meridians. The three diagonal logarithmic scales then restore the length quadratures, and the fourth interior field restores the area quadrature. The largest absolute log scale and fourth coefficient used are $4.235\cdot10^{-8}$ and $2.527\cdot10^{-8}$ or less. Every test uses the actual quadruple selected on the $8\times960$ training grid unchanged. This preserves one physical object per clock on every retest. The independent peak over the same three tests decreases from 76.01791 to 74.28897 ppm. The largest error on the $7\times1200$ grid is shared in location by clocks 30 and 35, though their errors differ. All fifteen sampled focal margins are positive. Neither exact calibration nor uniform spectral and curvature estimates follow from the quadrature.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 73.93595 | 0.9376000 | 0.1025381 | 0.0003382 | 0.00001938 | 0.00047673 |
| 30 | 720 | 5 | 73.67716 | 0.2712600 | 0.6305002 | 0.0008145 | 0.00003046 | 0.00088689 |
| 35 | 720 | 5 | 73.12993 | 0.4156000 | 0.4406956 | 0.0002298 | 0.00006157 | 0.00125554 |
| 54.5 | 720 | 5 | 66.98238 | 0.2855400 | 0.8661196 | 0.0078396 | 0.00005136 | 0.00140900 |
| 60 | 720 | 5 | 63.71275 | 0.2855400 | 0.8661196 | 0.0103226 | 0.00005249 | 0.00146825 |
| 0 | 1200 | 7 | 71.95392 | 0.1272286 | 0.5275258 | 0.0003382 | 0.00001938 | 0.00047673 |
| 30 | 1200 | 7 | 74.28897 | 0.3757886 | 1.5446164 | 0.0008018 | 0.00003047 | 0.00088739 |
| 35 | 1200 | 7 | 72.00132 | 0.3757886 | 1.5446164 | 0.0002122 | 0.00006157 | 0.00125491 |
| 54.5 | 1200 | 7 | 61.39143 | 0.2869000 | 0.8665560 | 0.0078388 | 0.00005137 | 0.00140868 |
| 60 | 1200 | 7 | 61.23674 | 0.1256714 | 1.0642145 | 0.0102627 | 0.00005259 | 0.00147785 |
| 0 | 1440 | 6 | 72.75736 | 0.1246333 | 0.7832165 | 0.0003382 | 0.00001938 | 0.00047673 |
| 30 | 1440 | 6 | 73.32013 | 0.2704667 | 0.6294094 | 0.0008031 | 0.00003047 | 0.00088737 |
| 35 | 1440 | 6 | 73.16650 | 0.0057500 | 0.1690788 | 0.0002172 | 0.00006157 | 0.00125551 |
| 54.5 | 1440 | 6 | 67.09709 | 0.2863333 | 0.8661196 | 0.0078387 | 0.00005137 | 0.00140100 |
| 60 | 1440 | 6 | 62.61428 | 0.2863333 | 0.8661196 | 0.0102089 | 0.00005254 | 0.00147537 |

| Object | SHA-256 |
|---|---|
| Archive 16774395840 | 586fb91de5ea8e776c14470d0351367013cae2e7861830a7a229317554ef6d5a |
| retained.npz | 84a849ee63cd7caea33639f0bfea14ba3fc1d36a059433bc0e6cead8eea8894f |
| retested.npz | 6cef85ac7fe36cfa223f829723fd6b6855f649073dcbea17c4386827d65d1860 |
| Tables | 1cdfbc41435a68b9643fa9c031b9e50ff3637daf5a5fb284695b6bfb3c2aa4b7 |

## Compact inverse changes with all five physical positions held fixed

[Script](../scripts/r940_local_pressure_on_the_two_inverse_material_components_of_the_five_frozen_hermite_positions.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/f8872cc172c48bb728acb92e90bd44ab3c38c895/.github/workflows/angular-projection-at-seventeen-spheres.yml) at f8872cc172c48bb728acb92e90bd44ab3c38c895, [run 49318367793](https://github.com/Rogerhu12/math-research-public/actions/runs/49318367793), job 151754462757. Keep the physical graphs of archive 16769391317 and their existing area corrections. Add tensor products of centered cardinal cubic splines on $500\times480$ equal intervals in the meridian and quadrant. Keep both inverse chart components with scale $10^{-9}$ in the coframe units. Suppress the first and last two control rows and columns. The changes vanish with two spatial derivatives at the edges. In each pressure step use up to 5500 current largest directions with price above 71.9 ppm, and retain all earlier rows. The prediction omits the derivatives of the comparison coefficients under a change of argument. The retest evaluates the actual comparison and the full chart differential, including the polar scaling.

Combine $8\times1200$, $7\times1200$, $5\times720$, $6\times1680$ and $4\times960$ grids. The retained sampled peaks on these five grids are respectively 72.72321, 72.71157, 72.72564, 68.59526 and 60.70521 ppm or less in clock order. The last two positions therefore keep their original inverse charts. The three further grids in the table test each frozen object. On the six-site grid the overall peak drops from 76.36080 to 72.79922 ppm. The nine-site grid instead detects a much higher peak, down from 93.67270 to 89.61138 ppm. At all four noninitial clocks the same unshifted label $v=.42361111\ldots$, $\phi=.43033274\ldots$ attains the nine-site maximum. In particular the seven-site test and the extra angular samples are insufficient here.

| Clock | Radial sites | Angles | Before ppm | After ppm | $v$ | $\phi$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 9 | 960 | 87.49113 | 87.49113 | 0.9422222 | 1.4677128 |
| 30 | 9 | 960 | 92.20642 | 89.47296 | 0.4236111 | 0.4303327 |
| 35 | 9 | 960 | 93.67269 | 89.61138 | 0.4236111 | 0.4303327 |
| 54.5 | 9 | 960 | 87.51508 | 87.51508 | 0.4236111 | 0.4303327 |
| 60 | 9 | 960 | 76.36640 | 76.36640 | 0.4236111 | 0.4303327 |
| 0 | 7 | 1440 | 71.26494 | 71.26494 | 0.2699000 | 0.3697916 |
| 30 | 7 | 1440 | 72.71392 | 72.71392 | 0.1752857 | 0.0818123 |
| 35 | 7 | 1440 | 72.56566 | 72.56566 | 0.3296989 | 0.6872234 |
| 54.5 | 7 | 1440 | 57.13212 | 57.13212 | 0.2801000 | 0.8268497 |
| 60 | 7 | 1440 | 56.18724 | 56.18724 | 0.3161429 | 0.7733990 |
| 0 | 6 | 1440 | 72.40658 | 72.40658 | 0.1246333 | 0.7832165 |
| 30 | 6 | 1440 | 74.11639 | 72.70086 | 0.2744333 | 0.7144942 |
| 35 | 6 | 1440 | 76.36080 | 72.79922 | 0.2744333 | 0.5574145 |
| 54.5 | 6 | 1440 | 62.61813 | 62.61813 | 0.2863333 | 0.8661196 |
| 60 | 6 | 1440 | 60.71931 | 60.71931 | 0.2976667 | 0.7712174 |

| Output | SHA-256 |
|---|---|
| Archive 16772851586 | e02119b909b187bc4d662afce4211febb4b205f5aa68c34119791c19255bf478 |
| gauges.npz | 0314877ce1d722425e09942e5a8f66051bd3803621474aac8263c06690cc433b |
| retest.npy | 787aaf1c5ba1ebb3d0ed63c2e6224f615ae2d46213ffb54a9b46a7958a26e6cc |
| Tables | 7dfb5d45ba6dd9be60bb3fb63b0813113494b30e88462403716e0eaf74b615ff |

## Five successive knots of the two critical links

[Script](../scripts/r940_both_curvature_critical_links_on_one_fixed_hermite_metric_with_graph_and_material_continuation.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/19160c5e4f8b39e5e3676636908fc095f6b26767/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 19160c5e4f8b39e5e3676636908fc095f6b26767, [run 49316156574](https://github.com/Rogerhu12/math-research-public/actions/runs/49316156574), job 151746602457. Use the 24262-variable scheme starting with the clock 30 graph from archive 16765205966. Each of the next four half-steps starts from the immediately preceding accepted coefficients. The four calibration data are recomputed at the knots on the training grid and then kept fixed. For the intermediate clocks, interpolate actual physical positions affinely and the coefficients of the two inverse chart formulas affinely, with the polar exponential factors evaluated after interpolation. In this section the slope includes the diagonal recalibration and the interior area field, relative to the affine interpolant of the original calibrated positions. The table lists all five knots on both retest grids. Each grid also includes seven interior times on every half-step. The respective peaks on these 28 intermediate clocks are 75.02574 ppm at 30.4375 and 74.13063 ppm at 30.0625, both rounded up. The corresponding smallest sampled focal margins are above .0002454 and .0002564. The larger five-site knot price of 75.27872 ppm occurs at 30.5. These tests leave the spatial gaps seen in the previous experiment and all untested intermediate clocks open.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | 720 | 5 | 73.68885 | 0.2712600 | 0.6305002 | 0.0008165 | 0.00003045 | 0.00088711 |
| 30.5 | 720 | 5 | 75.27871 | 0.4156000 | 0.4406956 | 0.0001930 | 0.00002586 | 0.00070786 |
| 31 | 720 | 5 | 73.35718 | 0.4156000 | 0.4406956 | 0.0002317 | 0.00003811 | 0.00085849 |
| 31.5 | 720 | 5 | 72.77719 | 0.4156000 | 0.4406956 | 0.0004617 | 0.00003173 | 0.00086802 |
| 32 | 720 | 5 | 71.98168 | 0.3457364 | 0.7090400 | 0.0002906 | 0.00003632 | 0.00096897 |
| 30 | 1200 | 7 | 74.28655 | 0.3757886 | 1.5446164 | 0.0008039 | 0.00003046 | 0.00088760 |
| 30.5 | 1200 | 7 | 74.08896 | 0.0114429 | 0.4738569 | 0.0003535 | 0.00002587 | 0.00070864 |
| 31 | 1200 | 7 | 73.82204 | 0.3757886 | 1.5446164 | 0.0002312 | 0.00003811 | 0.00085851 |
| 31.5 | 1200 | 7 | 73.09964 | 0.4200000 | 1.1296644 | 0.0004559 | 0.00003173 | 0.00086809 |
| 32 | 1200 | 7 | 72.80121 | 0.4200000 | 1.1296644 | 0.0002922 | 0.00003632 | 0.00096894 |

| Object | SHA-256 |
|---|---|
| Archive 16772687400 | d02f52465e3264f905ddd94f235bfac402e7fef2cbc648b2a6f28f7c389f2a80 |
| retained.npz | 2a341d0c46fb1d1678cb2aef96649cadd4d64b3c1ffd89e1dbc839a2f2623fd5 |
| retested.npz | fb3de61394d65ce7d47846db5ac061649433a86e04d9865679d780224e8dc059 |
| Tables | d1191fde5ef5f495e2ddf7d8f6bf1bf1d5d8774fb192b7bdb35d44833c01a852 |

## The five physical mirror graphs have a large radial interpolation error in the comparison

[Script](../scripts/r940_compare_continuous_common_tensors_on_the_same_frozen_mirror_graphs_at_every_interior_probe.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/7bf7c1684921f21847846062fdbdde1a9588f431/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 7bf7c1684921f21847846062fdbdde1a9588f431, [run 49322775728](https://github.com/Rogerhu12/math-research-public/actions/runs/49322775728), job 151770331650. Use the same physical positions, four calibrated scalars and inverse maps from archive 16774395840 on all seven grids. Preserve the basic Hermite reference. Impose the exact mixed-entry zeros on the three mirrors before extending any comparison. The largest change to the tabulated center on the mirrors was .000360 ppm. The associated change to the reference values and slopes was below $6\cdot10^{-14}$.

Change **only** the interpolation of the three small center coefficients in the reference frame. The first column uses the old cubic tensor spline. The next uses linear interpolation in the meridian variable and the same cubic spline in angle. The third is bilinear. The fourth replaces both local bilinear parameters $x$ by $x^2(3-2x)$, giving zero first derivatives across the corresponding knot lines. The fifth uses one pass of weights $(1,4,1)/6$ on the interior rows of the nodal values, then on the interior columns, followed by bilinear interpolation. All share the isotropic pole data. Each entry is the peak over all five poses on that grid in ppm.

| Radial sites | Angles | Cubic | Linear in meridian | Bilinear | Zero slopes | Averaged |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 720 | 73.93595 | 77.67851 | 77.67920 | 77.40620 | 83.46550 |
| 6 | 1440 | 73.32013 | 72.60637 | 72.58504 | 72.52273 | 78.54169 |
| 7 | 1200 | 74.28897 | 74.27843 | 74.27698 | 74.29351 | 73.96275 |
| 8 | 1200 | 76.99179 | 73.74263 | 73.74420 | 74.31723 | 79.42115 |
| 9 | 960 | 86.68320 | 77.51922 | 77.51999 | 77.67534 | 83.37927 |
| 10 | 960 | 103.72414 | 77.67851 | 77.67920 | 77.40620 | 83.50289 |
| 11 | 720 | 110.80759 | 76.11001 | 76.09344 | 75.88036 | 81.59246 |

The old three-grid maximum 74.28897 ppm does not persist. On the eleven-site grid at clock 30, $v=.943272727\ldots$, $\phi=.10253809\ldots$, its price rises to 110.80759 ppm. The bilinear comparison on precisely that same label gives 39.02692 ppm or less. Over the entire table the largest price for the bilinear comparison is 77.67920 ppm at clock 0 on the ten-site grid, at $v=.28554$, $\phi=.72649330\ldots$. The change in the pricing tensor accounts for the disappearance of the high polar spike. The five comparisons define different targets. The table establishes neither fixed-target convergence nor a bound outside the tested labels.

| Output | SHA-256 |
|---|---|
| Archive 16774334016 | 9756c72d0761925f3b4e834dce25b4ffb00e9f0a3a78dd3e0ee5b5daeae3cffc |
| comparisons.npz | d2421abeee444eed960515372fa295e5c208c9eea663c7224f54975069ebe402 |
| Tables | ee0e7af401366c6dade504d6c9ca9721e6516e505bdd4d1084adbdded373de12 |

## The normalized material links evaluated through both fourth-degree matrix signs

[Script](../scripts/r940_two_degree_four_material_signs_on_each_normalized_registration_chord_of_the_five_real_knots.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/89e6c4517a20b6fa01d45446467b023e8aeb19e6/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 89e6c4517a20b6fa01d45446467b023e8aeb19e6, [run 49325470359](https://github.com/Rogerhu12/math-research-public/actions/runs/49325470359), job 151779989596. Take the actual five positions of archive 16772687400 and both inverse coordinate components at each knot. Between them use affine physical positions and the normalized material chord. Form the [spherical comparison and both fourth-degree signs](../results/R940-four-polynomial-tests-for-an-entire-time-link-between-two-registered-physical-positions.md#six-scalar-derivative-bounds-suffice-in-the-actual-polynomial-test) with the shared mixed derivative equal to the mean of the two finite derivative orders. The new reference in the north and east frame interpolates the full comparison and its first derivatives at the knots. The coefficientwise test uses derivative maxima on the neighboring five-by-five rectangle of cells, or global maxima when the argument can leave it. The last column is the largest pointwise excess over the price of that point's two endpoints. The reported prices are floating computations in ppm on the named spatial grids. No outward rounding or spatial enclosures are claimed.

The minimum eigenvalue of the comparison control matrices exceeded .2590, and that of the link comparison controls exceeded .2001. The denominator squared stayed above .9999999999883. The largest scalar coefficient in $E$ was below $1.193\cdot10^{-7}$. The largest coefficient price per link differed from the largest endpoint price by less than $10^{-9}$ ppm, despite local additions reaching 1.56255 ppm. The 103.91192 ppm spike on the ten-site grid is already present at a knot near $v=.423355$, $\phi=.430333$. The interpolation knots of the small center therefore need attention before increasing the time resolution.

| Radial sites | Angles | 30 to 30.5 | 30.5 to 31 | 31 to 31.5 | 31.5 to 32 | Largest local addition |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 720 | 74.33734 | 74.33734 | 73.25486 | 72.63952 | 1.54411 |
| 7 | 1200 | 74.28655 | 74.08896 | 73.82204 | 73.09917 | 1.55262 |
| 9 | 960 | 86.73155 | 86.73155 | 85.35491 | 84.67178 | 1.56255 |
| 10 | 960 | 103.91192 | 103.91192 | 102.40916 | 101.76974 | 1.54512 |

| Output | SHA-256 |
|---|---|
| Archive 16775935037 | 26d3da86e5389ccdf5328a0137a33d0acba32d17e7ff9a3ef306c4a49001b324 |
| chord-prices.npy | fb5a4e0dbca9ffcee3f658104f14f7db2f1fd218f006d495de854f48e1e6bba9 |
| Tables | cc4e0ab1daa9253c3099951a15ee77e8ce802271dba1d7121b19378486147393 |

## Shared material changes on the original five-knot comparison

[Script](../scripts/r940_link_the_compact_material_updates_over_both_critical_intervals_of_a_fixed_physical_graph_family.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/9adf08b9aae79ab1c8c93b1c4bcdb94dab7513ca/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 9adf08b9aae79ab1c8c93b1c4bcdb94dab7513ca, [run 49323790754](https://github.com/Rogerhu12/math-research-public/actions/runs/49323790754), job 151773950642. Keep the five physical knots of archive 16772687400 and the old center spline with mixed-entry mirror zeros. This experiment uses a different comparison from the preceding degree-four calculation.

Add one compact inverse-coordinate field per knot in the $500\times480$ cubic space, including both inverse components. Every intermediate clock sees the two adjacent fields with affine weights. Each pressure row therefore acts on the controls of both affected knots, with a shared knot receiving rows from both adjacent time intervals. Include the $8\times960$ grid with four subdivisions of each half-step, and $9\times960$ and $5\times720$ with two each. In 18 passes the sampled maximum drops from 87.76225 to 73.97917 ppm or less. The last training peak occurs at clock 32 near $v=.9422222$.

Retest both the coefficient path and the normalized material chord on eight subdivisions of each half-step. The physical positions remain identical. The columns give maxima in ppm.

| Grid | Clocks | Before | Coefficient path | Chord path |
|---|---|---:|---:|---:|
| $10\times960$ | Five knots | 105.30068 | 91.66961 | 91.66961 |
| $10\times960$ | 28 interior | 105.11178 | 91.65811 | 91.65811 |
| $7\times1200$ | Five knots | 74.28655 | 74.28655 | 74.28655 |
| $7\times1200$ | 28 interior | 74.13063 | 74.13063 | 74.13063 |

The two maxima at each individual clock differ by less than $10^{-6}$ ppm on these grids. Their common large ten-site peak at clock 30.5 is already present at a shared knot. This provides a physical reason to change the center interpolation before further subdividing time. It does not imply pointwise equality of the two charts or any all-space bound.

| Output | SHA-256 |
|---|---|
| Archive 16775266154 | 55cfbf0184e30c869315239c75d90ad54392658143e8b50cba09cb6b2fdaf5f1 |
| linked-gauges.npz | 66b7581cd14c80d09dc8fb31a9d4fc9c4a3e36b07ff5aaab348ec1add9056507 |
| linked-retest.npy | e620b7290f6437179e4a6d4e261718a8b8067ec0ab1e8212ecf869e6b46da21b |
| Tables | 6da4cdc084d1339316f94dd86bb6da8245d4a7e50f7b13afb65b8449c56b7978 |

## Full interval prices for a symmetric Hermite comparison with zero small-center knot derivatives

[Script](../scripts/r940_fix_the_symmetric_cubics_with_zero_center_derivatives_and_reprice_each_material_chord.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/fd03eccec6ff2f43465a6945294996e88aa86d6d/.github/workflows/angular-projection-at-seventeen-spheres.yml) at fd03eccec6ff2f43465a6945294996e88aa86d6d, [run 49327055990](https://github.com/Rogerhu12/math-research-public/actions/runs/49327055990), job 151785657676. Use the same physical knots and inverse charts from archive 16772687400 as in the previous four-link test. Keep the measured derivatives of the large frame. At the knots impose the quarter-turn symmetry of the frame and the small center, set both derivatives of the latter to zero, then convert to tensor components in orthonormal spherical coordinates. Use a single mixed derivative per grid vertex as the average of the two finite differences of those first derivatives. Set the polar value to $1.8405936434755146 I$ and the cross term to zero at the mirrors. Fix this bicubic comparison for all four links. Its smallest tensor control eigenvalue is 0.25902303 to displayed precision.

At each of the four sets of spatial samples apply the two degree-four tests over each whole link. The minimum squared chord denominator exceeds 0.999999999988 and the comparison control eigenvalue after pulling back and debiting the remainder exceeds 0.20019. The largest coefficient price is 74.83363 ppm, at the shared knot 31, $v=.363017$, $\phi=1.4415328791$. The pointwise increase over endpoint prices can still reach 1.55419 ppm. In each of these sixteen tests the largest coefficient price agrees with the larger sampled endpoint maximum to numerical precision. The same positions gave 103.91192 ppm on the previous ten-site grid with the old interpolation. These are floating-point checks at spatial samples. Neither the full spatial supremum nor the full movie has been certified for this comparison.

| Radial sites | Angles | 30 to 30.5 | 30.5 to 31 | 31 to 31.5 | 31.5 to 32 | Largest local addition |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 720 | 72.39973 | 72.39973 | 72.23035 | 71.63343 | 1.54414 |
| 7 | 1200 | 74.46036 | 74.46036 | 73.82653 | 73.60483 | 1.55277 |
| 9 | 960 | 73.59381 | 73.07415 | 73.07415 | 71.70085 | 1.55419 |
| 10 | 960 | 74.42320 | 74.83363 | 74.83363 | 73.19665 | 1.54770 |

| Output | SHA-256 |
|---|---|
| Archive 16775662213 | 2235ff7e4353756dc0d77db02ededcb66f43c8c475f053b4270ff79d2b8c0b89 |
| chord-prices.npy | d6697a75600fae256b8be635e0207022233c32b391bef3f9a114cfad9ceae0e4 |
| Tables | 73eecbe126b78c111de0d174dc88957bac6a0199fced101840e2184c42f9833d |

## Four integral slope budgets on the five mirror graphs

[Script](../scripts/r940_four_constraints_with_integrated_area_and_mirror_slope_allowances_on_the_same_hermite_comparison.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/bbf89cbe6b77cdca06aee5860cbc47ccdc1d7ca9/.github/workflows/angular-projection-at-seventeen-spheres.yml) at bbf89cbe6b77cdca06aee5860cbc47ccdc1d7ca9, [run 49322137648](https://github.com/Rogerhu12/math-research-public/actions/runs/49322137648), job 151768065152. Return to the five older physical positions at 0, 30, 35, 54.5 and 60 and the original center spline from hermite-center.npz. This comparison is different from the symmetric one in the preceding section. Fit all 102 radial spans and 80 angular spans with four homogeneous first variation rows and a final nonlinear restoration of the three lengths and the area. Keep these four calibration scalars fixed on retest. Use four iterations of the active set with 300, 220, 190 and 140 projections and fractions 1, .64 and .34 for the exact position retest.

The merit function allows a peak slope of .0094 when the estimated root mean squares on the area and the three marks are at most .00148. Evaluate the slope of the physical displacement before the final calibrations and take the half trace of its squared differential in the area average. The three boundary averages use the tangential differential. All four are positive quadratures. The maxima on retest are .00022232, .00035767, .00027022 and .00045831 or less. The sampled peak slope reaches .00371040. Use .29871 for the radius in the curvature check. The movement column includes all four calibrations.

The nine-site peak of 85.13403 ppm lies near the previous radial overshoot of the comparison at clock 30. On the other two grids every clock passes 73.35 ppm. The increased allowance does not remove the old comparison's sensitivity to the radial tests. These are sampled positions with no intermediate-clock or whole-space guarantee.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 72.91695 | 0.2954000 | 0.7635815 | 0.0003221 | 0.00002010 | 0.00056692 |
| 30 | 720 | 5 | 73.34601 | 0.3056000 | 0.0654498 | 0.0002397 | 0.00005556 | 0.00121711 |
| 35 | 720 | 5 | 72.84571 | 0.4156000 | 0.4406956 | 0.0001435 | 0.00009299 | 0.00243230 |
| 54.5 | 720 | 5 | 65.17993 | 0.2855400 | 0.8661196 | 0.0075697 | 0.00006023 | 0.00176629 |
| 60 | 720 | 5 | 57.40193 | 0.2855400 | 0.8661196 | 0.0092883 | 0.00008455 | 0.00371026 |
| 0 | 1200 | 7 | 72.05516 | 0.1272286 | 0.5275258 | 0.0003085 | 0.00002010 | 0.00056715 |
| 30 | 1200 | 7 | 73.01142 | 0.3757886 | 1.5446164 | 0.0002249 | 0.00005556 | 0.00121709 |
| 35 | 1200 | 7 | 70.49299 | 0.0025714 | 1.4438236 | -0.0002029 | 0.00009300 | 0.00243933 |
| 54.5 | 1200 | 7 | 59.79269 | 0.2869000 | 0.8665560 | 0.0075729 | 0.00006023 | 0.00176382 |
| 60 | 1200 | 7 | 54.94326 | 0.3702357 | 1.4281157 | 0.0092380 | 0.00008459 | 0.00371040 |
| 0 | 960 | 9 | 81.02172 | 0.9422222 | 1.4677128 | 0.0002790 | 0.00002010 | 0.00056730 |
| 30 | 960 | 9 | 85.13403 | 0.4236111 | 0.4303327 | 0.0002254 | 0.00005556 | 0.00121711 |
| 35 | 960 | 9 | 83.39966 | 0.4236111 | 0.4303327 | -0.0003729 | 0.00009300 | 0.00243821 |
| 54.5 | 960 | 9 | 71.48687 | 0.4236111 | 0.4303327 | 0.0075744 | 0.00006023 | 0.00176115 |
| 60 | 960 | 9 | 70.54503 | 0.4236111 | 0.4303327 | 0.0091635 | 0.00008458 | 0.00370988 |

| Object | SHA-256 |
|---|---|
| Archive 16777045705 | fdc9ef14f8dc829e8bb6a433ce553d49c1933628d637d3de69ad07f00b0e4f39 |
| retained.npz | 57cc3e6dfda3e704fd097f18eb07a5e3892cd70d909ee99065a1d05b5738cef3 |
| retested.npz | 80048f3bd2706194cb2f21e669fdf74136f1c45bcc6a0365904ee676715523bc |
| Tables | eea25080d53947802a0f4ef4f27c869cd864607758dc82ec0a471c06b46bb540 |

## A transverse height interpolated from actual normal vectors

[Script](../scripts/r940_transverse_physical_height_with_mirror_compatible_normal_interpolation_and_four_integral_recoveries.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/af1561a32d17309dd988f3cb0327812df43846cc/.github/workflows/angular-projection-at-seventeen-spheres.yml) at af1561a32d17309dd988f3cb0327812df43846cc, [run 49324302619](https://github.com/Rogerhu12/math-research-public/actions/runs/49324302619), job 151775805212. Freeze the old radial graph of each of the same five poses. Before the four calibrations add a new scalar height times one independent transverse field. Interpolate the true unit normal of the original calibrated position by cubics at the 103 meridian and 241 angular knots. Each component has its own parity at each mirror. Impose zero first derivative on an even component, zero value and zero second derivative on an odd component. The scalar height vanishes through order two at the pole. The sampled absolute projection of the transverse field on the original normal ranges from .99850249 to 1.00113469. Optimize the new height and both inverse components against the old center spline in four passes of 260, 200, 175 and 155 projections. Apply the three length corrections and the area correction only once, to the combined physical change.

The five- and seven-site grids give less than 73.48 ppm, while the ten-site test still gives 103.83234 ppm near $v=.423355$ at clock 30. Curvature fails independently of that interpolation issue. Clock 35 on the nine-site grid has signed margin $-0.00009286293$ at radius .29871, corresponding to a sampled focal radius near .29868226. No change of the comparison tensor alone can fix this latter deficit. This is a numerical rejection at the specified safety radius, with no lower bound on reach inferred from these samples.

| Clock | Angles | Radial sites | ppm | $v$ | $\phi$ | Focal margin | Movement | Slope |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 720 | 5 | 73.40671 | 0.2855400 | 0.7548549 | 0.0002371 | 0.00002367 | 0.00064962 |
| 30 | 720 | 5 | 73.47446 | 0.2712600 | 0.6305002 | 0.0003934 | 0.00003321 | 0.00097548 |
| 35 | 720 | 5 | 72.15744 | 0.3056000 | 0.0654498 | 0.0001880 | 0.00006559 | 0.00129669 |
| 54.5 | 720 | 5 | 61.76902 | 0.2855400 | 0.8661196 | 0.0075982 | 0.00009466 | 0.00228945 |
| 60 | 720 | 5 | 49.92501 | 0.1770000 | 1.5686147 | 0.0075335 | 0.00011331 | 0.00370141 |
| 0 | 1200 | 7 | 72.63041 | 0.2733000 | 0.8560840 | 0.0002382 | 0.00002367 | 0.00064972 |
| 30 | 1200 | 7 | 73.45211 | 0.3757886 | 1.5446164 | 0.0004124 | 0.00003321 | 0.00097616 |
| 35 | 1200 | 7 | 71.26713 | 0.3017143 | 0.1151917 | 0.0001422 | 0.00006559 | 0.00129958 |
| 54.5 | 1200 | 7 | 57.35666 | 0.2869000 | 0.8665560 | 0.0075978 | 0.00009439 | 0.00229292 |
| 60 | 1200 | 7 | 52.17938 | 0.1256714 | 1.0642145 | 0.0075400 | 0.00011331 | 0.00368911 |
| 0 | 960 | 9 | 82.15747 | 0.9422222 | 1.4677128 | 0.0002094 | 0.00002367 | 0.00064969 |
| 30 | 960 | 9 | 86.89728 | 0.4236111 | 0.4303327 | 0.0003953 | 0.00003321 | 0.00097598 |
| 35 | 960 | 9 | 86.05384 | 0.4236111 | 0.4303327 | -0.0000929 | 0.00006559 | 0.00129939 |
| 54.5 | 960 | 9 | 70.85399 | 0.4236111 | 0.4303327 | 0.0075978 | 0.00009465 | 0.00228951 |
| 60 | 960 | 9 | 66.68781 | 0.4236111 | 0.4303327 | 0.0075924 | 0.00011356 | 0.00369893 |
| 0 | 960 | 10 | 97.09849 | 0.9428000 | 1.4677128 | 0.0002301 | 0.00002367 | 0.00064968 |
| 30 | 960 | 10 | 103.83233 | 0.4233550 | 0.4303327 | 0.0003934 | 0.00003321 | 0.00097603 |
| 35 | 960 | 10 | 102.57922 | 0.4233550 | 0.4303327 | 0.0001750 | 0.00006559 | 0.00129955 |
| 54.5 | 960 | 10 | 89.80333 | 0.4233550 | 0.4303327 | 0.0075980 | 0.00009466 | 0.00228953 |
| 60 | 960 | 10 | 85.34374 | 0.4233550 | 0.4303327 | 0.0076013 | 0.00011371 | 0.00370220 |

| Object | SHA-256 |
|---|---|
| Archive 16775202923 | 187a6ab8d53ab535a273320261429729008253adaf874c04e431d34442b2b55e |
| retained.npz | 82d69a9146607c4e83a9bf9d5aee3f0e20f2803b6c08f157aa9fdcb97967ef75 |
| retested.npz | 3e2b96cddcdc16be79701cee6b5384e8f65eff960f17ae4bc090d77e9141336e |
| Tables | 939d038b1ff18e1ae2960288959d3f92454dada9e933320f4d71129bdcf30af7 |

## Testing both degree-eight spectral signs and degree-eighteen focal signs on the actual cubic links

[Script](../scripts/r940_eighth_degree_material_chord_and_both_eighteenth_degree_curvature_signs_on_the_actual_cubic_links.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/5b6912801d0a9894e8afd204e0333174c4e21ad7/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 5b6912801d0a9894e8afd204e0333174c4e21ad7, [run 49328860655](https://github.com/Rogerhu12/math-research-public/actions/runs/49328860655), job 151792155989. Freeze the symmetric comparison above. Fit clocks 54.5 through 56.5 in half steps on the eight-site grid with 960 angular intervals, starting from the previous pose and projecting its predictor onto the new four homogeneous variation rows. Each pose uses at most two active sets, with 135 and 95 projections. Reconstruct the true cubic at the four equally spaced times of each half step. Subtract the original endpoint positions from the fitted positions and add just the affine interpolation of those two differences to the original cubic. Normalize the affine chord of the two material maps.

Use the [full matrix tests](../results/R940-four-polynomial-tests-for-an-entire-time-link-between-two-registered-physical-positions.md#both-spectral-signs-on-a-closed-octant). The squared length multiplying the physical Gram matrix has degree two. Its product with the degree-six Gram matrix is tested against the two degree-four comparison matrices elevated to degree eight. For the focal test at .298684 let $D$ be the squared normal numerator, and $l,u$ the positive square roots of its smallest and largest degree-twelve controls. In place of $\sqrt D$ use $(D+lu)/(l+u)$ as a lower bound. Its product with the physical Gram matrix has degree eighteen. Elevate the two signs of the degree-nine second form numerator to this degree.

The squared denominator stays above .999999999969 and the smallest eigenvalue among comparison controls exceeds .20023. The spatial tests have margin over .00498 for both focal signs. The sampled endpoint maximum, 62.62995 ppm, misses the true midpoint maximum of 73.14236 ppm. The highest coefficient price of 76.43280 ppm occurs during the link from 55 to 55.5 near $v=.2073$, $\phi=.7723081940$. The addition over the endpoint prices at some individual labels reaches 31.70713 ppm. These are floating point tests at the stated spatial samples. A positive focal margin and finite denominator there do not prove the full-space bounds.

| Radial sites | Angles | Right clock | Endpoints | Actual midpoint | Coefficient price | Largest addition | Focal margin |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 480 | 55 | 53.36677 | 63.41221 | 67.34679 | 25.07629 | 0.0057890 |
| 4 | 480 | 55.5 | 55.33397 | 72.67064 | 76.43280 | 29.77839 | 0.0050008 |
| 4 | 480 | 56 | 55.42585 | 69.98309 | 73.35678 | 23.71801 | 0.0070230 |
| 4 | 480 | 56.5 | 55.42585 | 65.10745 | 66.83504 | 18.83440 | 0.0056038 |
| 7 | 720 | 55 | 58.70009 | 63.67344 | 67.60493 | 25.48362 | 0.0057886 |
| 7 | 720 | 55.5 | 62.62995 | 72.67064 | 76.43280 | 31.55303 | 0.0050008 |
| 7 | 720 | 56 | 62.62995 | 73.14235 | 76.18273 | 24.10210 | 0.0069130 |
| 7 | 720 | 56.5 | 61.26953 | 66.80975 | 68.39469 | 19.64070 | 0.0055535 |
| 10 | 960 | 55 | 58.05282 | 63.65577 | 67.58662 | 25.63756 | 0.0057887 |
| 10 | 960 | 55.5 | 62.42931 | 72.73942 | 76.43280 | 31.70713 | 0.0049823 |
| 10 | 960 | 56 | 62.42931 | 72.26028 | 75.03611 | 24.05583 | 0.0069045 |
| 10 | 960 | 56.5 | 60.58814 | 67.03768 | 68.71967 | 19.66524 | 0.0055665 |

| Output | SHA-256 |
|---|---|
| Archive 16778000720 | f8036fccbabc5aa2201266c8a704aa12648ba1fe2b6e593192ec665579d65f81 |
| retained.npz | f753b0f0f1c31699bebb31f4aec97462d0eba2e5e4147f77f46f75948eec7a64 |
| retested.npz | c1038adecffd45bbaa384871575923f986cb368a27e4bb7a390709a14605a9c9 |
| Tables | 7de05cafcc34101ca575e93460b56a7213562f6638e5a6e7060d25ee889bb43a |

## A blend of radial and transverse positions against the symmetric comparison

[Script](../scripts/r940_calibrate_the_blended_transverse_and_radial_heights_before_pricing_one_symmetric_material_tensor.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/7789af46ed4089d4aae021c0c6b7a8b7ab7c1c6f/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 7789af46ed4089d4aae021c0c6b7a8b7ab7c1c6f, [run 49329432703](https://github.com/Rogerhu12/math-research-public/actions/runs/49329432703), job 151794185407. Use the physical fields of archives 16777045705 and 16775202923. At proportion $s=0,1/4,1/2,3/4,1$, take the affine combination of the two changes in **position before** nonlinear calibrations, and the same combination of their inverse chart controls. The transverse end includes the older radial graph. Determine the three log factors and the final area coefficient on the eight-site grid with 960 angular intervals. Use these unchanged on $(5,720),(7,1200),(9,960),(10,960),(11,1200)$, with the symmetric comparison of the four-link calculation.

The spectral columns below are maxima in ppm over these six grids. The last column is the largest among the five minima for $1-.29871\max|\kappa_i|$. At clock 35 all five fail the curvature check. The transverse end gives the largest of these signed margins, still corresponding to a sampled focal radius near .29865938. At clock 30 the largest radial-end price moves to $v=.3626636364$, $\phi=1.443823624$ on the eleven-site grid and drops below 76.61 ppm. At clock zero the nine-site grid now gives a peak near $v=.28501111$, $\phi=.72649330$, which none of the five sampled mixtures reduces below 77.61 ppm on the six grids taken together. The test concerns these five proportions and spatial grids only. Both the shape and curvature deficits require attention before a full-family claim.

| Clock | Radial | 1/4 | 1/2 | 3/4 | Transverse | Best focal margin |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 77.63226 | 77.61324 | 77.61143 | 77.62693 | 77.64480 | 0.00026880 |
| 30 | 76.60872 | 76.56305 | 76.54503 | 76.53641 | 76.56338 | 0.00039345 |
| 35 | 74.03541 | 74.18299 | 74.34314 | 74.54867 | 74.76796 | -0.00016950 |
| 54.5 | 59.82097 | 59.21186 | 58.60129 | 57.99014 | 57.37943 | 0.00770114 |
| 60 | 54.94305 | 54.23615 | 53.53190 | 52.83047 | 52.17746 | 0.00916079 |

| Output | SHA-256 |
|---|---|
| Archive 16776319443 | fdb6b2687a68ba79dd06c377a5d6c1da93ee9625b9868cb815233170b1c3db6b |
| retested.npz | fe3d18cb3778b32993fdd306fa43142e5a7d7db7a0af2158fe548b6e8319d5fe |
| Tables | f261521c9beba88931bfc0aa8f20f753b3f4a42ab92419f59ad61731d497d037 |

## Three real Cartesian position updates with a fixed comparison and fixed charts

[Script](../scripts/r940_correct_both_material_signs_and_both_true_principal_curvatures_by_the_same_compact_position.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/54853319e5a6c6651e032135e55b50380032d9a5/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 54853319e5a6c6651e032135e55b50380032d9a5, [run 49330228302](https://github.com/Rogerhu12/math-research-public/actions/runs/49330228302), job 151797043341. Use the radial-end positions from archive 16777045705 with their fixed inverse charts and the symmetric comparison at clocks 0, 30 and 35. Retain both the comparison and the entire material map of each pose. Add an independent Cartesian field of bicubic splines with $360\times240$ spans, unit $10^{-9}$. Extend the coefficients evenly except for the coordinate perpendicular to a mirror, which extends oddly. Use zero endpoint coefficients in each odd component. Set all polar coefficients above index 358 to zero, so the last span vanishes through two spatial derivatives. Set coefficients within one index in both variables of the two equatorial axis corners to zero to preserve their positions. The three lengths and area are free to change after this update.

To form the two rows at an active sample, write $F$ for the current position, $V$ for a trial increment and $N$ for its current unit normal. At a material extreme let $d$ be the eigenvector of the physical Gram matrix relative to the chart pullback, normalized in that pullback. The row for reducing the absolute spectral error is
$$
 -2\operatorname{sign}(\lambda-1)\langle F_d,V_d\rangle .
$$
For a curvature extreme use the unit principal direction $d$ in the current first form, principal curvature $\kappa$, and let $(a,b)$ be the two tangent coefficients of the projection of $F_{dd}$. The row for increasing the margin at radius $R=.29871$ is
$$
  2R|\kappa|\langle F_d,V_d\rangle
  - R\operatorname{sign}(\kappa)\langle N,V_{dd}-aV_1-bV_2\rangle.
$$
The last two terms in the normal component account for the moving normal by differentiating $\langle N,F_i\rangle=0$. The first term accounts for the moving Gram denominator. At simple extremes the derivative in the optimizing direction suffices by stationarity. These rows only propose updates. Each retest uses the entire new physical position with its two true derivatives. The finite-difference checks of the chosen rows differ by at most $3.67\cdot10^{-7}$ in spectral ppm and $4.44\cdot10^{-9}$ in the scaled focal units used by the solver.

Train on the union of $(5,720),(8,960),(9,960),(10,960)$ with up to 23 constraint updates. Each takes at most 5500 spectral and 2300 focal rows. Project the accumulated inequalities by nonnegative dual minimization with focal weight .006, nominal spectral target 68 ppm and focal margin target 90 ppm. The best training prices at clocks 0, 30 and 35 are 70.14834, 69.40910 and 68.01950 ppm to displayed precision. Four independently selected grids give the following maxima and the minimum of $10^6(1-R\max|\kappa_i|)$.

The worst sampled spectral price on these four grids drops from 78.26913 to 74.34774 ppm. At clock 35 the worst focal margin goes from $-401.12443$ to $86.88508$ ppm. The largest extra sampled displacement is below $3.27\cdot10^{-8}$. Each pose has retained a single coefficient vector on all grids. This repairs the observed clock-35 violation at the tested sites. Spatial enclosure, continuous time and the global tube are still open for this new family.

| Clock | Radial sites | Angles | Before | After | Margin before | Margin after |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 7 | 1200 | 72.05920 | 71.72648 | 308.45319 | 308.45319 |
| 30 | 7 | 1200 | 73.01663 | 72.75311 | 224.91578 | 224.91578 |
| 35 | 7 | 1200 | 70.49771 | 70.49771 | -202.85691 | 132.13675 |
| 0 | 9 | 1440 | 77.64302 | 70.49914 | 278.97756 | 278.97756 |
| 30 | 9 | 1440 | 72.20872 | 69.63625 | 225.36976 | 225.36976 |
| 35 | 9 | 1440 | 69.73396 | 68.37846 | -372.94546 | 86.88508 |
| 0 | 11 | 1200 | 75.26056 | 71.99948 | 268.80348 | 268.80348 |
| 30 | 11 | 1200 | 76.60872 | 72.31706 | 229.21685 | 229.21685 |
| 35 | 11 | 1200 | 74.03541 | 70.97851 | -401.12443 | 100.80463 |
| 0 | 12 | 960 | 74.38002 | 73.19074 | 304.94135 | 304.94206 |
| 30 | 12 | 960 | 78.26913 | 74.34774 | 225.36976 | 225.36976 |
| 35 | 12 | 960 | 75.66988 | 72.89159 | 20.56976 | 134.57051 |

| Output | SHA-256 |
|---|---|
| Archive 16779132282 | 1449664bd7136679abe278d9596f80ed17a604971cc80435ca8c8d501c4f173a |
| retained.npz | 436b439fcb749d585a576012d6b68d1cf45c6d3a0881066aab341f3fb4651b07 |
| retested.npz | 38710d653651623e36f774c827c22c820be92bb5d79b2274f4349336598ddaa3 |
| Tables | d963a82c6d5d1cdc3a1e109c13e0944fae6c5b7f2d07d6854021bde88e913476 |

## Five dyadic subdivisions on the same four cubic links

[Script](../scripts/r940_bisect_the_eighth_degree_material_chord_and_compare_with_true_cubic_interior_prices.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/1e8d398d0169b78749591aa238965c1495452565/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 1e8d398d0169b78749591aa238965c1495452565, [run 49332671877](https://github.com/Rogerhu12/math-research-public/actions/runs/49332671877), job 151805830925. Retain the same five positions at half clocks from 54.5 to 56.5 and their material maps from the four-link test. Apply de Casteljau subdivision to all three degree-eight matrix nets simultaneously. Their two signed comparisons and positivity persist under a common convex combination. At each site test both signed matrix quotients at each level. On any site whose initial price is already below a measured value elsewhere, its conservative initial test suffices. Include every endpoint and midpoint in the measured values. On the other sites evaluate the true normalized material chord including its rank-one correction against the physical matrix at all multiples of $1/32$. The columns $B_i$ give the resulting coefficient prices after $i$ subdivisions, in ppm.

Over these four grids the conservative price changes from 76.47638 to 73.45027 ppm. The observed 73.45002 ppm occurs at time 55.78125, at $v=.16557142857143$ and $\phi=1.54897971114497$. A midpoint test at the same right clock on that grid reached only 73.14235 ppm. The squared denominator stays above .999999999969, the comparison control eigenvalues above .20023, and the two focal signs at .298684 have margins above .004977. All tests here are floating point at spatial samples. Time subdivision removes nearly all of the observed gap on this selection, while spatial enclosure and a proof of the whole tube are still needed.

| Radial sites | Angles | Right clock | $B_0$ | $B_1$ | $B_3$ | $B_5$ | Measured | Fraction |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 720 | 55 | 67.60493 | 64.26441 | 63.93356 | 63.88276 | 63.86119 | 0.46875 |
| 7 | 720 | 55.5 | 76.43280 | 73.24568 | 72.93845 | 72.88788 | 72.86050 | 0.46875 |
| 7 | 720 | 56 | 76.18273 | 73.75247 | 73.49575 | 73.45027 | 73.45002 | 0.5625 |
| 7 | 720 | 56.5 | 68.39469 | 67.08723 | 66.94326 | 66.92099 | 66.91204 | 0.4375 |
| 10 | 960 | 55 | 67.58662 | 64.25178 | 63.91970 | 63.86884 | 63.84606 | 0.46875 |
| 10 | 960 | 55.5 | 76.43280 | 73.24568 | 72.93845 | 72.89258 | 72.88379 | 0.46875 |
| 10 | 960 | 56 | 75.03611 | 72.69542 | 72.45581 | 72.41639 | 72.40112 | 0.53125 |
| 10 | 960 | 56.5 | 68.71967 | 67.18290 | 67.08427 | 67.06761 | 67.06392 | 0.46875 |
| 11 | 1200 | 55 | 67.56768 | 64.55278 | 64.41592 | 64.39842 | 64.38475 | 0.5625 |
| 11 | 1200 | 55.5 | 76.47638 | 73.31266 | 73.01958 | 72.97152 | 72.96019 | 0.46875 |
| 11 | 1200 | 56 | 74.59128 | 72.21893 | 71.98277 | 71.94419 | 71.93133 | 0.53125 |
| 11 | 1200 | 56.5 | 70.76649 | 69.24175 | 69.11933 | 69.09896 | 69.09857 | 0.46875 |
| 9 | 1440 | 55 | 67.55243 | 64.28141 | 63.90528 | 63.84687 | 63.84574 | 0.4375 |
| 9 | 1440 | 55.5 | 76.43722 | 73.26053 | 72.96326 | 72.91407 | 72.89903 | 0.46875 |
| 9 | 1440 | 56 | 75.58088 | 73.25440 | 73.00538 | 72.96555 | 72.94496 | 0.5625 |
| 9 | 1440 | 56.5 | 70.64433 | 69.11603 | 68.99558 | 68.97521 | 68.97485 | 0.46875 |

| Output | SHA-256 |
|---|---|
| Archive 16780217287 | d83b370d0ce082e5d471feabf4648780e26a321436c949269014e022ade9fee1 |
| retested.npz | 1d8449bfd8f8bc5794df54e4a6ed331defadb079eac18daa697a0ec8a321a06a |
| Tables | 2079e0101c664f68ddc99d4278c2af1ce2fd3bd763e962c9dc8427c1ff8dea47 |

## Nested Cartesian fields at twice both resolutions

[Script](../scripts/r940_double_both_cartesian_resolutions_at_the_fixed_poses_and_retest_the_unmoved_material_charts.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/1cd15cecccbb651ba3f7ef95263385a729981935/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 1cd15cecccbb651ba3f7ef95263385a729981935, [run 49334517770](https://github.com/Rogerhu12/math-research-public/actions/runs/49334517770), job 151812505351. Retain the preceding physical correction, the same Hermite comparison and the same three material charts. Add a second physical cardinal bicubic field with 720 radial and 480 angular intervals, using the same polar and mirror rules. Keep both fields in the position when taking both derivatives. Use all eight preceding grids in the training set, with at most 6200 strain rows and 2300 focal rows per update. Try 20 updates with target 65.5 ppm and the same nominal 90 ppm focal margin at .29871. Retain the tested position with smallest merit at each clock. The central differences of its row formulas at the original position disagree with the analytic derivatives by less than $6.27\cdot10^{-7}$ in ppm and $5.41\cdot10^{-9}$ in the weighted focal units.

The training peaks decrease to 70.09497, 70.26194 and 68.03567 ppm. The late iterates overshoot, reaching 144.80 and 107.92 ppm on the first two poses in the last round. Retaining the best actual position matters. On the following four additional grids the worst spectral error changes from 76.20405 to 74.02420 ppm. The smallest retested focal margin goes from 100.80463 to 104.01573 ppm. The largest sampled displacement from this second field alone is below $5.73\cdot10^{-8}$. The saved table of controls gives only this second additive field. These checks cover selected spatial samples and selected clocks. They do not give spatial enclosures, continuous-time bounds, a tube certificate, or exact area or mirror arc constraints after adding the positions.

| Clock | Radial sites | Angles | Before | After | Margin before | Margin after |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 1200 | 73.64572 | 71.19825 | 265.65466 | 265.65466 |
| 30 | 13 | 1200 | 75.57428 | 72.57887 | 221.67055 | 221.67055 |
| 35 | 13 | 1200 | 74.02494 | 70.75397 | 132.83204 | 132.83204 |
| 0 | 14 | 960 | 73.80320 | 71.84968 | 304.94206 | 304.94206 |
| 30 | 14 | 960 | 76.20405 | 74.02420 | 224.91578 | 224.91578 |
| 35 | 14 | 960 | 74.60819 | 72.88356 | 132.13675 | 132.13675 |
| 0 | 11 | 1440 | 72.05082 | 70.30103 | 268.80348 | 268.80348 |
| 30 | 11 | 1440 | 72.31917 | 70.50192 | 229.21685 | 229.21685 |
| 35 | 11 | 1440 | 70.97711 | 67.79725 | 100.80463 | 104.01573 |
| 0 | 12 | 1440 | 73.17488 | 70.43101 | 304.94206 | 304.94206 |
| 30 | 12 | 1440 | 74.35196 | 70.64597 | 225.36976 | 225.36976 |
| 35 | 12 | 1440 | 72.89159 | 67.90461 | 134.57051 | 134.57051 |

| Output | SHA-256 |
|---|---|
| Archive 16782179700 | c677988a5e1f6886957e3227371c1fe5705edc7a713e8a5c25ff655d1d9a5fc3 |
| retained.npz | c44b757ac9456a7e0d568b5a949502549e1cb0895692285246e37e2e568a6247 |
| retested.npz | 2e215b07317de611419512391177bf67430802afba984c66d39940ea925bda67 |
| Tables | 2895e0ab7c927bd57d71cfba31301b8260923b6436c2160597f9988005a9cea2 |

## Solving all 143 knots against one tensor and retesting each physical link midpoint

[Script](../scripts/r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/e166fca956217c39b88b4dcf22a9f64b1b69a300/.github/workflows/angular-projection-at-seventeen-spheres.yml) at e166fca956217c39b88b4dcf22a9f64b1b69a300, [run 49327266989](https://github.com/Rogerhu12/math-research-public/actions/runs/49327266989), job 151786420433. Starting from the saved predictor at zero, project the previous accepted controls onto the four homogeneous linearized calibration rows for the next physical pose. Use up to two constrained solves of 135 and 95 iterations on the $5\times720$ training grid per knot. Retain by actual nonlinear comparison, slope, movement and curvature. The end is symmetrized. On those training samples the worst price is 81.763734 ppm at clock 2.5. The least $1-.29871\max_i|k_i|$ is 41.583799 ppm. The saved rows use the true chart differential, physical two-jet and a fresh quadrature calibration.

For a link midpoint use the original physical midpoint *with* its original cubic contribution, plus the mean of the two actual endpoint changes. Register it by the normalized chord between the two spherical material maps, with its genuine differential. Freeze the same symmetric Hermite tensor across all 285 tested clocks. In the following table only, the focal margin is $1-.298684\max_i|k_i|$. The last column counts clocks exceeding thresholds in ppm.

| Radial | Angles | Clocks | Peak clock | Peak ppm | Focal margin ppm | Worst focal clock | Above 75 / 80 / 90 |
|---:|---:|---|---:|---:|---:|---:|---|
| 7 | 1200 | 143 knots | 2.5 | 85.908894 | 84.642912 | 18 | 44 / 6 / 0 |
| 7 | 1200 | 142 midpoints | 46.75 | 96.366066 | -42.031729 | 43.75 | 56 / 10 / 2 |
| 10 | 960 | 143 knots | 2.5 | 82.570185 | 35.720606 | 22 | 39 / 4 / 0 |
| 10 | 960 | 142 midpoints | 43.75 | 94.329509 | -42.238402 | 43.75 | 51 / 11 / 2 |

On both grids, the least normalization denominator exceeds $.99999999989$ and the least material Jacobian determinant in the chosen frames exceeds $.99866$. The maximum sampled position change from the original base at the same physical chart argument is below $.00008769$ and the sampled initial axis difference is $.89647369136$ to the indicated lower rounding. The worst sampled focal radius is about $.29867138$, already below $.298684$ at an **interior** clock but still above $.29866$ in this sample. Thus this interpolation would need a new geometric check even though the training knots had positive focal margins. At $7\times1200$ the largest spectral error is at $(v,\phi)=(.00837142857,.1884955592)$ at clock 46.75. At $10\times960$ it is at $(.0425,.4614214210)$ at clock 43.75. Neither test covers all times or certifies a metric, a tube or exact arc and area equalities. The retested price exceeds the established whole-motion bound with a different comparison.

| Output | SHA-256 |
|---|---|
| Archive 16791384348 | 98296367eaf6e01d354ae2768d8f07c121fd05272130caa982fe917f5649dd0d |
| retained.npz | 548213ddccb94bd91d92baf7887782fda17e3e42a9a961d47297cb22971643e9 |
| retested.npz | 82a2f4b0120b9af1b27f2c8f00907534a6d328d637ff9c3c802bf75d216d7bf7 |
| Tables | b76bc6bdcfdb73282a8e217c0d230175ec9450f0c931b2952796163f77f0a7e1 |

## Twelve grids and a new line search on the same fixed Hermite tensor

**Numerical evidence.** On the same three clocks as the doubly refined Cartesian field, keep the comparison, radial field, first Cartesian layer and charts fixed. Reopen the second $720\times480$ Cartesian field with 38 steps each, differentiating the physical strain and focal quotients as in the nested calculation. This run uses a moving center for the quadratic penalty. After each accepted step the new origin for the penalty is the accepted position itself. Keep all old first-order rows, translating their affine offsets to this new origin, and add rows at the proposed position when the line search rejects its first or third trial. The chosen weights are evaluated with the full nonlinear two-jet.

[Script](../scripts/r940_external_grid_storage_for_twelve_nested_pressure_grids_and_a_single_physical_trajectory.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/5685895ca3c25c5eb366b74df8832de6157d01e2/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 5685895ca3c25c5eb366b74df8832de6157d01e2, [run 49343511929](https://github.com/Rogerhu12/math-research-public/actions/runs/49343511929), job 151844964109. A previous in-memory attempt exhausted the runner memory. This version stores selected rows separately for each of the twelve training grids, reloads only one clock at a time, then rebuilds the complete test grids. The three selected counts were 11121921, 11182204 and 11555155 respectively. Over all tests below the largest sampled second-layer position correction has norm below $1.11\times 10^{-7}$. Focal margins here use $1-.29871\max |k_i|$. Both errors and margins are in ppm. The first four grid shapes were independent of the fit and the last two were among the training grids. All six retests use the complete sample sets, with no cut selection threshold.

| Clock | Radial | Angles | Old error | New error | Old margin | New margin |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 1440 | 71.223610 | 69.747260 | 265.654660 | 265.654660 |
| 30 | 13 | 1440 | 72.681576 | 69.019913 | 221.670555 | 221.682509 |
| 35 | 13 | 1440 | 70.873055 | 66.657722 | 132.832042 | 132.832042 |
| 0 | 15 | 1200 | 72.270672 | 70.101746 | 265.365505 | 265.365505 |
| 30 | 15 | 1200 | 75.169657 | 71.264794 | 225.369763 | 225.380039 |
| 35 | 15 | 1200 | 74.720910 | 70.129024 | 132.144918 | 132.144918 |
| 0 | 14 | 1440 | 71.894133 | 69.997619 | 304.942061 | 304.942061 |
| 30 | 14 | 1440 | 74.199432 | 69.173679 | 224.915781 | 224.928933 |
| 35 | 14 | 1440 | 73.138570 | 66.916602 | 132.136746 | 132.136746 |
| 0 | 16 | 960 | 72.452504 | 70.525945 | 289.840318 | 289.840318 |
| 30 | 16 | 960 | 75.793176 | 73.592292 | 221.711307 | 221.722965 |
| 35 | 16 | 960 | 75.786638 | 73.539802 | 116.780750 | 116.779819 |
| 0 | 14 | 960 | 71.849676 | 69.558082 | 304.942061 | 304.942061 |
| 30 | 14 | 960 | 74.024203 | 68.944934 | 224.915781 | 224.928933 |
| 35 | 14 | 960 | 72.883561 | 66.629624 | 132.136746 | 132.136746 |
| 0 | 12 | 1440 | 70.431012 | 69.552297 | 304.942061 | 304.942061 |
| 30 | 12 | 1440 | 70.645971 | 68.982714 | 225.369763 | 225.380039 |
| 35 | 12 | 1440 | 67.904609 | 66.621507 | 134.570510 | 134.570510 |

The worst independent error decreased from 75.793176 to 73.592292 ppm. On the $16\times960$ grid both later clocks still peak at $v=.578875$, with angles $.4908738521$ and $.4974188368$ respectively. At $14\times1440$ the same two errors are only about 69.17 and 66.92 ppm. Thus the next search has to test the narrow meridian contact between existing samples. None of these values establishes a continuous-time bound or the fixed-comparison refinement of the full trajectory.

| Output | SHA-256 |
|---|---|
| Archive 16796989997 | 2e993b3f5783161a0d3bbccda0d24a1aa52ec421f4b9ea035cf603362aa16089 |
| retained.npz | 31466a74e595592c991ebee94c64c3e14143067281bf4c387b841a36742b4675 |
| retested.npz | 7743ca17a4f718d4e7c061983521c24c1043e996bae0b8a43bee101234745803 |
| Tests, float64 little-endian | 33a150a56e62b3d2f23f621f04d2e924cde3685c4f8237e4572c94ae48e85c9a |

## Dense strips expose missed errors and reject the next field

Numerical evidence only. The [source](https://github.com/Rogerhu12/math-research-public/blob/83d84627bf37feb08a2078695abe7f0d2f5bfa6b/topics/visible-flex-new-mechanism/scripts/r940_a_third_cartesian_position_field_on_dense_latitude_strips_of_one_fixed_hermite_metric.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/83d84627bf37feb08a2078695abe7f0d2f5bfa6b/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 83d84627bf37feb08a2078695abe7f0d2f5bfa6b produced [run 49373185076, job 151951298002](https://github.com/Rogerhu12/math-research-public/actions/runs/49373185076/job/151951298002).

Start with the physical correction above. The old twelve grids saw at most 73.592293 ppm. Three new full grids with 23, 41 and 64 radial intervals per span see as much as 85.850608 ppm before any further change. A finer $1440\times720$ Cartesian spline field was fitted on selected contacts from four full grids and one narrow strip near $v=.578875$. On these **selected** contacts the last logged peaks were 69.511, 69.069 and 66.021 ppm or less. Revisit the entire indicated grids with the resulting field. The strip row uses three radial spans near the old contact. Each pair below gives the old and new maxima in ppm.

| Radial | Angular | Clock 0 | Clock 30 | Clock 35 |
|---:|---:|---:|---:|---:|
| 23 | 1920 | 71.592906 / 69.713089 | 82.045308 / 107.370121 | 83.753400 / 89.895646 |
| 41 | 1440 | 71.624711 / 69.874961 | 80.909787 / 107.641661 | 83.473659 / 89.895646 |
| 64 | 1200 | 71.680499 / 69.821148 | 82.860813 / 108.090773 | 85.850608 / 91.908781 |
| 313 (strip) | 1920 | 68.934865 / 68.934865 | 75.586800 / 75.830061 | 76.550043 / 78.886712 |
| 16 | 960 | 70.525945 / 69.488253 | 73.592292 / 108.249899 | 73.539802 / 90.713476 |

The last row is also a training grid. The whole-grid test at clock 30 reaches 108.249899 ppm near $v=.361559375$, $\phi=1.44971411$. Restriction to initially expensive sites missed new maxima even on the same grid. Reject this field. The [polar obstruction](../results/R940-the-polar-jet-of-one-frozen-tensor-rules-out-even-uniform-refinement-with-reach.md) separately prevents indefinitely accurate uniform refinement of this fixed Hermite tensor under the required reach. Subsequent solves change to the [actual repaired middle](../results/R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md) and check complete grids before accepting a step.

| Output | SHA-256 |
|---|---|
| Archive 16809136953 | 1277c2deff92743cf91866ddc5ff473dd2ca41c79c773e776a0ab316444e8b2c |
| retained.npz | 3f808080e2dec11bfee2726843fbfeca7743114890f95f08f6ba00d711791a62 |
| retested.npz | 74092ba1faa08f48df77dda37de5bf6bc108b0a88123ce6f15efa4363aa7f120 |
| Tests, little-endian binary64 | 32c7e560d036f270b32ded463aab9893a5292aca8a009b0461bbd0db76d3e765 |
