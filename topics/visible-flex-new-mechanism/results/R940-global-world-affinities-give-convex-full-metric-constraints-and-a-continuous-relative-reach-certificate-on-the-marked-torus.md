# Affine world deformations of an entire registered torus

Fix a known regular world movie \(F_t\) and use the same material registration. For a positive \(3\times3\) matrix \(P_t\), define \(Y_t=P_t^{1/2}F_t\) with \(P_0=I\). Write the two material tangent vectors of \(F_t\) as rows of \(T_t(p)\). The full induced metric on the transformed surface is \(T_t P_t T_t^\top\). A possible target \(H_p\) and a candidate \(\epsilon\in[0,1)\) therefore satisfy the two **affine** matrix inequalities
\[
 (1-\epsilon)H_p\preceq T_tP_t T_t^\top\preceq(1+\epsilon)H_p .
\]
Each inequality is an ordinary three-dimensional Lorentz cone in the three independent entries of its symmetric \(2\times2\) slack. The tangent may be whitened by congruence using any fixed positive spatial metric. A single shape tensor \(P_t\) acts on every material point of that phase. Every candidate \(H_p\) acts on every phase at the same material point.

## Thickness throughout time

For a regular closed \(C^2\) parent with reach \(r\), its ordinary two-point characterization is \( |d|^2\ge 2r\,|n\cdot d|\) at every pair, including its local limits. Under \(Y=P^{1/2}F\) this becomes
\[
 d^\top P d\ \ge\ 2 r'\,|n\cdot d|\,(n^\top P^{-1}n)^{-1/2}.
\]
In particular the true reach of \(Y\) is at least \( \lambda_{\min}(P)r/\sqrt{\lambda_{\max}(P)}\). The program enforces the two affine matrix inequalities
\[
 (1+u_j)I\preceq P_j\preceq(1+2u_j)I
\]
at each time knot. They imply \(u_j\ge0\). The squared inequality \((1+u_j)^2\ge1+2u_j\) proves that the affine map preserves every previously valid lower bound on reach. Between knots use the same two nonnegative degree-five interpolation weights for \(P_t\) and \(u_t\). Both matrix inequalities persist on every full interval. Every stored matrix and scalar certificate can be interpreted as dyadic rationals, and the seven principal minors of each of the two matrix differences are checked using integer arithmetic. The entire time family has a continuous positive matrix square root. As \(P_0=I\), its true initial diameter is unchanged. The conclusion is relative to the true reach of the selected parent.

For possible less restrictive geometry constraints, the rightmost factor in the two-point inequality equals \(\min_{z\cdot n=1}\sqrt{z^\top Pz}\). The minimum is attained at \(z=P^{-1}n/(n^\top P^{-1}n)\). At a parent \(P_*\), keep this \(z_*\) fixed and use the affine tangent upper bound to the square root at \(z_*^\top P_*z_*\). This gives a sufficient affine constraint with exact contact at \(P_*\) for that pair. The full-interval test in the present run uses the uniform matrix inequalities above.

## An affine constraint for all orthogonal alignments

Choose a finite set of marked material points and nonnegative weights of total mass one. Let \(A,B\) be the weighted-centered initial and terminal point arrays, \(C=\sum_iw_i A_iB_i^\top\), \(S_B=\sum_iw_i B_iB_i^\top\), and \(U_A=\sum_iw_i|A_i|^2\). The square of the best weighted alignment over all orthogonal motions and all translations is
\[
 m(P)=U_A+\operatorname{tr}(PS_B)-2\operatorname{tr}\sqrt{CPC^\top}.
\]
This also handles reflected alignments. Its square root bounds the material supremum from below. For every \(S\succ0\), the square of the Frobenius norm of \(S^{1/2}-S^{-1/2}(CPC^\top)^{1/2}\) gives
\[
 m(P)\ \ge\ U_A+\operatorname{tr}(P S_B)-\operatorname{tr}S
                -\operatorname{tr}(S^{-1} C P C^\top).
\]
This affine lower bound remains valid for singular \(C\). The code selects a positive regularized square root of \(CC^\top\) once, imposes the affine lower bound, and independently evaluates the actual final alignment. It does not keep any marked world positions fixed.

## Numerical scope

The finite problem uses thirteen physical matrix knots, free metric entries at exchanged material fibers, and an additive normalized slack for a proposed \(\epsilon\). After the solve, the whole material sample is repriced with an independently computed positive metric center at each point. The final target is one globally analytic Fourier log-Cholesky field reconstructed from the physical finite-time centers on a separate regular grid. The true transformed positions and their six jets are available at arbitrary phases. A further shifted grid measures the full relative spectrum for that one fixed target, actual focal and rolling diagnostics, both endpoint diameters and the same terminal material witnesses. The inequalities checked only at sampled material points or sampled phases are numerical diagnostics. The exact dyadic matrix check has a separate whole-time conclusion about the affine transport of reach.

## The selected physical parent and the geometry gate

Both predecessor runs have returned. The [fourteen-step shape](R940-the-actual-eleventh-torus-advances-in-physical-conformal-and-material-shear-directions-with-a-free-terminal-marked-witness.md) has a finer-grid focal deficit of .00008664219. The [scalar calibration of its eleven-step ancestor](R940-optimal-phase-similarities-and-a-single-spatial-scale-of-a-torus-metric-are-controlled-by-directed-cycles.md) selected unit physical scale at every time. The new job reads the fourteen-step coefficients, checks all six derivatives against the saved analytic-material rows, and restores its eleven-step ancestor from the verified source bank. It considers an initial-time correction along the actual difference of these two physical fields and a separate positive temporal similarity. Both use specified monotone quintic transitions with fixed duration. The selected correction is evaluated at the original bad sample, at independently refined focus locations, at refined initial diameter witnesses, and on a second shifted material grid. This is a finite numerical repair test. The job advances the full metric constraints only when it finds positive physical clearance and the same eight-point material witness still exceeds .3 times the new initial diameter.

The two zero-frequency material directions absent from the preceding Fourier increment are also released. A time-dependent material-origin translation $p\mapsto p+d(t)$ is a diffeomorphism of the complete parameter torus and leaves every world image fixed. The search checks the actual endpoint witnesses again after each translation. The subsequent affine world solve uses that single registered shape and its complete material derivatives. Any invertible global affine map factors into a translation, an orthogonal map and a positive square root $P^{1/2}$. The first two factors leave these intrinsic, reach and quotient-displacement tests invariant.
