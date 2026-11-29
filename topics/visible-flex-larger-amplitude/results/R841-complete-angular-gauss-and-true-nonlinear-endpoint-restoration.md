# R841. Complete angular Gauss equations and genuine finite endpoint restoration

This result concerns the actual R828 inverse system used by Run76 and the complete source prepared for Run79. It proves an exact angular sampling statement and gives the precise algebra of the three endpoint constraints. It does not assert existence of a solution of the full Gauss, Codazzi, two-position and thickness problem in the chosen finite space. The actual Run76 observations remain those in [its complete terminal account](../notes/2026-11-29-run76-full-conformal-shell-terminal-conclusions.md).

## The real angular residual and the earlier sampling ambiguity

At each source radial coordinate the inverse model has
\[
 A=a_0+\sum_{n=1}^N a_n\cos(n\phi),\qquad
 B=m+\sum_{n=1}^N b_n\cos(n\phi),\qquad
 Y=\sum_{n=1}^N y_n\sin(n\phi).
\]
The Gauss residual actually evaluated by the source is
\[
 G=AB-Y^2+\eta',\qquad
 G_\phi=-\left(\sum n a_n\sin n\phi\right)B
       -A\left(\sum n b_n\sin n\phi\right)
       -2Y\sum n y_n\cos n\phi .
\]
Thus \(G\) is a real even trigonometric polynomial of degree at most \(2N\), including its actual constant coefficient.

Run76 selected its configured angular_train angles and a subset of the actual radial integration nodes. At its last fitting level \(N=44\) and angular_train is 40. Even observing both \(G\) and \(G_\phi\) there is not a complete angular determination: the ambient even-polynomial space has dimension 89 and these are at most 80 linear equations. Explicitly, for the actual \(\phi_j=2\pi(j+.29)/40\),
\[
                   P(\phi)=\prod_{j=0}^{39}(\cos\phi-\cos\phi_j)^2
\]
is nonzero, even, of degree 80, and has both value and derivative zero at every sample. The cosine values are distinct, since \(j+k+.58\) is not a multiple of 40. Any maximum of those same sampled values or derivatives also vanishes on this example.

This is a sampling statement about the ambient angular function space. It does not prove that this polynomial is reachable by the actual coupled mean/radial IVP, implicit windows and clamped coefficients. Nor does it identify aliasing as the cause of a returned Run76 error. The independently returned nonzero Gauss, Codazzi, Cartesian Gram and curvature observations remain actual failures on their own inputs.

## Complete angular representation at every actual radial node

Set \(M=4N+1\) and \(\phi_j=2\pi(j+\sigma)/M\), for any fixed real shift. If
\[
             G(\phi)=\sum_{k=-2N}^{2N}c_k e^{ik\phi},
\]
then its exact coefficients are
\[
             c_k=M^{-1}\sum_{j=0}^{M-1}G(\phi_j)e^{-ik\phi_j}.
\]
Indeed the difference of two allowed indices has absolute value at most \(4N<M\). The geometric sum of \(e^{i(l-k)\phi_j}\) is zero unless \(k=l\), when it is \(M\). Substitution proves the formula, exact interpolation, and equivalence between vanishing at all these nodes and vanishing at every angle.

Conjugate symmetry and the triangle inequality give the exact-real bounds
\[
 \sup_\phi|G(\phi)|\le |c_0|+2\sum_{k=1}^{2N}|c_k|,\qquad
 \sup_\phi|G_\phi(\phi)|\le2\sum_{k=1}^{2N}k|c_k|.
\]
A standard DFT on shifted samples changes each coefficient by a known unit complex phase and leaves these magnitudes unchanged. The reporting source uses the unshifted grid for its coefficient sum.

Run79 inserts all \(4N+1\) angle values at **every actual source radial node** into the original solve. It also retains the derivative residual, sampled maxima, curvature, real endpoint values and physical quantities. This changes the equations being fitted rather than adding a preliminary test or reducing any final budget.

The argument above is exact algebra. Its reported FFT coefficient sum is floating evaluation, without an outward roundoff enclosure. No estimate between radial nodes or enclosure of the numerically integrated IVP follows from it. This is explicitly recorded in angular_bound_scope. In particular a small coefficient sum is not on its own a continuous Gauss or physical metric certificate.

## Three actual nonlinear constraints and the conditional tangent projection

For a single finite construction target let \(z\) be the actual coefficient vector and define
\[
 C(z)=\bigl(\rho_{\rm end}(z)-1,\;
              \theta_{\rm even}(z),\;
              \theta_{\rm odd}(z)-\theta_{\rm goal}\bigr).
\]
The density endpoint and both potential integrals come from that same full inverse field. Their values are not replaced in a report by their requested targets. These three scalars do not by themselves close either full spatial ray position or the complete world endpoint frame; those, Gauss and Codazzi remain independent original equations.

