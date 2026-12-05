# New material paths tighten the two-rim lift test on the bounded spindle

On the unchanged `47527370240` initial induced metric we varied both material endpoint angles and the interior angular path using clamped cubic splines. Forty-eight new starts produced six distinct candidates. The retained fine Gram array guided the optimization. Each selected curve was then integrated independently on the original full Cartesian material jets at three new Gauss orders. The moving upper cap had $h=.86$, zero physical yaw, and material phase $\pi/2$, matching the [reduced-lift motion](2026-12-05-47530794564-both-actual-tangent-planes-reduce-the-admissible-polar-lift-of-the-single-continuous-spindle.md). The lower material quarter phase also remained fixed.

At the strongest sampled pair the lower and upper material angles are $5.788544921$ and $5.935951101$. Orders 5, 9, and 16 give lengths $1.610319583$, $1.610321755$, and $1.610321659$. The test direction is approximately $(-.081750310,.410644787,.908123200)$. With reach radius $.354$ the projected zero-lift hard chord is $1.396629431$ and the endpoint turn cost is $.078146793$. The three inferred fixed-reference lift ceilings are $.149257463$, $.149259854$, and $.149259748$. The last number is only $.002399821$ above the selected actual lift $.146859927$. This search supplies necessary tests for the hard correspondence of every bridge with that initial metric. It leaves the current lift admissible to these tests. The smallest value on the interpolated initial search grid was $.149264513$.

## Finite-position certificate

Let the given initial chain consist of material points in their original order. Suppose every corresponding initial spatial position lies within $\eta$ of its saved binary position, the final zero-lift endpoint positions have error at most $\eta$ each, and the unit endpoint normals have Euclidean error at most $5\,10^{-6}$. Assume the required two-sided reach is at least $r=.354$. Each successive pair with enclosed distance $d<2r$ has intrinsic distance at most $2r\arcsin(d/(2r))$ by the short-chord reach bound. Summing these upper bounds controls the true distance between the two marked endpoints without prescribing the intermediary geodesics. The fixed-reference metric distortion increases this maximum length by $\sqrt{1+\epsilon}$. For an arbitrary common reference the corresponding factor is $\sqrt{(1+\epsilon)/(1-\epsilon)}$.

At the final endpoints, for any unit $w$ with $w_z>0$, the least angle between $w$ and the allowed tangent plane equals $\alpha_i=\arcsin|w\cdot N_i|$. On an actual minimizing geodesic, the speed direction turns by at most $1/r$ per unit length. The first and last $r\alpha_i$ of the geodesic therefore lose at least $r(\alpha_i-\sin\alpha_i)$ each in projection onto $w$. The projected chord alone exceeds $\pi r$ for all positive lifts under consideration, so the two windows are disjoint. Adding the two losses to the projected chord provides the final length lower bound.

The calculations used exact binary fractions and a rational unit direction obtained by stereographic parametrization. For the short source chords we used $\arcsin x\le x+x^3/(3(1-x^2))$ and rounded each 74-bit square-root and arc upper bound upwards. At the final normals we used five positive nonleading coefficients of the arcsine series through degree 11. The fixed lift ceiling follows by dividing the remaining length budget by $w_z$. Selected certificates for $\epsilon=10^{-6}$ follow.

| Position uncertainty | Number of chords | Fixed-reference lift ceiling | Arbitrary-common-metric ceiling |
|---:|---:|---:|---:|
| 0 | 512 | .153873598 | .153874484 |
| $10^{-7}$ | 256 | .153949195 | .153950081 |
| $10^{-6}$ | 128 | .154290047 | .154290934 |
| $5\,10^{-6}$ | 64 | .155218768 | .155219655 |
| $2\,10^{-5}$ | 64 | .157368849 | .157369737 |

These ceilings are rounded upward in the table from exact fractions. They apply to all surfaces satisfying the given finite-position and normal boxes and the stated reach/registration assumptions. The original analytic donor positions have not been enclosed with directed arithmetic in these boxes. The Gauss integration numbers use the actual evaluated jets and are separate numerical measurements. None of the finite newly tested paths requires an update to the retained endpoint.

Run `47534052806`, job `145717418584`, completed the new calculations in 19.721 s. Trigger `44ec67b67d7e451fbfa7042a5a2952e41882a219`, path/certificate core `4514d14098b38ca7863b9e73c5a87fc6929337d6`, driver `c3d69695aee6293b6130da7928dcbce162095d33`. Artifact `15938891032`, 2,644,947 bytes, SHA-256 `5c09c2ff8a98e784d66b30deba2e0379b34739647d2168bea248737ef817e1a0`. It contains all six path definitions, the true integrands at all three orders, complete jets on the densest integration grids and the three nested actual position chains with their exact rational certificates.
