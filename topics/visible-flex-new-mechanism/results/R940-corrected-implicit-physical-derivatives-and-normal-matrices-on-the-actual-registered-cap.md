# Actual implicit derivatives must be combined before accumulating their normal matrix

**Proved identities with separate numerical evidence.** The two global targets are the area parameter $A$ and the normalized total mean curvature $S$. The same calculation applies to horizontal support functions and Cartesian physical controls.

## Differential and its kernel

Fix a clock. Let $v$ be the proposed physical coefficients and let the actual coefficients be $h=v+B\lambda$. The matrix $B$ has two fixed columns, and the two physical integrals satisfy
\[
 I(h)=(A,S)^T,\qquad J=DI(h),\qquad M=JB.
\]
Assume $M$ is invertible at the chosen branch. The implicit function theorem gives
\[
 dh=(1-BM^{-1}J)\,dv+BM^{-1}(dA,dS)^T.
\]
For a residual vector $f(A,b,h,z)$, with $b$ the common profile and $z$ the scalar controls, put $L=f_hB$. In local variables ordered as $(A,b,S,v,z)$ the complete derivative is
\[
 \mathcal D=
 [f_A+(LM^{-1})_1,\ f_b,\ (LM^{-1})_2,\
 f_h-LM^{-1}J,\ f_z].
\]
The two column subscripts indicate the two columns of the product. All derivatives of the regularized material chart are included in the partial derivatives of $f$.

In particular $(1-BM^{-1}J)B=0$. For any independent basis function in time multiplying the physical controls there are two exact infinitesimal null directions. The analogous finite transformation replaces $v$ by $v+B\eta$ and $\lambda$ by $\lambda-\eta$. It preserves the same branch and every actual position, integral, residual and focal quantity.

## Stable local-to-global assembly

Let $E$ be the linearized map from global unknowns to $(A,b,S,v,z)$ at the current clock. For Cartesian polar data this includes the actual nonlinear mixed-jet derivative. For any increment $u$,
\[
 u^TE^T(\mathcal D^T\mathcal D)Eu
   =\|\mathcal D Eu\|^2.
\]
The right side is nonnegative. The identity follows from the chain rule and applies separately at each clock. The gradient of half the squared cost is $E^T\mathcal D^Tf$.

Write $C$ for the columns $A,S,v$ of $\mathcal D$, and $U$ for its remaining columns. The matrix $U$ stays sparse. Accumulating $C_i^TC_i$, $C_i^TU_i$ and $C_i^Tf_i$ on disjoint row blocks, together with the sparse products $U^TU,U^Tf$, gives exactly the displayed normal matrix and gradient up to the fixed column permutation. This calculation cancels the correction inside each physical derivative before squaring. There is no subtraction of large, separately accumulated quadratic products on a null direction.

Independently, when a cubic control implementation stores only lower off-diagonal blocks of a symmetric matrix, its exact reconstruction is $L+L^T-\operatorname{diag}(L)$ for the stored lower triangle $L$. Averaging an incomplete upper triangle with its transpose halves those off-diagonal entries and changes the model.

## Time refinement of the same physical input

The old horizontal raw controls are linear in time, and the old scalar controls are quadratic. Both lie in the spaces of interpolating cubic splines with four physical and five scalar abscissas and the not-a-knot boundary conditions. Interpolation of the old functions at the new abscissas therefore preserves the functions by uniqueness. For subsequent cubic refinements this remains true if all effective old breakpoints are retained as effective new breakpoints. For a not-a-knot grid these are the interior knots other than the first and last interior knots. A cubic having no third-derivative jump at an inserted knot satisfies the new requirements there automatically.

The common coefficients and both targets are left untouched. Hence the same $\lambda(t)$ solves the same two equations on every clock of the retained branch, before new steps. This statement proves inclusion of the old physical input. It makes no assertion of global solvability or uniqueness of a branch away from the input.

## Numerical evidence on one actual input

