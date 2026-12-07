# A complete single-position test for upper and exclusion balls, and a five-determinant proof for the nonreal endpoint

Let an upper ball require $|y-c_i|\le r_i$ and an exclusion ball require $|y-c_i|\ge r_i$. Write $\sigma_i=+1$ for the former and $-1$ for the latter. In the common lift $(y,z)\in\mathbb R^4$ the constraints become the halfspaces
\[
 \sigma_i(z-2c_i\cdot y)\le \sigma_i(r_i^2-|c_i|^2).
\]
One upper ball gives an explicit finite bound on each coordinate of $y$. Add those bounds and $0\le z\le B^2$, where $B$ bounds $|y|$ throughout that coordinate box. This produces a compact rational polytope $P$ whenever the data are rational. A genuine point exists if and only if $P$ is nonempty and
\[
 \min_P (z-|y|^2)\le0\le\max_P(z-|y|^2).
\]
Indeed a genuine point gives the zero, and a segment in $P$ from a minimizer to a maximizer contains a zero by continuity. The minimum of this concave function is attained at a vertex. The maximum is the negative of a convex quadratic program. Its stationarity and complementary slackness conditions on any fixed candidate active set are linear with rational coefficients. A nonempty such system admits a rational point, so the extrema and their signs have exact rational certificates. This test concerns a single free material point with its prescribed centers.

## The actual five spheres

For the [terminal nonreal material witness](../computations/directed-closed-cube-tree-for-a-single-impossible-free-material-point-on-the-fixed-nonreal-cap-20261207.json), all four-row determinants are nonzero and the five signed normals have a strictly positive equilibrium. Thus the recession cone consists only of zero. The five intersections of four supporting hyperplanes are feasible and are the vertices of the resulting simplex. Evaluating $z-|y|^2$ at each vertex gives the following lower values, in squared world units, rounded down.

| Omitted sphere in the stored order | Original sphere data | Both upper balls expanded and both material exclusions reduced by 0.03 |
| --- | ---: | ---: |
| Negative hard normal ball | 0.372656334 | 0.140230574 |
| Material lower sphere 224 | 0.198208204 | 0.171160498 |
| Material lower sphere 243 | 0.133566128 | 0.067666115 |
| Material upper sphere 144 | 0.259785314 | 0.147396537 |
| Material upper sphere 238 | 0.102709730 | 0.039621132 |

The concavity minimum is positive in both cases, whereas every physical $(y,|y|^2)$ has value zero. This rules out all of $\mathbb R^3$ independently of recursive subdivision. The negative normal ball was unchanged in the second column. The [relaxed sphere data](../computations/independent-three-hundredths-reserve-in-the-five-active-nonreal-endpoint-balls-20261207.json) and [standard-library exact verifier](../scripts/r940_check_a_spatial_upper_and_exclusion_ball_obstruction_via_its_rational_four_dimensional_simplex.py) reproduce both columns. The verifier uses integer determinants, rational vertices, a positive exact equilibrium and the actual five inequalities at each vertex. This algebra applies to the registered initial metric, rolling radius and prescribed motion under the conditions of the [original geometric certificate](R940-one-free-material-point-rules-out-every-thick-completion-of-the-fixed-nonreal-sphere-at-the-prescribed-quarter-pi-hard-phase.md).
