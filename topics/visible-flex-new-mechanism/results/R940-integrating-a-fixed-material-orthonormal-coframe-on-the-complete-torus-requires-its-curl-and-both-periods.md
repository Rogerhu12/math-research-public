# Reconstructing a closed torus from a prescribed material metric and three coordinate one-forms

Fix both marked periods of the material torus \(\mathbb R^2/\mathbb Z^2\). For the current physical example take the interval \(0\le h\le47/80\) selected in the [comparison of every saved interval](../notes/2026-12-08-measure-all-ordered-time-windows-of-the-physical-torus-before-selecting-one-fixed-final-metric.md). At every material label \(x\), form a single positive matrix \(H(x)\) from the original 48 physical Gram matrices at \(h=j/80\), \(0\le j\le47\). The implementation uses the same finite-temperature hyperbolic center and the balanced scalar at every label. Once \(H\) has been chosen, all spatial and temporal evaluations of the proposed family use this one choice, including the independent validation grids.

## Integrability on the torus

Write \(H=EE^T\), where \(E\) is its positive-diagonal Cholesky factor. A pair of row vectors \(A\in{\mathbb R}^{2\times3}\) realizes the metric exactly when \(A=EU\) for a matrix \(U\) with \(UU^T=I_2\). The columns of \(A\) are three coordinate one-forms. For continuously differentiable \(A\), periodic \(C^2\) coordinates \(Y:\mathbb T^2\to{\mathbb R}^3\) with \(dY=A\) exist precisely if
\[
 \partial_1 A_{2j}=\partial_2 A_{1j},\qquad
 \int_{\gamma_1} A_{\cdot j}=0,\qquad
 \int_{\gamma_2} A_{\cdot j}=0,\qquad j=1,2,3.
\]
Indeed on the universal cover the closed form has a primitive. Its two changes under deck translations are the two displayed periods. When they vanish the primitive descends, uniquely up to a constant world vector. Positivity of \(H\) gives an immersion. Injectivity, normal reach and the two endpoint displacements require additional conditions. For a closed form each fundamental period equals the corresponding component of the coordinate-space mean. For a general nonclosed trial form the two means are its harmonic part in the flat coordinate Hodge decomposition.

For a current physical tangent matrix \(T\), take \(U\) to be the row polar factor of \(E^{-1}T\), which minimizes its Frobenius distance among row-orthonormal matrices. Write \(D=EU-T\). On a periodic odd grid the flat Fourier projection of \(D\) into gradients keeps the mode parallel to \(k\) at every nonzero wavevector \(k\), and discards its constant mode. Thus the three components of the constant and perpendicular factors, in both coordinate directions, are available independently and the Fourier energies sum. If an actual periodic displacement gives \(dY=EU+R\), then
\[
 \lVert E^{-1}(dY\,dY^T-H)E^{-T}\rVert_{\rm op}
 \le 2\eta+\eta^2,\qquad \eta=\lVert E^{-1}R\rVert_{\rm op}.
\]
This follows by multiplying out \((U+E^{-1}R)(U+E^{-1}R)^T-I_2\). Applying it to sampled derivatives gives a sampled bound only. Successively changing the tensor with the mesh would change this problem.

## Physical corrections with measured curvature constraints

The native calculation uses additive periodic world displacements on the original complete surface. Each spatial basis function has exact first and second trigonometric derivatives. A cubic time spline interpolates its three world coefficients. All candidates preserve the two marked positions by homogeneous linear constraints at every time-control knot. Since these constraints use the same two spatial basis rows, cubic interpolation preserves them at intermediate times as well. The numeric linear-solve residual is reported.

At an active site let \(v\) be a unit principal direction in parameter coordinates, \(n\) its normal, and \(T_v\) the world unit tangent. For any proposed displacement \(Z\) the derivative of the corresponding principal Rayleigh quotient is
\[
 n\cdot(Z_{vv}-\Gamma^p_{vv}Z_p)-2\kappa\,T_v\cdot Z_v.
\]
The derivative of the normal supplies the Christoffel term. Guarded directions zero selected such rows at the time knots. Repeated principal curvatures can activate a full eigenspace. Acceptance separately evaluates both true principal curvatures, three rolling comparisons and the diameters on the updated six derivatives. The fixed-frame weighted normal equations include a positive Fourier regularizer, with descent work checked against the projected residual and kernel error. A physical line search compares the entire frozen relative spectrum and the actual finite geometry; a separate time/space grid tests accepted candidates.

[Periodic projection and curvature rows](../scripts/r940_project_a_periodic_torus_coframe_to_three_single_valued_coordinates_with_two_periods_and_true_second_jets.py) · [Actual cropped physical family and reconstruction](../scripts/r940_continue_the_cropped_thick_torus_in_actual_periodic_world_coordinates_toward_one_frozen_integrable_orthonormal_coframe.py)

The unique native run 48033941619 uses trigger \`a39ce3581fec60aca518886ba3517e683a32ab71\`. Its returned scientific metrics will be recorded here separately from the existence criterion.

## Four accepted physical updates

Native run 48033941619/job 147366150124 accepted four updates with 96 real spatial Fourier modes in each of three world components and 17 common cubic-spline knots. On a shifted 121 by 51 grid at 97 independent times, all four updates and their parent were compared with the same 48-phase frozen material tensor. The maximum absolute logarithmic error fell from 0.16502075 to 0.15994229, the ordinary relative Gram peak from 0.15212389 to 0.14780703, and the logarithmic RMS from 0.06635942 to 0.06470306. The largest ordinary/logarithmic errors need not select the same eigenvalue. Fitting a new unrestricted center on 33 terminal-field slices still produced a numerical any-center logarithmic lower bound of 0.14867511.

The material witness retained its half-chord increase 2.87947325. The denser 65-phase physical test gave an initial sampled diameter of 9.48819821, terminal diameter of 12.06384059, minimum focal radius 0.94874402, and opposite rolling radii 0.94893795 and 0.94891910. The focal surplus relative to a tenth of the denser initial diameter is **−0.0000758032**, although it was +0.0000052704 on the acceptance grid. The four-step shape therefore fails the sampled working geometry on the independent grid. Its period and log-area spans, in the two harmonic moduli and the log mean area respectively, moved from (0.00004610, 0.00001599, 0.00004424) to (0.00098317, 0.00002708, 0.00065805).

The five actual initial coframe projections have exact-gradient Fourier energies between 0.81057 and 2.06543, coexact energies between 0.17968 and 0.76205, and squared norms of the two harmonic rows between 0.0002696 and 0.0034490. Projecting once in flat coordinate norm gives relative Gram error 0.32397–0.45480 at these five stages. Rotation of the pointwise target frames therefore remains a genuine degree of freedom in choosing integrable forms. Sampled tangent-duality errors in the last four guarded and unrestricted direction checks were below (1.2\times10^{-16}). The complete four-step correction and the true 48-phase six derivatives are artifact 16155417972 (20,613,535 bytes, SHA-256 `cff0364186b4e93d7521b12402375ba582fdc5659c55f3a5d12b05350cc534dd`). The [rational geometric reference](../results/R940-an-exact-cropped-periodic-biquintic-torus-has-two-certified-terminal-displacements-and-a-fixed-material-metric-obstruction.md) is a separate object built from the pre-update parent.