The [saved stable cap](../notes/R940-the-first-accepted-curl-cap-and-its-complete-material-registration.md) is the same in both audits. The first run 48743057506 uses expanded quadratic terms. Its second-derivative matrices here are Gauss–Newton normal matrices, without the residual Hessian. The second run 48744501636 accumulates corrected physical rows. The numbers are the smallest eigenvalues after the same diagonal scaling, separately at each clock.

| Time | Expanded products | Corrected rows |
| --- | --- | --- |
| 0 | −0.00019561224402463086 | −7.476e−17 |
| 1/2 | −0.00005339930761960552 | −3.226e−15 |
| 1 | −0.0006796278528618016 | −1.847e−15 |

The largest absolute computed quadratic form on the four normalized gauge directions falls from $2.853\cdot10^{-6}$ to below $1.31\cdot10^{-23}$. The relative difference of the independently assembled gradients is below $4.93\cdot10^{-16}$. The full implicit directional derivatives at step $8\cdot10^{-9}$ agree with centered differences to relative error below $3.0\cdot10^{-9}$, and their integrated three-component Gram part to below $1.21\cdot10^{-9}$.

The prior single-step discrepancy in the cost derivative is consistent with nonlinear truncation at a larger step. The corrected accumulation resolves a distinct loss of numerical positive semidefiniteness. It does not reduce a physical strain by itself.

## Independent material chart of this input

The first audit also independently integrates the waist clock and the physical pole cutoff of width 0.09 with 16 and 32 subdivisions per physical spline interval. It uses a separate backward integral in the pole region. With the finer quadrature one obtains

| Time | Complete relative spectrum | Minimum signed Jacobian |
| --- | --- | --- |
| 0 | 0.44642073051978215 | 0.8639325384845454 |
| 1/2 | 0.4598755895106701 | 0.8701112180493186 |
| 1 | 0.47396701644274014 | 0.8752303105128225 |

The three observed maxima occur at $u=0.5123125$, $a=0$. The sampled signed-curl primitives differ across levels by less than $6.06\cdot10^{-7}$ and the angle primitives by less than $2.81\cdot10^{-8}$. This quadrature comparison does not enclose either the continuum error or all times. The chart is far outside the target strain.

The physical charts and finite-difference checks are reproducible with the [first audit source](https://github.com/Rogerhu12/math-research-public/blob/e011a09b737fb04144107ece8076473fb92b0419/topics/visible-flex-new-mechanism/scripts/r940_audit_the_full_implicit_cap_jacobian_and_its_independent_registered_metric.py) and [first parameters](https://github.com/Rogerhu12/math-research-public/blob/e011a09b737fb04144107ece8076473fb92b0419/topics/visible-flex-new-mechanism/computations/20261211-full-implicit-derivative-and-independent-registered-cap.json). The [corrected source](https://github.com/Rogerhu12/math-research-public/blob/5f84bff4f6dadf2375a8b33235e66b18f19845e9/topics/visible-flex-new-mechanism/scripts/r940_audit_the_full_implicit_cap_jacobian_and_its_independent_registered_metric.py) and [second parameters](https://github.com/Rogerhu12/math-research-public/blob/5f84bff4f6dadf2375a8b33235e66b18f19845e9/topics/visible-flex-new-mechanism/computations/20261211-full-implicit-derivative-and-independent-registered-cap.json) reuse the same actual input.

| Output | SHA-256 |
| --- | --- |
| First archive 16499861747 | c0f6b02ac91209c2d89ee139ebf3d04512751436493328f65f1bebfeda332445 |
| Physical chart 0 | 0249614749961ecbd9d80a4063016c5022314ee3b6785e4e8b34a6e2f958fabc |
| Physical chart 1 | 630e0db865e852f52f495dc7bb75f9ce72069b31a6417fe4ecda49f0b4ade42f |
| Physical chart 2 | 40e7de3c3ac0ae7ba95d85cf3634fa834d701ad513e862de77e3c1a8e64cfde1 |
| Second archive 16500167690 | ad0c2c9048c6714223f3fdfc2dd3c5e97e2775b5c822ab85d91e8323d736f821 |
