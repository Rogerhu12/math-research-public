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