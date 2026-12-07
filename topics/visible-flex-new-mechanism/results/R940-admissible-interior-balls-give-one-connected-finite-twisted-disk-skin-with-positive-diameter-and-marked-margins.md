# A finite closed skin of the twisted disk passes the thickness and marked displacement tests

For the nonreal disk with coefficient (0.10+0.04i), the physical input consists of the inward and outward tangent centers at the original world positions. The native disk ends at (P=4). We also priced the longer input extended through the entire previously measured nonradial shoulder of radial width 0.18. Each envelope is defined by the full interior-center set, including its added sites. The original third moving disk is absent from these inputs.

## One closed finite body

At radius (R=0.92), take the 2,049 different sampled native sites and add 124 Cartesian sites inside their convex hull. Each added site is at least (2R+0.055) from the sampled exterior centers. The smallest original opposite-center difference from (2R) is zero, attained at a designated hard point and its own normal. The Delaunay input uses recorded deterministic center displacements of norm at most (5.007\times 10^{-7}). The diameter printed below uses the unperturbed centers. Its change from this dissection perturbation is at most twice this displacement.

| Quantity | Value |
|---|---:|
| Diameter from the interior centers | 7.883535516035775 |
| Number of edges, triangles, tetrahedra | 23,118 / 41,766 / 20,820 |
| Largest variance on a zero-set cell | 0.4268760211378081 |
| Global gradient radius from that variance | 0.7955890832779796 |
| Gradient radius minus one tenth of the diameter | 0.0072355316744021 |
| Unshrunk alpha-complex simplex counts in dimensions 0 through 3 | 2,173 / 12,316 / 18,086 / 7,942 |
| Betti numbers in dimensions 0 through 2 | 1 / 0 / 0 |

All finite zero-level cells enter the radius computation. The body has one boundary component and its boundary has genus zero according to the alpha complex. With the 124 added sites removed the radius is 0.6283944763484983 at the same unperturbed diameter. On the longer 0.18 shoulder, (R=0.92) with its own admissible Cartesian fill gives radius 0.8056542976120197 and diameter 8.22746309824034. Its thickness margin is negative, −0.0170920122120144.

## A rigorous displacement bound from eight actual marked points

The physical disk has the quarter-turn symmetry taking the horizontal coordinates through a quarter-turn and reversing the vertical coordinate. Select angular base indices 1 and 9 out of 64 and all four translates of each by 16 indices. At the terminal phase each label advances by 8 indices. Each orbit has zero centroid, so the translation in the least-squares Euclidean registration vanishes after centering. For one representative pair (p,q), set (D=p_xq_x+p_yq_y), (C=p_xq_y-p_yq_x), (Z=p_zq_z). With equal total weight on each of the two orbits and an overbar denoting the weighted mean, the least squared RMS residual over all orthogonal matrices is

\[
 \overline{|p|^2+|q|^2}-2\sqrt{\bar D^2+\bar C^2}-2|\bar Z|.
\]

Indeed the horizontally averaged cross covariance is the sum of a scalar and a skew part, while its cross terms with the vertical coordinate vanish. Its full nuclear norm allows orthogonal maps of either determinant. Apply the formula to the stored integer centers of the actual directed world-coordinate balls. After outward rational square roots, deduct the RMS of the sums of the two physical point errors at each label. This gives
\[
 \delta_{\rm mat}\ \ge\ \frac{2452416319041}{10^{12}}=2.452416319041 .
\]
Consequently the eight physical marks suffice for all initial diameters at most 8.17472106347. At the displayed finite diameter their margin above three tenths of the diameter is 0.08735566423026775. The rational mark calculation is independent of the floating mixed-complex construction.

## Scope and reproduction

The complete mixed-cell search uses floating nearest sites, circumcenters, alpha tests and explicitly perturbed finite centers. Its positive margin is a finite geometric result. Certification of a prescribed continuous hard disk and positive-width nonradial hard shoulder requires their continuum signed-ball inequalities, a source-to-finite variance transfer or direct continuum evaluation, and a relative smoothing on an open collar. A common metric on the exterior completion across time is a separate equation.

The actual action was run 47756588018, job 146421241982, with 6.656755350 seconds in the scientific loop. Artifact 16032441087 has 378211 bytes and SHA-256 `b5fd1edaa9c6fefea3a38bdbb91cfe592e2f0d1dbd499eab2e3c225a63b0a9e4`. It contains the exact arrays read by the floating geometric check and the distinct unperturbed hard centers. The marked-point archive is 16030506542, SHA-256 `a0468a334016c75340dad3eb40b4ccb7274fda9868ef3f13438f056a1e960dfe`. The source blob is `54f0fe0b0765adc42489885ddc1ba1dd0b252914`.

[Whole compact-envelope inequalities and variance transfer](R940-opposite-tangent-balls-determine-a-bounded-Wells-envelope-with-an-exact-diameter-and-a-global-variance-thickness-test.md)
