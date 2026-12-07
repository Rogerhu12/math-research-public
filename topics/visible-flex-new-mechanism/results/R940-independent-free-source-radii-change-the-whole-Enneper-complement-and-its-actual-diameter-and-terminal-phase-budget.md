# Independent source radii for the complete Enneper complement

Let $a_i\in\mathbb R^3$ be the source sites, let $R>0$ be the rolling radius used to define the source, and write $w_i^2=R^2+\beta_i>0$. The sites on the native hard disk keep $\beta_i=0$. For a probability vector $\mu$ on the source sites write $m=\sum_i\mu_i a_i$ and $V(\mu)=\sum_i\mu_i|a_i-m|^2$. Define the entire body by the closed sublevel $K=\{f\le0\}$ of

$$
2R f(x)=\min_{\mu}\left[|x-m|^2+\tfrac12V(\mu)-R^2-\sum_i\mu_i\beta_i\right].
$$

For a fixed minimizing simplex the derivative with respect to $\beta_i$ is $-\mu_i$ in $2Rf$. Thus a supporting free site's radius can change the normal position even when its Cartesian site stays fixed. Ties give one-sided derivatives. The usual differentiability in $x$ follows from strict convexity in the barycenter $m$. The gradient is $(x-m)/R$.

## Hard contacts and diameter

For a prescribed point $p$ and unit outward normal $N$, include the site $p-RN$ with $\beta=0$. The point and normal lie on the zero set whenever every source satisfies

$$
|p+RN-a_i|^2-2\beta_i\ \ge\ 4R^2 .
$$

Indeed the displayed inequalities are exactly the first-order minimizing conditions at the single-site probability. The resulting value is zero and the gradient is $N$. Applying the test over a hard open patch gives the original surface on that patch whenever the gradient is nonzero there. The test must be established with the continuum of hard sites and with every added free site for an analytic hard patch.

For any $s>0$, set $d_i=(s^2+w_i^2)/(2s)$. Then

$$
K\ \subset\ \operatorname{conv}\bigcup_i\overline B(a_i,d_i),\qquad
\operatorname{diam}K\ \le\ \max_{i,j}\{|a_i-a_j|+d_i+d_j\}.
$$

If $x\in K$, some $\mu$ gives $|x-m|^2\le\mathbb E_\mu w_i^2-V(\mu)/2$. The inequality $\sqrt z\le(s^2+z)/(2s)$ gives $|x-m|\le\mathbb E_\mu d_i$. The Minkowski sum of the balls with these weights is the ball centered at $m$ of radius $\mathbb E_\mu d_i$, and it lies in the displayed convex hull. Setting $s=R$ gives $d_i=R+\beta_i/(2R)$ and prices an actual diameter change at fixed site positions.

## All three-dimensional power cells

For a regular simplex $S$ and its dual power face, take $m=\mathbb E_\mu a_i$ for $\mu$ supported on $S$. For $y$ in the dual face put $\alpha=|y-a_i|^2-2\beta_i$ for every $i\in S$ and $x=(y+m)/2$. The minimizing condition for $f(x)$ holds. Direct expansion gives

$$
8Rf(x)=\alpha+V(\mu)-2\mathbb E_\mu\beta_i-4R^2.
$$

The gradient on a zero point therefore satisfies

$$
R^2|\nabla f(x)|^2=\frac{\alpha-2R^2}{2}.
$$

The available values of $\alpha$ on this zero cell form the intersection of the range on the dual power face with

$$
\left[4R^2-\max_{\mu\in S}\{V(\mu)-2\mathbb E_\mu\beta_i\},\
4R^2+2\max_{i\in S}\beta_i\right].
$$

To check the formula, $V-2\mathbb E\beta_i$ is concave on the probability simplex, so its minimum occurs at a vertex. Its maximum is the power circumradius if the affine power circumcenter belongs to the primal simplex. Otherwise the maximum occurs on a proper face and follows by recursion. The Cartesian product of the primal and dual faces permits $m$ and $y$ to vary independently. The calculation includes the zero-dimensional primal cells and any hidden weighted sites are omitted from the regular complex.

On the interior of each full mixed cell, $R D^2 f= I-2\Pi$ where $\Pi$ is orthogonal projection onto the direction space of the primal simplex. The gradient is continuous across the cell boundaries and consequently $|\nabla f|_{\rm Lip}\le1/R$. A verified lower bound $R|\nabla f|\ge r$ everywhere on the zero set gives rolling balls of both signs of radius $r$ by the quadratic Taylor inequalities. The floating enumeration below checks the actual finite source. Directed bounds on a prescribed continuous donor are a separate step.

