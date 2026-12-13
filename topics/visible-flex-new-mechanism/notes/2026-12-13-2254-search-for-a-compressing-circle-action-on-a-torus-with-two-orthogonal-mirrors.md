# Two mirrors and a moving angular cross section

**Numerical evidence, unsuccessful.** The [sector length bounds](../results/R940-at-most-three-dihedral-mirrors-on-a-thick-torus-with-orthogonal-unit-longitudes.md) and [three-mirror diameter test](../results/R940-three-mirrors-force-a-nearly-maximal-diameter-and-a-narrow-common-passage-for-all-interior-center-loops.md) motivate testing just two orthogonal vertical mirrors. The aim is a stationary carrier for intrinsic meridian shifts. A change of image would still need a second step. Here all five varying shape trials fail even the carrier metric requirement.

The [script](../scripts/r940_search_for_a_two_mirror_torus_with_a_meridian_action.js) uses ordinary JavaScript. Run its file with Node or call the zero-argument function run() in V8. There are 162 unknown position coefficients on $0\le u\le\pi/2$ times a full circle $\phi$. The $X$ coordinate uses $\cos((2j+1)u)$, the $Y$ coordinate uses $\sin((2j+1)u)$, and $Z$ uses $\cos(2ju)$, all with $0\le j\le5$. Each has the full real trigonometric basis through frequency four in $\phi$. These parities impose the two mirrors by extension. They leave the two seam profiles and all three coordinate lists independent.

Write $G$ for the Gram matrix in the frame $\partial_u/4,\partial_\phi/1.5$. The metric term is the sample average of
$$
                 \log\frac{\overline{G_{11}}\,\langle G_{22}\rangle_\phi}
                                 {\det G}.
$$
The bar is a full average and angle brackets average one angular circle. This term is nonnegative by concavity of logarithm and vanishes on a regular grid exactly for the desired diagonal Gram matrix with constant first entry and angle-independent second entry. We also penalize positive eigenvalues of both $\pm{\rm II}-.96 G$, points outside radius $4.9$ or closer than $1.05$ to the axis, negative $X,Y$ in the first quadrant, and prescribed violations of bounds on the averaged speeds. These are soft constraints. They do not enforce a global rolling tube.

Seeds are tubes with a varying twist, a first height displacement, modulation in cylindrical radius and an extra vertical arch weighted toward the inner side. Use 300 limited-memory quasi-Newton iterations or earlier termination as coded, on a $16\times15$ midpoint and periodic product grid. The finer grid has $39\times37$ sites. Its comparison averages are recomputed on this grid. The peak is the maximum absolute relative Gram eigenvalue error using those averages. The curvature column uses the largest absolute principal rate on the finer grid.

| Script seed | Fit objective | Fit peak | Finer peak | Finer curvature |
|---|---|---|---|---|
| 1 | .07687 | .542 | .543 | 1.107 |
| 2 | .06882 | .565 | .567 | 1.337 |
| 3 | .07399 | .567 | .566 | 1.159 |
| 4 | .06882 | .565 | .567 | 1.337 |
| 5 | .07656 | .558 | .576 | 1.111 |

The discrepancy is already large on the fitted grid and persists off it. The tests vary all physical coordinates and the target longitudinal speed and meridian lengths. The results give no lower bound for other shapes or for the full function space. The next route releases the constant longitudinal speed across meridians instead of refining these trials.
