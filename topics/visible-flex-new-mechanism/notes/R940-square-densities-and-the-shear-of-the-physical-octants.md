# Square densities and the shear of the physical octants

These tests start from the [four scalar physical adjustment and its two-grid numerical conventions](./R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#shear-from-cumulative-physical-latitude-and-conditional-angle). The [positive square density theorem](../results/R940-a-positive-density-on-the-unit-square-for-the-whole-area-and-the-three-exact-mirrors.md) gives the exact cumulative-coordinate construction. This note measures the effects of imposing its traces and varying the remaining interior. All metrics are compared to the calibrated symmetric middle. The time samples cover the first half, with the other half represented by horizontal exchange.

## All four physical traces on the common conditional-angle graph

[Program](../scripts/r940_mixed_marginal_density_with_real_arc_traces_on_all_edges_of_the_physical_octants.py) at 3fd50780ba3e2ecd0eba83cbe2d1db17426e3c45, [run 49273636960](https://github.com/Rogerhu12/math-research-public/actions/runs/49273636960), job 151598013894. The radial label $v$ increases from the waist to the pole. In the notation of the [strip equation](./R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#a-common-conditional-angle-with-a-strip-area-correction), the mixed density before edge correction is
$$
        P_b(s(v),Y(\theta))=
        \frac{p_\theta(v,\theta)+h'(s(v))(B_t(\theta)-B_*(\theta))}
             {B_t(\theta)} ,
        \qquad h(s)=s^2(3-s)/2 .
$$
Here $Y$ is the target cumulative longitude. This has both marginals one by direct integration. Its angular-conditional and radial-conditional primitives reproduce equation (4) there. At each time compute the boundary traces of the theorem from cumulative physical arc speeds. Use second-order Taylor approximations to both meridian remappings and to the inverse waist remapping. Recover the two pole slopes from the last radial span by one-sided polynomial extrapolation. Take the differences from the traces of $P_b$, removing small quadrature integral defects by a multiple of $30q^2(1-q)^2$ in the appropriate cumulative variable $q$. Estimate the first derivatives of the resulting edge functions by differences.

Use the baseline version of formula (3) of the theorem with the extension functions
$$
 b_0(u)=(1-u)^j(1+ju)-\frac{60}{j+2}u^2(1-u)^2,\qquad b_1(u)=b_0(1-u).
$$
These have zero mean, the requested endpoint values and zero first derivatives at the ends. For a fixed order positivity is checked on samples only. Compute both primitives and derivatives of the resulting mixed density. Evaluate the two physical first derivatives at the separate shifted labels in the same mixed frame using the true second jets for Taylor estimates. Retain the full quadratic Gram of both resulting derivative pairs.

| Order $j$ | Angular divisions | Interior and edge peak, ppm | Edge peak, ppm | Determinant defect, ppm | Sampled density lower bound |
|---:|---:|---:|---:|---:|---:|
| 2 | 480 | 6438.68 | 5.488 | .259 | .3893 |
| 2 | 720 | 6542.43 | 5.366 | .261 | .3894 |
| 8 | 480 | 5521.87 | 5.488 | .196 | .3894 |
| 8 | 720 | 5619.47 | 5.366 | .196 | .3894 |

All four peaks occur at time 12 near $v=.0724$, $\theta=.317$. The numerical boundary defect measures the approximate inversions, derivative estimates and integrations in this implementation. Formula (2) of the theorem is exact for the true boundary data. The tests expose large propagated shear in the interior at both extension widths. They give no lower bound for another density.

The finer-grid diagnostic table digests for orders two and eight are 07ae77ddd64f257dc3f36c50b31cf0c0b7a8b9880508e49d777c789882bc5e71 and ac1e0ebce3e8ed001c30670dc4f5851d05017857567e1477977edc034f9c997e.

## Keeping the high angular remainder during the physical edge match

[Program](../scripts/r940_a_full_angular_primitive_with_all_physical_mirror_jets_in_the_common_area_square.py) at 580212e6b61d6c8e74ca16433d5176cadec65c96, [run 49273992234](https://github.com/Rogerhu12/math-research-public/actions/runs/49273992234), job 151599235569. Before the preceding edge interpolation use the strip solution with $\sigma=.65$ and 280 modes plus its full angular remainder. Recompute every boundary difference against that mixed density, including the new common-angle shifts and derivatives. Increasing the extension order now reduces the shear near the waist. The largest peak still occurs at time 12 near $v=.0724$ on both grids.

| Order | 480 angles, ppm | 720 angles, ppm | Largest fine-grid determinant defect, ppm |
|---:|---:|---:|---:|
| 2 | 6390.01 | 6436.84 | .229 |
| 8 | 5391.78 | 5435.13 | .098 |
| 24 | 2843.62 | 2874.64 | .040 |
| 54 | 1358.87 | 1372.76 | .040 |

At all orders the edge peak on the finer grid is 5.3012 ppm and the sampled density stays above .3894. Its largest full-disk value in the order 54 test has $\theta=.23998$. The order 54 fine-grid diagnostic digest is 78003c3c2b20c83c3c1ebc1a6487b52c005f83d3ea5e7e1d1e37495a95b95215. The large interior error concerns these particular extensions and the Taylor estimates only.