For the topology, use the compact set of pairs $(x,\mu)$ satisfying the defining sublevel inequality. Its fibers over $x$ are convex since the objective depends convexly on $\mu$. Sending $(x,\mu)$ to $(m+\sqrt2(x-m),\mu)$ identifies this set with the pairs $(y,\mu)$ satisfying $\sum_i\mu_i(|y-a_i|^2-2\beta_i)\le2R^2$. Their fibers over $y$ are convex and the image is the union of the balls with squared radii $2w_i^2$. The two proper maps with contractible fibers induce the same homology for these compact semialgebraic spaces. Intersecting the balls with their power cells preserves the union and computes its homology from the weighted alpha complex at level $2R^2$.

## Reproducible physical experiment

The Cartesian source set starts at the archived 35,161-site cap. Each tested donor radius receives its own native tangent-ball centers, clearance limits on the free weights and hard material labels. The prescribed phase follows the weighted diameter bound and the all-orthogonal marked lower bound. At every accepted change the free stations are projected onto the new zero set and the material path constraints and limiting cells are evaluated again. [Implicit and regular-triangulation evaluator](../scripts/r940_query_the_entire_weighted_skin_and_export_its_true_regular_tetrahedra_for_independently_variable_free_site_weights.cpp) · [All-cell radius](../scripts/r940_measure_the_actual_gradient_on_all_zero_set_cells_for_independently_weighted_Wells_sources.py) · [Complete weighted deformation](../scripts/r940_release_the_individual_free_ball_weights_and_native_disk_radius_in_the_whole_coupled_Enneper_cap.py)

On independently perturbed copies of the physical source bank for native radii $1.075$, $1.10$ and $1.125$, the uniform-weight control used 285,039, 284,734 and 284,214 regular tetrahedra. The whole-cell radius agreed with the independent ordinary Delaunay computation to $0$, $0$ and $5.6\times10^{-17}$, respectively. Both methods returned Betti numbers $(1,0,0)$ on each control. The first run stopped during JSON serialization of its initial measurement. The corrected run reuses all three completed controls. [Uniform-weight control](https://github.com/Rogerhu12/math-research-public/actions/runs/47821062261) · [Variable-weight calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47822191378)

## Joint results on the three complete finite sources

Changing individual weights reduced the number of material constraints violated on the smallest disk. Its independent graph retained 48 violations. Each trial measured all zero-level mixed cells, the diameter, and the two clusters of material sites on the newly projected surface. The diameter determines the target reach in this calculation.

| Native radius | Accepted weight changes after initialization | Final phase | Diameter | Minimum gradient radius | Required radius | Marked lower bound | Violations on independent material sites | Largest squared excess |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.075 | 2 | 0.610124 | 4.410916 | 0.446312 | 0.441092 | 1.324275 | 48 / 3,458 | 0.090249 |
| 1.10 | 1 | 0.586857 | 4.463556 | 0.442590 | 0.446356 | 1.340067 | 395 / 3,331 | 0.277154 |
| 1.125 | 0 | 0.557155 | 4.458191 | 0.420419 | 0.445820 | — | 941 / 3,459 | 0.57765 |

For native radius 1.075 the working graph reached 26 violations among 2,171 sites. The independent graph evaluated 9,959,040 path comparisons. Its worst station was 21,736, with hard labels 202, 57, and 434. The finite regular complex had Betti numbers $(1,0,0)$ and 4,739 hidden weighted sites. This finite source meets the sampled diameter and thickness budgets. Its material violations leave the long-phase construction open. The other two experiments ended below the required gradient radius.

The archives for the three rows have IDs 16061983021, 16063535745, and 16061312511. Their SHA-256 digests are `4dc8eaef6e22f8729f03928ec4d253e9d81d4e57508a4e353dd3a63ca4fc0a92`, `74f0aa36f04e294e14f06aa82d7ea47ad4c875d70661b8e039c33c303745a105`, and `797a420fe6d7ad5869b02ca538730ad9249e0d69e878a11042a3c5edb4042b32`. [Three completed whole-source experiments](https://github.com/Rogerhu12/math-research-public/actions/runs/47822191378)
