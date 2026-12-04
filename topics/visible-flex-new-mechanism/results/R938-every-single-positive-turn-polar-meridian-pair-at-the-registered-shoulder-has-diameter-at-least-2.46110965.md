# Every single-positive-turn polar meridian pair at the registered shoulder has diameter greater than 2.46110965

Assume that both spatial polar meridians are plane reflection curves, that an antipode of every point exists by the two vertical-plane reflections and the equatorial reflection, and that each tangent heading turns nondecreasingly from the outward horizontal at the pole to its registered value in $(0,2)$ radians. Let the two meridians have a common target meridional length in a rotational metric. At relative Gram error at most $10^{-6}$, every such realization with reach at least $D/10$ obeys

$$
D\ \ge\ \frac{94447329657392904273920}{38375912899337975998661}
  \ >\ 2.46110965.
$$

The data are the two terminal positions and tangents of the archived native shoulder mouth at 0.0087. The calculation allows an additional $10^{-5}$ in each position component and $10^{-4}$ radians in each terminal heading. The half-turn, height reflection and plane symmetries are assumptions on the physical realization. A small tensor error alone does not imply them. A different analytic donor must meet these four position-component and two angular windows to inherit the result.

## Removing the unknown curvature distributions

Write $r=D/10$, $\zeta=1/r$, $h=5+H/r$, where $H$ is the free pole height. In a vertical meridian plane use coordinates (horizontal radius, world height). The tangent is $T=(\cos\theta,-\sin\theta)$. A smooth meridian fixed by a reflection is a geodesic for the induced metric. Its curvature is bounded by $1/r$. Arclength here is its own physical arclength. Thus its pushforward under the nondecreasing angle satisfies

$$
d\mu_i=(\theta_i)_*(ds_i/r)-d\theta\ \ge 0
$$

on $[0,\Theta_i]$. Straight subarcs give point masses. At the end of each angular interval, the normalized location equals

$$
 (\sin\theta,\ h-6+\cos\theta)
  +\int_{[0,\theta]}(\cos v,-\sin v)\,d\mu_i(v).
$$

At an angle with a straight segment either endpoint of that segment gives the corresponding one-sided primitive. Assigning an atom to the preceding bin consistently gives the displayed endpoint convention. Antipodality puts every such vector inside the closed radius-five disk. The final vector equals $\zeta$ times the registered world position. The normalized physical length is $\Theta_i+\mu_i([0,\Theta_i])$. Relative Gram error gives a ratio of the two lengths of at most $\sqrt{(1+10^{-6})/(1-10^{-6})}<1.000002$ in either order. No polar radius profile is prescribed.

The independent bounds $0\le h\le10$ and $0<\zeta<5$ follow from the preserved antipodes of the pole and the long-axis endpoint, whose horizontal radius exceeds one. The bisector projection of every tangent is greater than $1/2$ since $\Theta_i<2$. Hence both normalized lengths are below 20, because their spatial endpoint chords are at most ten.

## Finite certificates

Choose bins as fractions of each actual terminal angle, allowing its entire uncertainty interval. Use only the nonnegative masses of the bins. For each rational unit direction, a lower bound on its projection over a bin multiplied by its mass is a necessary lower support contribution. Both the uniform Lipschitz bound and the midpoint derivative with second-order remainder apply. At each bin boundary the cumulative contributions satisfy the radius-five support inequality. At the final angle the corresponding signed inequalities enforce the registered positions with their uncertainty. All coefficients were rounded outwards to the common $2^{-38}$ grid using rational Taylor bounds. The resulting finite problems are outer relaxations for unrestricted positive measures, rather than fits to a prescribed heading basis.

For an integer-rounded nonnegative multiplier vector $y$ and relaxed rows $Ax\le b$, the exact bound for the objective is
$$
  \zeta\le y^Tb+\sum_j U_j\max\bigl(0,e_{\zeta,j}-(A^Ty)_j\bigr),
$$
where $0\le x_j\le U_j$. Evaluating the right side with integers certifies the bound independently of the floating optimization. The free 192-cell problem used 386 variables, 13972 constraints and six nonzero multipliers. The 96-cell problem gave $D>2.44343508$. The 192-cell outer problem remained feasible under $H\le1.25$, $D\le2.506$ or $D\le3$ separately. The relaxed height was about 1.15873950. These facts leave the positive-turn design space open. A smooth density, both actual spatial endpoints, a common metric and the two principal-curvature and global tube bounds still require construction.

Run [47355989731](https://github.com/Rogerhu12/math-research-public/actions/runs/47355989731), job 145120522315, performed eight new problems on the 96- and 192-cell levels. It skipped the [previous coarse calculation](../notes/2026-12-04-47355720261-the-first-angular-measure-diameter-bound-and-the-preserved-partial-run.md). The trigger, source, configuration and workflow were `b9d6ecf2a3b74492f59b7f9c3300812d497c8eb8`, `7f50ebe412068398eabb359a4e37355962e2e9f2`, `77b82e23410262b257b4d0d8debd10917faac937` and `174ef6a0133d63556ae591f2859be857b4b24684`. Each certificate also retains the complete relaxed primal masses. The unrestricted 192-cell file is 2497 bytes, SHA-256 `62b06fed50219b12d79c086c744404d15464a01873ee5ac9c43c4d5598549692`. Archive 15851927491 is 5241 bytes, SHA-256 `eead142713eb8fe2201f02b546334c674ed63eb6825c296d5048ae0db8c80e67`. The 6067-byte summary has SHA-256 `be782a5338f1af6c8aeb5fcecb59b86b8d26c6c40b89f15c436c9e4f0fe4a507`. Inner time was 6,088,791,752 ns. Outer time including imports and that computation was 6,588,793,181 ns.