On a parameter neighborhood where the actual radial field, two implicit windows and their derivatives exist, write \(C_z\) for the derivative. Let \(D_c\) be the five original final control directions with their real scale factors, and \(D\) any batch of search directions. Put
\[
 C_c=C_zD_c\in\mathbb R^{3\times5},\quad C_D=C_zD,\quad
 \widehat D=D-D_cC_c^+C_D.
\]
Then identically
\[
 C_z\widehat D=(I-C_cC_c^+)C_D,\qquad
 V_z\widehat D=V_zD-(V_zD_c)C_c^+C_D                         \tag{1}
\]
for every residual vector \(V\). Only when \(C_c\) has row rank three is the first right side automatically zero. The second equality requires changing the residual Jacobian as well as the proposed coefficient directions; the source does both.

When the control matrix loses rank, its pseudoinverse does not guarantee a full constraint tangent direction. The implementation retains a relative singular cutoff \(10^{-12}\) and reports each iteration's three singular values, retained rank and maximum entry of the actual remainder \(C_D-C_cC_c^+C_D\). Numeric thresholded rank is not a symbolic or uniform inverse bound. Formula (1) explains exactly what must be paid in a rank-deficient case.

At a genuine rank-three point, choose any nonsingular three-column minor and fix the other two controls. The local equation can be solved for those three variables by the inverse linear map and the usual contraction formulation, for sufficiently small changes of the remaining parameters. Its neighborhood depends on that actual minor and the actual field derivatives. This provides no root over an arbitrary large target interval.

In particular a signed density pulse can have a quadratic leading fee, so its derivative at the zero pulse vanishes even though a finite pulse changes the endpoint. The source's signed square-root pulse guess uses the actual fee only as an initial guess. It is not an inverse theorem at zero. The subsequent full field, reported rank and true residual determine what was attained.

## Every finite trial must restore the original nonlinear equations

A tangent projection alone leaves a generally nonzero second-order constraint error after a finite step. Run79 therefore solves the **same three equations** through the five original controls after every proposed fitting trial and every physical-feedback candidate. It recomputes the actual constraint vector before comparing the candidate's scientific objective. The target maximum component is \(2\cdot10^{-10}\); the original level-dependent finite evaluation budgets are retained.

A restoration that fails is recorded as a failure of that actual trial or stage. It is not turned into a zero vector or accepted by changing the goal. The numerical least-squares attempt is allowed to fail; a bounded number of evaluations is not an existence proof. Returned facts include the genuine starting and ending vectors, number of evaluations and success status. Arithmetic, value or linear-algebra failures of the underlying inverse remain failures, and a final accepted candidate must still meet the true test from the original field.

The predictor reference is taken only after restoration of the parent. Physical feedback then evaluates that same candidate's Cartesian metric, world tilt, curvature, normal chord and two ray positions. It restores the constraints before this comparison as well, so that stage cannot silently discard the three equations just attained. The last two/three/four/five fitting iterations at the respective levels include all coefficient columns. All original iteration counts and independent final physical measurements are preserved.

The selected finite derivative at a tie of a sampled maximum is an optimizer choice, not a smoothness proof for the global objective. Acceptance uses the recomputed finite objective. The Picard last update remains an integration error indicator rather than being asserted as a new continuous geometric equation.

## Fixed material, exact source scope, and remaining debt

A radial target metric can be selected during construction of one finite field. Once that field is selected, its metric, material coefficients, second form and every other construction choice are frozen over all physical phases and all independent evaluations. Finer quadrature and angle evaluation approximate that same field; they do not fit separate phase metrics. The final Cartesian initial metric is still the actual physical reference.

The conversion from bounds relative to a design metric to bounds relative to its true initial metric still requires both comparisons on that same field. Nothing here establishes \(10^{-6}\), evades the finite exact-rigidity conclusions R817/R823, or proves closed embedding or thickness. The complete task retains three original families, three coarse starts per family and their full winner refinements: 18 stages in total. Every selected final field has the three original independent evaluations, all 69 phases and seven complete meshes. The original whole R780 input remains bound by its length and full SHA256.

The new scientific system conformal_inverse_spectral_system.py has 15915 bytes, Git e809384c995c501a47da742c544df9987d9dc17e and SHA256 11bb743bf24fa4efc559c298e3ae0ec08991a5a166ec298bd0da1f9c96202df5. The full phase driver and complete parameter file are the other two scientific replacements. The delivery manifest binds all retained original scientific sources, actual observer and workflow. Its earlier detached 15357-byte system was never an executed Run79 input. No numerical scientific calculation for this result was performed locally.

The results here remove an angular sampling ambiguity and give the real conditional constraint projection plus finite restoration. Continuous Gauss/Codazzi, both true spatial positions, actual initial metric accuracy, global closed embedding and reach, and convergence on that same input remain obligations of one final field.
