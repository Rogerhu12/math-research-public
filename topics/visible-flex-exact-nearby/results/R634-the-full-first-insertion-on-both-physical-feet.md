# A single charge below 822 for the complete first insertion from order 24576

In the [twelve-group comparison](R634-twelve-angular-groups-with-both-true-polar-reactions.md), replace the joint 1700 charge by **822**. This applies to every angular mask of the first nine ordinary groups, and even to the unrestricted joint first-insertion operator on all positive magnitudes from 24576, at the original R607 lock. It is a raw operator bound after the directional scalar mean is put into the diagonal. The ordered rectangles and endpoint terms outside this particular insertion keep their own prices.

## Retain both spatial signs on each foot

Use the flat angular coordinate $x$ of period $2\pi$, $s=f(\tau,x)$, $u_\sigma=x+3\sigma s$, $d s\,d x=\ell\,d\tau\,d x$. On a material slice put $J_\sigma=\partial_xu_\sigma$. The [actual choice of labels](../notes/2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md) gives $.754<J_\sigma<1.246$. Moreover $J_++J_-=2$ pointwise. Therefore the two factors needed for the same and the opposite foot respectively obey
$$
 \sup J_\sigma^{-1}<1.327,\qquad
 \sup (J_+J_-)^{-1/2}\le (1-.246^2)^{-1/2}<1.032.
$$
For example, change each of the two $L^2$ reads to its own label measure by inserting a square root of its own $J_\sigma$. Only their product divides the common multiplier. This retains the sign pairing in the calculation; replacing both Jacobians separately by their minimum would cost more.

The normalized real temporal height is the real part of $e^{i\theta_j}a_j(s)e^{3ijs}$, with $a_j$ the exact outgoing amplitude. Both endpoint lines have this form: $\sin N_j L+\cos N_j P$ is one such real part, since its combined complex coefficient has modulus one. See the [mixed Robin identity](../notes/2026-12-10-e68bc6c3-R634-both-mixed-robin-root-means-on-the-retained-list.md). Multiplying by $\sqrt2\cos(jx)$ gives exactly the half-sum of two reads
$$
 F_{\sigma,j}=\sqrt2\Re\!\left(e^{iju_\sigma}
 (e^{i\theta_j} a_j(s))^{[\sigma]}\right)
$$
where the bracket is identity for plus, conjugation for minus. Replace $a_j$ by one to define $F^0$. All these columns act by complex linear extension on the input. In its own circle each $F^0$ is an isometry: the two spatial signs at a given order share one coefficient, and distinct magnitudes give orthogonal columns. A constant-in-$u_\sigma$ diagonal amplitude change thus costs its maximum modulus, not twice that value. The same observation applies to derivative diagonals followed by multiplication by level indicators. This includes all sum-frequency and difference-frequency terms.

The mixed raw insertion for orders $m,j$ uses $-2\sqrt{mj}$ times the product of the two normalized reference heights with the potential. Restoring the two factors $\sqrt{2/W_m},\sqrt{2/W_j}$ gives $-2/3$ times the reads with outside diagonals $\sqrt{6j/W_j}\le1$. The half-sums above give four terms each with factor $1/6$ in absolute value. We allow the same extra $1.000003$ as the [nine-set estimate](R634-nine-angular-sets-from-the-correlated-physical-wave.md). Row phases, translations and reflection do not change the norms.

## On the two collars and in their complement

Set $L_0=24576$. For every material slice the earlier beta estimate gives
$$
 \|F_\sigma\|_{\ell^2\to L^2(du_\sigma/(2\pi))}
 \le (1+5/[36(1+3L_0/4.59)])(1+.791509/(6\sqrt2))<1.094 .
$$
Indeed integrate the derivative from the midpoint in the weighted optical variable on the range of the leaf. The two end integrals have disjoint output supports, and the derivative estimate applies to the two conjugate signs as just noted.

