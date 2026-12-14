# Physical height solves on one Hermite comparison

**Numerical experiments.** Use the same [calibrated 40-span controls and Hermite comparison](./R940-square-densities-and-the-shear-of-the-physical-octants.md#solving-omitted-clocks-separately-with-the-unchanged-hermite-tensor). Each calculation recovers an actual spatial height, two inverse material coordinates and a scalar restoring the physical area by quadrature. The comparison is held fixed. Each independent retest uses the actual inverse-map differential and physical two-jet. The common Hermite data describe the numerical comparison in the chosen chart. No all-space smoothness or complete spectral certificate is inferred from these finite tests.

The angle count is the number of intervals in one quadrant. The radial count gives sites per each of the 102 spans. The focal margin is $1-.29871\max_i|k_i|$ for the corrected position. The movement is the maximum sampled norm after the final area adjustment. The slope is the maximum sampled operator norm of the graph differential on the old tangent plane before that adjustment. The peak coordinates are given on the original side of the inverse material map. The scalar area adjustment is recomputed separately on each test grid.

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