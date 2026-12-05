# A space-time coefficient Gram matrix measures the entire loss of projecting a finite metric fit to three dimensions

Let \(Y(t,q)\) be an actual Cartesian surface family on a common marked surface. Choose a finite vector of scalar functions \(b(t,q)\in\mathbb R^n\). One choice \(C\in\mathbb R^{n\times3}\) prescribes the entire real family \(X=Y+C^Tb\). In a chart put \(P=d_qY\), \(B=d_q b\), and let \(D=(P;B)\) denote their vertical stack. If \(b\) vanishes on a hard open region, all its smooth material derivatives there vanish. The condition \(b(0,q)=0\) for all \(q\) fixes the full initial surface and its induced reference metric.

Use one matrix for every \(t,q\) and every tested derivative or chord:
\[
 M=\begin{pmatrix}I_3&C^T\\ C&Q\end{pmatrix}\succeq0,\qquad E=Q-CC^T\succeq0 .
\]
The lifted tensor \(H^\sharp=D^T M D\) is affine in the entire coefficient matrix. The actual physical tensor \(H\) satisfies the exact identity
\[
 H=H^\sharp-B^T E B .
\]
Indeed \(M\) is the sum of \((I;C)(I;C)^T\) and the block with sole nonzero entry \(E\). At rank three, the same physical coefficients satisfy every metric constraint on \(H^\sharp\). An infeasible convex relaxation certifies infeasibility of these finite coefficient choices if the infeasibility proof and every included condition are valid for all such choices. This conclusion at fixed finite dimension does not exclude a change outside the selected functions.

For a fixed SPD target \(g\), a bound \((1-\epsilon)g\le H^\sharp\le(1+\epsilon)g\) yields
\[
 (1-\epsilon-\delta)g\le H\le(1+\epsilon)g,\qquad
 \delta=\lambda_{\max}(g^{-1/2}B^TEBg^{-1/2}).
\]
The loss is attached to the actual tangent pair. A large \(E\) supported in coefficient directions absent from this tangent pair incurs no local loss. If the reference also moves, put \(R_t=B_t^TEB_t\) and \(R_*=B_*^TEB_*\); the exact changes to the upper and lower spectral differences are \((1+\epsilon)R_*-R_t\) and \(R_t-(1-\epsilon)R_*\), respectively. Those two formulas keep the correlation from using one matrix across both physical times.

The same coefficient identity applies to the squared length of a material chord across any two sites, replacing \(D\) by their stacked position difference. A covariant acceleration computed against a prescribed reference connection is likewise linear in the coefficients before squaring. The unit normal of the recovered three-dimensional surface depends on its two actual tangents. Principal curvature and tangent-ball tests involving that normal must be separately certified unless an independently proved finite-cone implication is being used.

## Testing a finite coefficient box

For a box of candidate physical coefficients choose its center \(C_c\) and a certified Frobenius radius \(d\). For a componentwise box its squared enclosing radius is the sum of the squared component half-widths. On that box
\[
 \operatorname{tr}E=\operatorname{tr}Q-2\langle C,C_c\rangle+\|C_c\|_F^2-\|C-C_c\|_F^2 .
\]
Consequently a verified lower bound larger than \(d^2\) for the first three terms over the convex feasible set rules out every physical rank-three solution in this box. This test can be conjoined with any convex necessary geometric conditions; a first-order bending approximation does not qualify as a necessary condition on finite moves. For bounded \(C,Q\) and closed constraints the box procedure is complete for detecting an empty rank-three feasible set in exact arithmetic with exact optimization. Indeed if the lifted feasible set is nonempty and contains no rank-three member, its continuous nonnegative function \(\operatorname{tr}E\) has a positive minimum \(m\). In each box the affine expression is at least \(m\) at every feasible point. Once every squared box radius is smaller than \(m\), all boxes are infeasible or are excluded. This finite covering statement uses the true minimum on every feasible box. Producing outward solver certificates requires a valid dual lower bound or another verified optimization procedure, including any needed facial reduction. A finite-dimensional exclusion concerns only those coefficient functions and those stated constraints.

## Returning positive residual directions to the physical surface

Choose one factorization \(E=\sum_{j=1}^k e_j e_j^T\) on the entire space-time domain. The residual is exactly \(\sum_j d\eta_j\otimes d\eta_j\), where the true scalar material functions are \(\eta_j=e_j^Tb\). In particular every scalar is compatible around all material periods and satisfies the same hard and initial vanishing conditions as \(b\).

Suppose an intermediate surface \(X\) and its normal are sufficiently smooth on a support. Write its fundamental forms as \(I=P^TP\), \(II_{ab}=N\cdot X_{ab}\), \(III=(dN)^T dN\). Setting \(\widehat X=X+\eta N\) gives the exact identity
\[
 I_{\widehat X}=I+d\eta\otimes d\eta-2\eta II+\eta^2III .
\]
If \(\max|\kappa_i|\le K\), the operator norm relative to \(I\) of the two remaining terms is at most \(2|\eta|K+\eta^2K^2\). This follows from differentiating \(N\cdot dX=0\) and diagonalizing the shape operator. The formula can be applied successively with the *same original material scalars* and the true normal of each intermediate physical surface. All the desired rank-one terms add, and each error uses the curvature and metric of its own intermediate step. Immersion, embedding, the two-sided tube, and endpoint distances still have to be proved for the actual resulting movie.

For only \(C^2\) source worlds a computationally useful construction avoids second derivatives of their normal. Take a prescribed \(C^2\) vector field \(\nu\), write \(T=P+\eta d\nu\), and use
\[
 I_{\widehat X}=T^TT+2\,\operatorname{sym}(T^T\nu\otimes d\eta)
                       +|\nu|^2\,d\eta\otimes d\eta ,
 \qquad \widehat X=X+\eta\nu .
\]
Its second partials are \(X_{ij}+\eta_{ij}\nu+\eta_i\nu_j+\eta_j\nu_i+\eta\nu_{ij}\). These give the true world and its curvature without assuming that the normal field is \(C^2\). For unit \(\nu\), the cross term simplifies because \((d\nu)^T\nu=0\). If the original \(b\) and its two material jets vanish on both hard collars and at the initial time, these corrections preserve the original hard two-jets and initial surface exactly. This is a finite physical construction. The error in the displayed identities and the actual geometry, rather than the objective or a rank count, decide whether it improves a given input.
