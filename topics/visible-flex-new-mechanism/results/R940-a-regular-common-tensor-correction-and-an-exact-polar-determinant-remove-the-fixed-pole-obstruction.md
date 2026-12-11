# Compatible pole jets for the full common tensor and physical time family

The [old complete polar tensor](./R940-the-complete-fixed-polar-tensor-has-a-rigorous-three-ppm-metric-error-floor.md) has a proven error floor. Its pole curvature is fixed at an impossible value. The full-tensor search can change that jet explicitly and continue from its saved physical fields. The following formulas do this without imposing a rotational common metric.

## A regular comparison-tensor change

Let $r=1-y$, with leading physical tangent coordinate $q=Lr\,n(\alpha)$. Suppose the current comparison metric has
$$
 j(r)=Lr+j_3r^3+O(r^4),\qquad D(r)=L+O(r^3)
$$
and its additional normalized tensor is $O(r^3)$ at the pole. Its pole curvature is $\kappa_0=-6j_3/L^3$.

Choose a new shared curvature $\kappa$ and a positive decay parameter $\lambda$. Add only to the normalized angular–angular component the fixed function
$$
 A_{\rm pole}(r)
 =-\frac{(\kappa-\kappa_0)L^2}{3}\,
     r^2(1-r)^3e^{-\lambda r}.
$$
Leave the two other normalized components unchanged. The original free three-component Fourier tensor remains present. The new function vanishes through order two at the waist. At the pole its Cartesian quadratic contribution is
$$
 -\frac{\kappa-\kappa_0}{3}
       \bigl(|q|^2I-q\otimes q\bigr),
$$
which is a regular Cartesian metric jet. In particular the common tensor is still $C^2$ there. Its effective angular radius has the expansion
$$
 j\sqrt{1+A_{\rm pole}}
  =Lr+\left(j_3-\frac{(\kappa-\kappa_0)L^3}{6}\right)r^3+O(r^4),
$$
so the new pole curvature is exactly $\kappa$. This alters the common metric during the search. The resulting metric must be fixed before the required final refinement.

The current continuation chooses $\kappa=-0.2$ and $\lambda=48$. The value of $\kappa_0$ is evaluated from the saved last-span rational spline coefficient and the explicit $\pi$ factor, using the same expression as the strict pole certificate. It is not obtained by a near-pole polynomial fit.

## An exact physical determinant for every time

For negative $\kappa$ define
$$
 p(t)=\sqrt{|\kappa|}\sinh\eta(t),\qquad
 q(t)=\sqrt{|\kappa|}\cosh\eta(t).
$$
The physical pole Hessian is parametrized by
$$
 H(t)=
 \begin{pmatrix}
 p+q\cos(2\theta)&q\sin(2\theta)\\
 q\sin(2\theta)&p-q\cos(2\theta)
 \end{pmatrix}.
$$
Then $\det H=p^2-q^2=\kappa$ at every real time. The functions $\eta,\theta$ may use the same cubic time basis as the complete free physical fields. This gives the exact determinant throughout the interval, independently of the selected training clocks.

The corresponding derivative with respect to $\eta$ is obtained from $p'=q$, $q'=p$. Derivatives with respect to $\theta$ follow from the displayed trigonometric functions. The physical Cartesian Jacobian is composed with this explicit map. The code also implements the positive-curvature version with $p=\sqrt\kappa\cosh\eta$, $q=\sqrt\kappa\sinh\eta$, and the zero-curvature limit separately.

For an old indefinite physical Hessian with eigenvalues $\mu_-<0<\mu_+$, choose the positive eigenvector angle for $\theta$ and set
$$
 \eta=\tfrac12\log\frac{\mu_+}{|\mu_-|}.
$$
This retains its eigenvalue ratio and eigendirections while projecting its determinant to the new value. The interior physical coefficients and the saved common tensor coefficients are retained as the continuation input. The projection is a change of the trial surface, so all geometric and metric quantities must be recomputed.

## Actual continuation

