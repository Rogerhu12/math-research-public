# A smooth positive tensor with a relative bound on the optimal logarithmic metric error

Let \(H_1,\ldots,H_m\) be positive definite bilinear forms on a two-dimensional material tangent space. For another positive form \(G\), put
\[
 T(G)=\max_{i,j}|\log\lambda_j(G^{-1}H_i)|,\qquad T_*=\inf_{G>0}T(G),\qquad
 \chi(s)=\cosh s-1.
\]
The [four-time frame criterion](R940-four-times-and-two-balanced-frames-eliminate-the-full-static-material-tensor-on-a-moving-surface.md) gives sharp lower bounds without guessing \(G\). The following construction supplies a positive comparison tensor as well as differentiable physical loads. It works across repeated eigenvalues.

For integer \(p\ge2\) and constant \(\delta\ge0\), define
\[
 A_i=H_i^{-1/2}GH_i^{-1/2},\qquad
 P(A)=\tfrac12(A+A^{-1})-I
     =\tfrac12(A-I)A^{-1}(A-I).
\]
Minimize \(\Psi(G)=\sum_i\operatorname{tr}(P(A_i)+\delta I)^p\) over \(G>0\). Write \(G_{p,\delta}\) for the solution and \(K=(2m)^{1/p}\). Then
\[
 \chi\!\left(T(G_{p,\delta})\right)\ \le\ K\chi(T_*)+(K-1)\delta . \tag{1}
\]
In particular at \(\delta=0\),
\[
 T(G_{p,0})\le2\operatorname{arsinh}\!\left((2m)^{1/(2p)}
                    \sinh(T_*/2)\right)\le (2m)^{1/(2p)} T_* . \tag{2}
\]
For 33 sections and \(p=128\) the relative factor is below 1.01651 at every strain scale. For a requested tolerance choose a positive \(\delta\) proportional to \(\chi\) of that tolerance in (1). This retains smoothness at points where all section metrics agree. The product expression for \(P\) avoids cancelling nearly equal order-one matrices.

**Existence, uniqueness and regularity.** Every term depends only on generalized eigenvalues. Under any material change of basis the minimizing bilinear form therefore transforms by congruence. In a fixed basis \(A_i\) is affine in \(G\); \(P(A)\) is positive semidefinite and matrix convex by convexity of the inverse. The scalar function \(B\mapsto\operatorname{tr}(B+\delta I)^p\) is convex on the positive semidefinite cone and strictly increases when \(B\) increases by a nonzero positive semidefinite matrix. The increase of the inverse over its tangent line on any nonconstant affine segment is positive semidefinite and nonzero in its interior (equivalently, its second derivative is \(2A^{-1}VA^{-1}VA^{-1}\) in a nonzero direction \(V\)). Thus the objective is strictly convex even at \(\delta=0\). An eigenvalue of \(G\) tending to zero or infinity sends at least one eigenvalue of \(P(A_1)\) to infinity. The minimum exists and is unique.

If \(\delta>0\), the second derivative contains the strictly positive term
\[
 p\,\operatorname{tr}\big[(P(A)+\delta I)^{p-1}A^{-1}VA^{-1}VA^{-1}\big]
\]
for every nonzero \(V\), in addition to the nonnegative Hessian of the trace power evaluated on \(dP\). The finite-dimensional implicit function theorem gives the same spatial regularity as the \(H_i\), analyticity for analytic inputs, and compatibility on overlapping material charts by uniqueness. At \(\delta=0\) positive Hessian need not hold, including when all data agree. Continuity still follows from uniqueness and compact sublevels. No differentiation of the minimizer is needed for the derivative of its minimized objective. One holds \(G_{p,\delta}\) fixed and differentiates the input tensors.

**Error proof.** The largest eigenvalue of all \(P(A_i)\) is exactly \(\chi(T(G))\). Thus \((\chi(T(G))+\delta)^p\le\Psi(G)\le2m(\chi(T(G))+\delta)^p\). The minimum of \(T\) exists by the same compact-sublevel argument. Compare \(\Psi\) at its minimizer and at this minimizer of \(T\) to obtain (1). Identity \(\chi(s)=2\sinh^2(s/2)\) and the concavity of \(\operatorname{arsinh}\) on \([0,\infty)\) give (2).

For a continuous metric path, if every time lies within logarithmic metric distance \(\zeta\) of one of the chosen sections at every material point, transitivity of the two Loewner inequalities gives \(T_{\rm all}(G_{p,\delta})\le T(G_{p,\delta})+\zeta\). This final \(\zeta\), the true common material correspondence, and a bound for a numerically approximated minimizer must be supplied for an entire physical movie. A sampled value alone does not verify (1) for a saved numerical tensor. A certified logarithmic error at most \(\log(1+\varepsilon)\) suffices for the requested two-sided relative error \(\varepsilon\).

**Local computation.** In a basis with the candidate \(G=I\) diagonalize \(A_i\) with eigenvalues \(a_j\); in these coordinates these are the reciprocals of the eigenvalues of \(H_i\). Write \(V_{jk}\) for a candidate variation in that eigenbasis, \(b_j=\delta+(a_j-1)^2/(2a_j)\), and \(f(a)=[\delta+(a-1)^2/(2a)]^p\). For the \(i\)-th term the gradient on \(V\) and the Hessian on \(V,V\) are
\[
 \sum_j a_j f'(a_j)V_{jj},\qquad
 \sum_{j,k}a_ja_k f'^{[1]}(a_j,a_k)|V_{jk}|^2 .
\]
The divided difference \(f'^{[1]}(a,a)=f''(a)\) is continuous at repeated eigenvalues. Here \(f'(a)/p=b^{p-1}(1-a^{-2})/2\) and \(f''(a)/p=(p-1)b^{p-2}(1-a^{-2})^2/4+b^{p-1}/a^3\). Only a three-component Newton step is needed in each material fiber. All powers can be divided by a common positive scale before assembling this step.
