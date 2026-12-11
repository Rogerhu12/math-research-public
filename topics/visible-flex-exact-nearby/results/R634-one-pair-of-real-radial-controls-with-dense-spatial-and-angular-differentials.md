# One pair of real radial controls with dense full spatial and angular differentials

Keep the entire original two-turn metric. Arbitrarily near the original closed-angle embedding of it one can choose a single true body with positive radial continuations to both terminal slopes $.46,.59$, and the full fixed terminal round metrics, with the following properties at this choice.

1. Independent smooth radial slope changes of compact support inside the two positive layers, with zero integral on each side, have **dense simultaneous differential** in the product of all smooth marked constant-speed spatial circle variations at the two actual mouths.
2. The differential to both true turning discrepancies $\mathcal T$ **and both entire measured height functions** is dense in the product of two invariant smooth zero-mean spaces and two unrestricted invariant smooth spaces. This includes the response of both entire isometric disks to the changing incident traces. In particular the two responding pole heights can be used in place of the measured heights.
3. Consequently every finite collection of independent continuous linear observations on either indicated target is locally attainable nonlinearly, with the same base point for all collections. The choice of collection need not be made before the base point is fixed.

This strengthens [the finite tests](R634-one-physical-body-and-one-pair-of-radial-layers-for-all-finite-angular-tests.md) in the $C^2$ setting. The profiles used here have continuous curvature with dense points of nondifferentiability near the mouths. The differential density is in the Fréchet topology of smooth **angular** fields. It does not give a finite control norm for an infinite target, or a physical match, motion and reach on a closed surface.

## Genericity of the terminal curve test at either root

We check the hypotheses of [the whole-circle density theorem](R634-density-of-physical-radial-controls-on-a-whole-spatial-circle.md) without presupposing any favorable shape of the curvature function of the original rim. On the analytic speed-$w$ circles near a true turn, use $V=C'/w$ as variable. Write its vertical component as $v$ and its unit horizontal angle as $\phi$. The allowed perturbations of $v,\phi$ are independent odd $2\pi/3$-periodic functions. Indeed the unit horizontal tangent at a mirror is orthogonal to that mirror, so the change in its angle is odd, and $V$ transforms by the negative of the spatial mirror. Integrate $wV$ with center on the axis. Closure follows from the rotational symmetry of the horizontal part and oddness of the vertical part. Keep the free axial constant close to its old value. There is no vanishing horizontal speed in these data.

The finite-dimensional perturbations by $\sin(3\theta)$ times polynomials in $q=\cos(3\theta)$ in each of these two variables supply arbitrary permitted jets of order through five at up to three distinct points of the closed quotient interval. For example degree 20 suffices by Hermite interpolation in $q$. At an endpoint, the permitted odd jets are independent derivatives of the polynomial through order two, with triangular invertible change of variables since $\sin(3\theta)$ has a simple zero and $q-q_{\rm end}$ a double zero. Thus all the following assertions may be made in one finite-dimensional real parameter ball of analytic perturbations.

Use the quantities of the cited theorem,
$$
 j=|V'|,\quad \tau=E'\cdot B,\quad l=\tau/j,\quad
 \gamma=(z,y)=(1/j,l'/j),\quad R=-j(j'/j^3)'-\tau^2/j .
$$
At an interior point one may prescribe $(\gamma,\gamma_q)$ submersively. Indeed the highest terms in variations of $j^{(i)}$ and $\tau^{(i)}$ are respectively $E\cdot\delta V^{(i+1)}$ and $B\cdot\delta V^{(i+2)}/j$. The two tangent directions to the sphere are free. In particular $z,z_\theta$ use the first two jets along $E$, and $y,y_\theta$ have independent leading third and fourth jets along $B$. Also $(\gamma,R)$ is submersive: $R$ has the additional term $-j''/j^2$ using the third jet along $E$, independent of the third jet along $B$ for $y$. At a mirror the vectors $E,B$ span the mirror plane perpendicular to $V$. Independent variation of the first, third and fifth odd jets gives the same submersion for $(\gamma,\gamma_q)$, since the $q$ derivative there is the angular second derivative divided by $q''$. The leading jets for $z,z_q$ are along $E$ of orders one and three, those for $y,y_q$ along $B$ of orders three and five. All these rank statements hold at every parameter in a small ball.

Here are the exceptional incidence sets, with point variables ordered and distinct whenever more than one is used.

| excluded event | independent scalar conditions | dimension of point variables at most |
|---|---:|---:|
| $\gamma_q=0$ | 2 | 1 |
| double point involving an endpoint | 2 | 1 |
| triple point | 4 | 3 |
| interior double point with parallel nonzero tangents | 3 | 2 |
| interior double point with equal $R$ | 3 | 2 |

