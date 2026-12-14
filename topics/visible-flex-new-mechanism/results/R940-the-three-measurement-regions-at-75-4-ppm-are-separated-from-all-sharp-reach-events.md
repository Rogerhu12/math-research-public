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