The [script](../scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](../computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) for run 48721737757 reads the saved \`pole-cubic-1.npz\`, SHA-256 \`ec4356de7255cebd02248440468f33a022a3ca6e68440693f8aed8bcb8b29628\`. It solves the complete Cartesian fields with four cubic time controls and the common angular tensor, retaining the full three metric components and independent geometric checks.

The existing comparison-tensor anchoring penalty has been removed in this search, so the common tensor coefficients can move freely. The search still checks its positivity. The new pole parametrization fixes its determinant exactly, while the normal-tube, diameter and full metric conditions remain equations and inequalities for the actual surface. The old fixed-tensor error floor does not apply after this change. No successful whole-family metric certificate is asserted by this boundary correction alone.

## Mixed-coefficient normalization and direct physical validation

The low-level Cartesian basis multiplies its saved mixed coefficient $s$ by
$$
 -\tfrac12 L^2p_2(r)\sin(2\alpha).
$$
Since $p_2(r)=r^2/2+O(r^3)$, the actual Hessian entry is $H_{12}=s/2$. The implemented determinant-preserving map must therefore set $s=2q\sin(2\theta)$, with the corresponding factor two in its Jacobian. Initial projection from a saved physical cap likewise uses $s/2$ as the off-diagonal entry.

The initial running prototype of this continuation omitted that factor. Its output can still supply actual physical fields and metric checks, but its parameter identity does not certify the physical pole determinant. The source has been corrected at this normalization boundary. The continuation input records its coefficient convention so that an old encoded control vector can be decoded and projected once, while already corrected control vectors are reused directly.

An independent check now reads the actual $X_{yy}$ at the pole itself, at geometric directions $0,\pi/4,\pi/2$, through the complete Cartesian surface evaluator. These three values recover both diagonal entries and the true mixed Hessian entry without using the parametrization's determinant formula. The code compares these entries and their determinant with the intended values at seventeen clocks before optimization and after each completed stage. The true pole map is then controlled analytically for all intermediate times by the displayed formula. The [direct-check parameters](../computations/20261211-direct-cartesian-check-of-the-true-mixed-polar-coefficient.json) recover the original saved physical arrays for this independent test.

This normalization issue does not alter the fixed comparison metric, its exact pole curvature certificate, or the complete polar-ball area exclusion. Those proofs read the common tensor coefficients directly.

The direct Cartesian audit completed successfully in run 48722842270. Across all seventeen clocks, the largest discrepancy between the recovered physical Hessian entries and the intended entries was $2.775557561563\,10^{-16}$. The largest actual determinant discrepancy from $\kappa=-0.2$ was $3.053113317720\,10^{-16}$. The calculation used the original saved physical fields, the corrected mixed factor, and the full pole evaluator. It verifies the implemented pole normalization and projection. It supplies no complete-cap metric or reach certificate.

## Intrinsic curvature of the complete corrected comparison tensor

An independent calculation evaluates the full common tensor with the new polar correction, including every saved diagonal and mixed angular coefficient. It uses the actual metric derivatives through second order in both coordinates. The [script](../scripts/r940_compute_and_differentiate_the_actual_common_tensor_gaussian_curvature.py) and [parameters](../computations/20261211-curvature-of-the-complete-common-tensor-with-a-compatible-pole.json) for run 48725603405 reads the same saved \`pole-cubic-1.npz\` and applies the specified $\kappa=-0.2$ correction.

At 7,581 independently selected positions, covering all radial knot intervals and a full angular period, the computed Gaussian curvature ranged from $-4.92699895414$ to $3.54071217649$. The largest sampled $R^2|K|$ was $0.431683940366$ for $R=0.296$. These values are compatible with the necessary curvature bound on this finite test. They do not constitute a whole-domain enclosure or an isometric-embedding certificate.

The derivative with respect to all common-tensor coefficients is obtained from the twelve actual metric two-jet entries and their linear spline maps. A centered directional difference at step $10^{-5}$ agreed with relative discrepancy $1.55\,10^{-8}$. Smaller steps increased the discrepancy, consistent with cancellation in the polar curvature formula. The report \`comparison-gaussian.json\` has SHA-256 \`538425877762c15b730e8c3ae02aee7a4cffbdf549ee2682275a2121d3984b4f\`. No additional curvature penalty was imposed on the physical continuation on the basis of this already feasible sampled check.

