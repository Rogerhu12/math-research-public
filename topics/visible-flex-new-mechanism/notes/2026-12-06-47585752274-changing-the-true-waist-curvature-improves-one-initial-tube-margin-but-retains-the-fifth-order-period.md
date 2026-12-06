# Changing the true waist improves one initial thickness margin and retains the fifth-order period

The waist on \(0\le z\le l=x-.018\) now has the physical radius
\[
 R(z)=\tau\left[\sqrt{1+z^2}+\mu z^2(1-z^2/l^2)^4\right].
\]
The perturbation vanishes with its first three derivatives at \(l\). The cap and the two endpoint jets of the quintic splice therefore preserve their original formulas. In each design the seam and waist radius first fix the closed standing mode and its computed cubic period. All subsequent variations use that one frozen surface and its induced metric. The width and the polar aspect differ across rows.

At a reflected waist \(u_1(0)=1,h_1(0)=R'(0)=0\). Differentiating the true order-two system gives \(u_1''(0)=-3R''(0)/\tau\). In the signed meridional curvature the normal-speed contribution at first order is \(u_1''(0)\cos2\phi\). The base meridional acceleration is radial, so its contraction with the first-order change of normal vanishes there, and the first-order metric variation is zero. Thus \(\mu=-1/2\) removes both this particular curvature and its local first-order change. At nearby heights the measured principal-curvature budget can still fail.

| Cap aspect | Waist perturbation | Selected waist radius | Initial sampled thickness excess | Finer fifth projection |
|---:|---:|---:|---:|---:|
| 0.68 | 0 | 1.842845669 | 0.02377100 | 0.002253699 |
| 0.72 | 0 | 1.829882056 | 0.01815597 | 0.001811188 |
| 0.76 | 0 | 1.817804624 | 0.00794747 | 0.001466122 |
| 0.62 | -0.08 | 1.851940239 | 0.03224825 | 0.003177519 |
| 0.62 | -0.22 | 1.826217699 | -0.05824904 | 0.003233058 |
| 0.62 | -0.5 | 1.753692697 | -0.15561850 | 0.003650968 |
| 0.62 | -0.7 | 1.684378202 | -0.18431233 | 0.004381045 |
| 0.62 | 0.06 | 1.871762795 | -0.03560214 | 0.003182975 |
| 0.53 | 0 | 1.898355149 | 0.02061868 | 0.005510087 |
| 0.48 | -0.22 | 1.867178450 | -0.03919052 | 0.007749390 |
| 0.54 | -0.5 | 1.768979748 | -0.14361976 | 0.006001896 |

The finest fifth period stays positive in all eleven surveyed designs. The largest positive sampled initial thickness excess is .03224825 at \(\lambda=.62,\mu=-.08\). The true waist with \(\mu=-.5\) loses its initial budget away from the center. The smallest computed fifth period is .001466122 at \(\lambda=.76\). These are design-specific floating calculations. The separate [whole initial tube theorem](../results/R939-four-short-ellipsoidal-cap-spheres-have-directed-initial-tubes-and-a-true-closed-standing-mode-on-each-seam-bracket.md) applies to the four stated unmodified waist boxes. The [finite-tolerance inward parallel waist bound](../results/R939-the-length-of-the-inward-parallel-waist-limits-the-two-marked-diameters-of-a-thick-reflection-symmetric-spindle-at-finite-metric-tolerance.md) also explains why a waist-only displacement objective can be too weak for the complete sphere.

Run **47585752274**, job **145880241065**, completed from **4e10476cd8810f05493741dd84b7c509da4dc326**. Sixty-five newly evaluated two-ended second-order fields and twenty-two higher-order resolutions were archived. The three previously selected unmodified designs supplied the remaining fifth-order baselines. Artifact **15960810801**, 4288157 bytes, SHA-256 **e18c32ee6ddccec4f4a6b7703feea4f58d2df1806ddc007d2142dc63e31f36da**. [Source](../scripts/r940_change_a_full_waist_profile_to_test_the_fifth_condition_while_the_closed_mode_and_cubic_remain_on_each_new_metric.py). [Designs and resolutions](../computations/waist_design_for_simultaneous_closed_second_cubic_and_fifth_conditions_20261206.json).