The preceding independent jet variations give the displayed codimensions. In the nonzero tangent case use their determinant as the third equation. The projection of each incidence set to the parameter ball is Lebesgue null: cover the smooth incidence manifold by countably many relatively compact coordinate patches, each projecting by a locally Lipschitz map from smaller dimension. This also handles points arbitrarily close to each other by countable exhaustion of the distinct-point configurations. For an immersion of the compact interval double points stay away from the diagonal, and transversality then gives finitely many. All desired conditions are open in a sufficiently high finite smooth topology by compactness and the implicit function theorem. Thus they can be obtained by arbitrarily small analytic perturbations at either root.

## One choice for both ends

First use [simultaneous binormal inversion](R634-simultaneous-binormal-inverses-at-both-genuine-incoming-curves.md) to select a nearby true body with both inverses at the zero-length mouths. Keep the resulting open conditions. Perturb at the southern turn as above and propagate to the northern turn by [two-way stability](R634-two-way-analytic-stability-from-either-physical-turn.md). Then perform the northern perturbation sufficiently small and propagate back, retaining the southern open conditions. This uses the original full two-turn metric and two successive changes of the body, not independently specified terminal Cauchy data. Analytic perturbations used at each step tend to zero on a common smaller strip at that step. The entire final body remains arbitrarily close in any specified finite smooth norm.

Apply the real profiles of [the bracket reduction](R634-recovering-an-entire-family-of-radial-variations-from-one-physical-profile.md) on the two ends of this body. Their terminal circles approach the selected ones in every fixed angular norm, and all strict height, ellipticity, immersion and crossing tests persist for sufficiently short **fixed** positive widths. This includes binormal invertibility since its proof only requires the smooth angular norms of the edge and the terminal radius. The two target metric disks are therefore fixed once, before the control variations. The [whole-circle theorem](R634-density-of-physical-radial-controls-on-a-whole-spatial-circle.md) now gives assertion 1 on each side. Holding the body fixed and varying only the two layers makes the two response maps a direct product.

## The actual remaining angular equation

At either end the discrepancy is the derivative of the incident projected bearing minus the derivative of the responding projected bearing. On the strictly positive branch its vanishing is precisely conormal equality, since for the common $v$ the derivative in $A$ of
$$
          \frac{m+A v'/(1-v^2)}{\sqrt{1-v^2-A^2}}
$$
is $(v'+mA)/(1-v^2-A^2)^{3/2}$, strictly positive between the two conormal values by positivity at both endpoints. After horizontal registration this gives the same space curve and frame. Their angular derivatives and $Q>0$ then give the second jets by the Gauss equation for the common continuous curvature.

In fact the free boundary chart gives more than a binormal variation. Prescribe a small arbitrary invariant change of height at a mouth, solve its Dirichlet problem, and let $\lambda_f$ be the new bearing speed of that disk. Independently prescribe any nearby invariant mean-zero discrepancy $T_*$. Set the new incident bearing speed to $\lambda_f+T_*$ and use the prescribed height to set $p\cdot V$. The speed has mean one, and integration of the bearing and then of $wV$ closes exactly by dihedral symmetry. This is a smooth local inverse for the pair of entire functions on the space of free marked curves. Consequently the dense space in assertion 1 maps densely into the product of the two full function spaces at each end. The actual endpoint changes furnished by this density are first variations only.

For a smooth zero-mean invariant output and a pole height change one can more restrictively solve the simultaneous binormal inverse. The solution is smooth since its second-order leading coefficient is strictly positive and the other terms gain one derivative relative to it. This gives smooth constant-speed velocities achieving the outputs at the free differential level. Approximate those velocities in all smooth angular norms by assertion 1. The joint differential of the discrepancy and pole functional is continuous on these spaces by elliptic estimates, giving assertion 2. Finally a dense linear subspace maps onto every finite-dimensional continuous quotient. Select a finite set of actual radial controls giving an invertible matrix on the given observations. The real profile equations and elliptic problems are smooth in the finite control parameters, so the finite-dimensional inverse theorem proves assertion 3. For assertion 1 the corresponding nonlinear measurements may be taken as continuous linear functionals of the ambient edge differences restricting to the prescribed independent observations on the tangent space.

There is a loss in this result. For example on a sufficiently short terminal control interval, the response to bounded $C^1$ slope changes is bounded on a common angular strip, by the proof of the bracket reduction applied to the forced linear equations. Its image is relatively compact in every finite angular norm, and likewise after the full disk differential by Schauder estimates. Consequently density cannot by itself give a bounded right inverse onto an infinite-dimensional finite-order Hölder or Sobolev target for this choice of control norm. No claim that the finite corrections to zero remain in a bounded control set is made.