A sharper difference bound holds outside the two material collars of depth $.0008$. In either direction $s_e$ is at least $.73697$ times the corresponding inward action. Thus on every such leaf, using [the true lower bounds of the two core slopes](R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md),
$$
 \min(s,S-s)>.73697(2/3)\sqrt{2.1964}\,(.0008)^{3/2}>.00001647 .
$$
Here $S=\pi/\Omega$. In the [common gamma representation](R634-the-actual-finite-clock-on-both-angular-root-profiles.md) write $y=r/(2\kappa)$ and $A=\sinh(2y)/(2y), B=(\sinh y/y)^2$. Differentiating in $v=\cot(\Omega s)$, the pointwise power derivative costs at most $\nu By/A^{1+\nu}\le\nu y$, since $B/A=\tanh(y)/y\le1$. With $M>.99969$ this gives
$$
 |\partial_v a_j|\le 5/(72M\kappa),\qquad \kappa=3j/\Omega.
$$
This comparison works also for negative $v$. At $v=0$ the beta integrand is real and between one and $1+\nu(1-t)$, so the amplitude differs from one by less than $.000009$. Integrate the derivative diagonal from zero to the actual argument, using the level indicator after each diagonal. If the leaf lies on one side of the midpoint, the total length needed is at most $1/(\Omega\cdot.00001647)$. If the leaf meets the midpoint, each of its two inward distances is at least $(S/2)(.73697/1.21687)>.20$ throughout, by the two action bounds on a single leaf. Then even the sum of the two lengths is below the previous limit. Hence
$$
 \|F_\sigma-F^0_\sigma\|\ < .000009+
 \frac{5}{216(.99969)L_0(.00001647)}<.058
$$
on the noncollar region. All integrations are of actual frequency multipliers; no angular sampling or freezing of a variable composition has been used.

## Integrate the equal-foot plane pair exactly before using positive majorants

For each equal-foot plane term use $d x\,ds=du_\sigma\,ds$ on the full cylinder. The angular multiplier is the complete one-leg ray integral $U_\sigma(u_\sigma)$ of the true potential after the original cosecant subtraction. The two legs are related by reflection. In the [original convention](../notes/2026-12-08-e68bc6c3-R617-signed-first-direction.md) $q=-U_-/2$, and the [true directional comparison](../notes/2026-12-09-e68bc6c3-R617-complete-true-directional-gauge.md) gives
$$
 \|U_\sigma\|_\infty \le 2(3\pi\cdot .706+3\cdot4.270832156)<40.
$$
This step uses both signs on the same foot, so it does not discard a high angular Hankel component. It applies only to the whole equal-foot plane term. We price all that remains on the material slices.

Write $A=\int\|\ell U\|_\infty d\tau<1718$. The portion $A_c$ in the two collars is less than 54. Indeed the [regular core powers](../notes/2026-12-08-e68bc6c3-R617-real-potential-mass.md) give $7.129497+21.209019+23.448799+.728640$; the [complete additional physical terms](../notes/2026-12-10-e68bc6c3-R634-correlated-full-material-wave-mass.md) cost less than $.562867+.000012005$, even over the whole interval. These bounds concern the original material supports and the same density.

In the common factor $1/3$ the noncollar cost per unit mass is
$$
 v=1.032+(1.032+1.327)(2\cdot .058+.058^2).
$$
This keeps the opposite-foot plane product and both changes in all products. On the collars leave the original two products intact and subtract just the equal-foot plane pair already integrated above. This costs
$$
 w=(1.032+1.327)1.094^2+1.327 .
$$
Since $w>v$, the new entire charge, including the subtracted scalar mean, is less than
$$
 \frac{1.000003}{3}\left[40+v(1718-54)+54w\right]+4.46<822 .
$$
The bounded multiplier calculation first applies to finite sums and then by density to arbitrary masks. The three free/control slots and both positive responses are still accounted for in their own rows. In particular the new price replaces the joint first insertion once; it is not also a reduction of a separate ordered rectangle.
