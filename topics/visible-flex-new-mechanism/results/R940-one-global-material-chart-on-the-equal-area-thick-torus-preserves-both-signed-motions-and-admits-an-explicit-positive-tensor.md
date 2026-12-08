# A global material chart on the equal-area thick torus

Let $X_t$ be the complete eight-step spline torus in its raw coordinates $x\in\mathbb R^2/\mathbb Z^2$. Let $s(t)=\sqrt{A_0/A_t}$ be its [certified physical area normalization](R940-the-complete-moving-bour-torus-has-an-exactly-equal-area-thick-physical-family-and-one-material-area-form-with-both-motion-witnesses.md). We define the new material motion by
$$
 Y_t(z)=s(t)X_t(K_t^{-1}(z)).
$$
Here $K_t(x)=x+k_t(x)$ is one specified periodic biquintic spline in space, affine between the 69 ordered knots in $\{j/64\}\cup\{j/6\}$. The coefficients of $k$ are binary64 numbers interpreted as exact dyadic rationals. They define the actual registration. The entire material surface is the same oriented two-torus at every time.

## Choice of the field and continuous registration

To choose the coefficients, evaluate the earlier positive physical-to-material map at each raw grid site. Invert its small material displacement, apply the explicitly computed triangular area coordinates, and invert the four alternating determinant-one Hamiltonian shears in reverse order. Interpolate the resulting displacements on the $81\times73$ raw grid for each of the 69 physical time knots. This constructs a new forward map. Its Jacobian need not have the exact area of the earlier analytic area coordinates away from the interpolation sites. The true physical area of $Y_t$ is exactly $A_0$ for every time.

Run 48069920779, job 147489708248, produced the forward coefficients and one static $81\times73$ positive symmetric tensor $g$. Artifact 16170579214, SHA-256 `77f55bebf3b8cfee5e8f9f516635a11159cfe576e3e2223a92e9c8236efd892e`, contains the two binary fields. The chart member has SHA-256 `a5d1a7b290162ec457bb4f9ede845250b10c733968314e8bc150b3b1a6544ced`, and the tensor member has SHA-256 `477d5bd8e91b0a3df245ee60d7e500f501bf7ba4e849e94067d643007a5f11da`. Every tensor coefficient passes the two exact rational principal-minor tests. The nonnegative partition of unity of the cardinal quintic basis makes $g$ strictly positive everywhere.

Run 48070633202, job 147492247578, evaluated the two columns of $DK$ on all $68\times88\times82=490688$ closed spacetime cells. The spatial first derivatives on a cell are within the convex hull of the scaled first Bernstein control differences. The derivative for any intermediate time is the same affine combination of the two endpoint derivatives. Outward arithmetic proved
$$
 \det DK_t(x)>0.32706137325,\qquad
 \|(DK_t(x))^{-1}\|_2<6.589405193 .
$$
The second bound uses $\|DK\|_F/\det DK$ as an upper bound on the inverse operator norm. Every cell passed directly. Since $K$ is a periodic displacement of the identity, its degree is one. Compactness and positive differential give a covering, and degree one gives a diffeomorphism. The knots match and the inverse bound is uniform, so the family and its inverses are continuous in the spatial $C^2$ topology. The inherited physical image certificates give
$$
 D_0\le2.66478,\quad \operatorname{reach}(Y_t)>.26647915,\quad
 \delta_E>.06978903 .
$$

## Two material-motion certificates

The selected 25 material sites are rational points of the shifted $49\times57$ grid with shift $283/1000$. At each endpoint each raw preimage was evaluated by rational quintic evaluation and Newton correction with dyadic rounding. Integration of the inverse Lipschitz bound along the material displacement controls the raw position error. The two original physical splines are evaluated at that preimage with exact rational arithmetic. At the terminal time the scale belongs to the previously proved interval $[.99973233516459,.99973237092106]$. Including the small raw inversion errors and final coordinate rounding gives a uniform position error below $5.725\,10^{-8}$ in the world $\ell^1$ norm.

For each sign and each proposed witness, use its integer weights and all initial and final positions. Subtract both weighted centers. The four leading principal minors of the resulting rational quaternion correlation bound are strictly positive. The resulting squared residual lower bound holds for every rigid motion of the required determinant, including arbitrary translation. Deducting the two endpoint position errors gives
$$
 \delta_{+}>.31151047572D_0,\qquad \delta_{-}>.50949192259D_0 .
$$
The artifact of the directed calculation is 16171837675, SHA-256 `52bffc9833fa9ac701afe6e9d1475efe9c746edbf44552d407f571c8b80970da`.

## Registered metric

At the 69 fit times the spatial pointwise common-center calculation yielded ordinary lower and upper values .27632554 and .27633813. Independent evaluation at the 69 physical knots and all 68 midpoints on $49\times57$ different material sites gave relative generalized eigenvalues in $[.72587354,1.27419187]$ against the one retained tensor. The sampled variation of the pointwise area form from constant reached .00282979. These finite measurements use the defined single chart. A continuous tensor certificate can test the equivalent inequalities in raw coordinates,
$$
 (1-\epsilon) DK^Tg(K)DK\preceq s(t)^2 DX^T DX
       \preceq (1+\epsilon) DK^Tg(K)DK .
$$
One-ppm common metric closure remains open.

### Uniform certificate on the closed torus for the entire time interval

For the fixed quintic tensor of this note and the same chart $K$, the entire family satisfies
$$
 .52g\prec G_t\prec1.48g \qquad (0\leq t\leq1).
$$
Both motion estimates and the normal tube above apply to this registered family. The tensor is positive because its coefficient matrices are positive definite and the tensor-product B-spline basis gives nonnegative weights summing to one.

The two raw-coordinate pencils in the previous display were tested on the common spatial knot partition for the world and material fields, crossed with each of the 68 time intervals. The physical area scaling uses its directed interval on the actual time subset. The first traversal accepted 6,232,218 leaves and saved 3,814,069 unresolved addresses. The next traversal restricted the target to each material knot rectangle intersecting the chart image. It evaluated the target and its first derivatives at the center of the clipped rectangle with directed Bernstein weights. The three second-derivative enclosures control the Taylor remainder on the entire clipped rectangle. A single shear, chosen for conditioning, is applied by congruence to both sides of each physical matrix inequality. The enclosure has vanishing spatial width as the chart image shrinks. Accepted ancestors cover all requested descendants.

The second traversal inspected 1,049,702 boxes and ended with 13,908 open addresses. The last traversal recovered the full encoded sequence of spatial and temporal halvings for each address, repeated the same test at that subcell, and continued subdivision only there. It inspected 42,900 boxes, accepted 28,404 leaves and left zero unresolved. The three successive runs were 48070972535, 48072550093 and 48073466749. Their artifact SHA-256 digests in the same order are `514dbe954cc189d63ab3b1f59795c198fc5e83444df0420f919b143d1a7fa84a`, `6d6df29c72e0f490da60c893e08b26812b49dc0fa6ba444c5b3e91519554e866` and `ac98f2ec9a3123fd027d69864756be9d17b8b07c744b63ba3382d535cf178776`. The last job was 147502160476 and the artifact was 16172517856. The 137-time evaluation above gives a separate finite measurement. A complete one-ppm family remains open.
