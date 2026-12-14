# The three high test regions of the 75.4 ppm sphere are separated from its limiting reach

**Proved with interval arithmetic.** Take the [453-pair physical update](./R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md#joint-positions-across-the-old-support-boundary-at-754-ppm) and its one smooth comparison. This statement concerns that physical motion specifically. It uses neither the later 1034-pair change nor the polynomial initial sphere from the variational alternatives.

Let $K$ be the material union of the closed pairs
$$
              (48,71),\qquad(54,76),\qquad(55,76)
$$
with all their reflections. All points requiring more than 75.25 ppm in that comparison, if any, belong to $K$. Let $Y_t$ be the actual positions, $M_t$ their unit normals and
$$
 r_*=\min_t\operatorname{reach}(Y_t),\qquad
 Q_t(p,q)=\frac{2|M_t(p)\cdot(Y_t(q)-Y_t(p))|}
                    {|Y_t(q)-Y_t(p)|^2}\quad(p\ne q).
$$
Then
$$
 .298749\le r_* < .299122,\qquad
 \sup_{\substack{p\ne q,\ t\in[0,1]\\p\in K\ \mathrm{or}\ q\in K}}
                  Q_t(p,q)<\frac1{r_*}.                               \tag{1}
$$
Thus the entire material region left above the 75.25 ppm level in the certificate has uniform slack for the sharp whole-motion normal chord test. The latter strict gap also holds on a sufficiently small open neighborhood of $K$. The 75.25 level is an upper-bound classification. This proof does not require that the optimal comparison still exceeds that level.

## Two focal estimates on the actual motion

[Script](../scripts/r940_true_focal_separation_over_the_three_high_pairs_and_their_closed_angular_neighbors.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/dee9490851ba09605af7d1276068fac7d30dc483/.github/workflows/angular-projection-at-seventeen-spheres.yml) at dee9490851ba09605af7d1276068fac7d30dc483, [run 49343852132](https://github.com/Rogerhu12/math-research-public/actions/runs/49343852132), job 151846176489. Restore the four archives in the 453-pair proof. The run checks the component vertex hashes and reconstructs all 453 supports over the original 689-pair position before evaluating any derivatives. Archive 16788945653 has SHA-256 dc5c1a4ea789ce66b9deb78617808c5e038a7330ac54b3afb8c41de00bda01ca and global-focal.json has SHA-256 149461890c294f36001be6783b33dff948f2cbb962dae54105431c5ab772b5d1.

Take the 21 closed pairs obtained by including each immediate angular, meridional or diagonal neighbor of $K$. For each side of each pair use the same verified two signed focal matrices as in the original proof at radii $.299,.300,.305,.315,.340,.38,.46,.6,.9$ in sequence, keeping the last complete success before any failure. The test covers all 43 affine links and 28 true cubics for that side, then the symmetry and time exchange cover the motion. Both physical sides are tested independently. The six results on $K$ are as follows.

| Pair | First radius | Leaves | Reflected radius | Leaves |
|---|---:|---:|---:|---:|
| $(48,71)$ | .300 | 182 | .38 | 104 |
| $(54,76)$ | .300 | 158 | .38 | 170 |
| $(55,76)$ | .300 | 157 | .38 | 118 |

In particular both absolute principal curvatures throughout $K$ are at most $1/.300$. Across the full 42 sides, five had their last successful test at .299, twelve at .300, four at .305, eight at .340, eleven at .38 and two at .46, using 4122 accepted leaves in the retained tests. Failure at a larger radius gives no converse statement.

For an upper witness take the initial pose at the left angular end of cell $85$ on meridian span $53$, with local meridian coordinate $9/20$. Evaluate the five true first and second derivative vectors from the same focal polynomials by taking local angular argument $-1$ and the six degree-five meridian Bernstein weights at $9/20$. In their common frame let $E,F,G$ and $e,f,g$ be the two forms, $D=EG-F^2$ and $T=Ge+Eg-2Ff$. The reciprocal maximum absolute curvature is
$$
        \frac{2D}{|T|+\sqrt{T^2-4D(eg-f^2)}} .
$$
The normal is computed from the first two vectors. Extra tangential terms in the second derivatives vanish against that normal. Directed evaluation gives
$$
       [\,0.2991213333420257846844700\ \mathord\pm\ 7.04\cdot10^{-26}\,].
$$
The script also records the stricter trial comparison with $.299$, which this witness does not meet. The upper bound $.299122$ suffices.

## Excluding nonlocal contact with either endpoint in the high regions

The original position tube applies to the whole 453-pair movie. In particular it gives the lower bound in (1), and the [anisotropic transversality calculation](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality) gives, for $L=\operatorname{diag}(1,1,.0491648)$,
$$
              M_t\cdot L(Y_t-.30 M_t)>0 .
$$
Indeed the movement bound $.00014$ lies below the position-only window $.0002174$. Thus $M_t\cdot L(Y_t+s M_t)>0$ for every $|s|\le r_*$. Use the continuous outward normal here.

If the strict supremum gap in (1) failed, take a converging sequence of times and both material arguments with one endpoint in $K$. The sharp normal chord test gives $Q_t\le1/r_*$ everywhere. Coalescing endpoints in the limit are impossible by uniform spatial $C^2$ regularity, regularity of the parametrizations, and the focal inequality on $K$. Otherwise one obtains an empty open ball of radius $r_*$ touching the limiting pose at both endpoints. Its center lies on both normal lines.

When the endpoints are closer than $2r_*$ the [midpoint projection argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#the-non-diametric-contact) gives the whole shorter ball arc on the sheet. This arc has curvature $1/r_*$ in the surface normal direction at both ends, contradicting the focal inequality at the endpoint in $K$. At distance $2r_*$, the two outward surface normals are opposite because the open ball lies in one component of the complement and has the same side at both smooth contacts. Both normals would have positive scalar product with $L$ applied to the same center, which is impossible. This proves (1). The same compactness argument applies to endpoints tending to $K$.

The argument concerns the minimum reach over **all** times. It does not compare every individual pose's own sharp radius with the strain at that pose, and transferring the gap to a new minimizing sequence would require further estimates.

## The near-limiting label still requires more than 72.9366 ppm

Use [the pointwise derivative reconstruction](../scripts/r940_enclose_the_three_actual_gram_entries_on_every_link_at_a_near_limiting_focal_point.py) at efa34bcb6cd6b1c0380eb05ac8a6ec38ab7f60ea with [its own workflow](https://github.com/Rogerhu12/math-research-public/blob/efa34bcb6cd6b1c0380eb05ac8a6ec38ab7f60ea/.github/workflows/angular-projection-at-seventeen-spheres.yml). [Run 49345479482](https://github.com/Rogerhu12/math-research-public/actions/runs/49345479482), job 151851998090, restores exactly the previous physical positions. Archive 16786447504 has SHA-256 8a253489cac34f715f55be6e65a743134b08e652567ee6ee292300c517ec5ed8 and global-gram.json has SHA-256 da56f0927dbac5e678816fedbcc0f952092317faba1ebae40beef58c8fd2c9c4.

At the initial focal witness $j=85,k=53$, angular coordinate $-1$ and radial Bernstein parameter $9/20$, keep the same two columns of the focal calculation. The second column has an angular sign reversal on the reflected time portion, and the exchange of Cartesian axes on that portion preserves the Gram matrix. The two column scales are fixed at this label. The three entries of $G_t$ satisfy the following outward bounds.

|Entry|Initial value within $10^{-13}$|All 142 links|
|---|---:|---:|
|$G_{11}$|.5019275925286|[.50192610786, .50199874141]|
|$G_{12}$|.0957913916320|[.09576174772, .09580651652]|
|$G_{22}$|.7384092559194|[.73834108297, .73843689038]|

For temporal Bernstein columns $D_i$ of common degree $n=1$ or $3$, the coefficient at $r$ of their Gram matrix is
$$
 \sum_{i+j=r}\frac{\binom ni\binom nj}{\binom{2n}r}
    \frac{D_i^TD_j+D_j^TD_i}{2}.
$$
The run forms all coefficients by interval arithmetic, subdivides each true time link six times dyadically and takes the largest upper bound of $\|G_0^{-1/2}G G_0^{-1/2}-I\|$ over the resulting controls $G$. Convexity bounds the whole motion. The actual final value gives the other side. The full supremum relative to the initial pose is between 143.4285224557 and 143.4285224558 ppm.

Number the actual knots from $0$ to $142$. At the same label the two true knots $142,1$ give
$$
 \lambda=\lambda_{\max}(G_1^{-1/2}G_{142}G_1^{-1/2})
           >1.0001458839050432 .
$$
Thus **any** one positive comparison at this label requires error at least $(\lambda-1)/(\lambda+1)>72.93663238\cdot10^{-6}$, by testing the two opposite inequalities in a maximizing direction. For the four nearby cell centers $(84,53),(85,53),(85,52),(85,54)$ the pairs of knots $(142,1),(140,1),(140,8),(0,142)$ likewise give separate lower bounds $73.2185,73.1764,71.4194,72.2537$ ppm, rounded down.

In particular, even if the comparison metric is free, leaving every first derivative unchanged through all times near this label prevents 1 ppm. This calculation alone does not locate a point attaining $r_*$, nor does it exclude material remapping there.
