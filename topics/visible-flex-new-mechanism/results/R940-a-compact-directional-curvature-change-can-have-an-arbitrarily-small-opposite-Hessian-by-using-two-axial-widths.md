# A compact curvature field with two axial widths

Let \(P\in\mathbb R^3\), let \(v\) be a unit direction, and choose \(0<a<b\), \(R>0\) and an integer \(m\ge2\). Set \(s=v\cdot(X-P)\), \(y=X-P-sv\) and \(\eta(t)=(1-t^2)_+^m\). There is a unique compactly supported twice-antiderivative of
\[
B''(s)=\frac{\eta(s/a)-(a/b)\eta(s/b)}{1-a/b}.
\]
The prescribed second derivative is even, has zero mass and zero first moment. Integrating from the left with zero incoming value and slope therefore gives zero outgoing value and slope. It is positive near zero and changes sign just once on the positive half of its support, since \((1-(s/a)^2)/(1-(s/b)^2)\) decreases there. Thus \(B\le0\), \(0\le B'(s)\le aI_m\) on \(s\ge0\), where \(I_m=\int_0^1\eta\), and
\[
 B(0)=-ab/[2(m+1)],\qquad -a/(b-a)\le B''\le1.
\]
The bound on the derivative follows by integrating the positive part, for which \(B''\le\eta(s/a)\). The value at the origin follows by integrating \(sB''(s)\) over the positive half-line.

Set \(\psi(y)=(1-(|y|/R)^4)_+^5\), \(f=B\psi\), and \(M=ab/[2(m+1)]\). Its support lies in the finite cylinder \(|s|\le b,\ |y|\le R\). Its vertical half-extent is \(b|v_z|+R\sqrt{1-v_z^2}\). At \(P\), \(f=-M,\ \nabla f=0,\ D^2 f=vv^T\). In particular, the center moves under a nonzero spatial field \(X\mapsto X+c e f(X)\). Its small translation enters actual position and ball comparisons.

The transverse gradient norm is bounded by \(13/(5R)\). Writing \(u=(|y|/R)^4\), the two transverse Hessian eigenvalues multiplied by \(R^2\) are
\[
 -20\sqrt{u}(1-u)^4,\qquad 20\sqrt{u}(1-u)^3(19u-3).
\]
Both lie in \([-9,13]\). The companion source checks the squared polynomial inequalities on \([0,3/19]\) and \([3/19,1]\) by exact Bernstein subdivision and separately checks the gradient bound.

Put \(d=aI_m\), \(c_1=13/(5R)\). The squared gradient bound is \(d^2+M^2c_1^2\). For every point the eigenvalues of \(D^2 f\) lie between minus the largest eigenvalue of the first matrix and the largest eigenvalue of the second:
\[
 \begin{pmatrix}a/(b-a)&dc_1\\dc_1&13M/R^2\end{pmatrix},
 \qquad
 \begin{pmatrix}1&dc_1\\dc_1&9M/R^2\end{pmatrix}.
\]
Indeed the axial block is \(B''\psi\), the mixed block is \(B'\nabla\psi\) and the transverse block is \(B D^2\psi\). The two estimates follow from the sign of \(B\) and the Rayleigh quotient in the orthogonal axial/transverse splitting. At fixed \(b,R\), shrinking \(a\) drives the adverse lower bound to zero while the center has unit axial second derivative. The region sharing the unit-scale positive change also shrinks with \(a\). A curved patch of finite area requires separate coverage.

The ambient map is a global diffeomorphism whenever \(|c|\,|e|\sqrt{d^2+M^2c_1^2}<1\), by the global Lipschitz displacement and properness. Multiple overlapping changes can use a single derivative budget over each genuinely intersecting support group, or can be composed separately. Exact finite curvature for a proposed field uses the transformed tangents and normal. The Hessian interval alone carries no global rolling-ball or common-metric conclusion. For \(m=5\), the spatial potential is a polynomial of degree at most 32 on each smooth branch. On a straight chord, its directional Hessian times the linear Taylor remainder weight has degree at most 31. Sixteen-point Gauss integration is exact after splitting at \(s=0,\pm a,\pm b\) and the intersections with \(|y|=R\), subject to separate enclosure of nodes and arithmetic.

Source: `scripts/r940_evaluate_two_width_compact_directional_curvature_fields_and_bound_both_hessian_signs_and_their_global_speed.py`. The exact axis in these formulas is the normalized saved vector.

## An exact displacement of two contact endpoints

When a prescribed rolling-ball contact depends on two separate positions, choose \(0<\lambda,\tau<1\). Replace \(\eta(x)\) in the axial formula by the even profile \(U\) equal to one on \([0,\lambda]\), zero beyond one, and \(1-S((|x|-\lambda)/(1-\lambda))\) in between, for \(S(t)=10t^3-15t^4+6t^5\). On \(|s|\le\lambda a\) the axial potential equals
\[
 B(0)+s^2/2,\qquad B(0)=-ab\left[\lambda/2+(1-\lambda)^2/7\right].
\]
Indeed \(\int_0^1 U=(1+\lambda)/2\), \(\int_0^1 tU=\lambda/2+(1-\lambda)^2/7\). The tail integral of \(U\) gives directly \(B'(s)=a[\int_{s/b}^1U-\int_{s/a}^1 U]/(1-a/b)\ge0\) for \(s\ge0\), with the integrals truncated at zero past the support. The inequalities \(B''\le U(s/a)\) and \(B''\ge-a/(b-a)\) remain valid.

Take the transverse window equal to one at \(|y|\le\tau R\), then \(1-S((|y|-\tau R)/[(1-\tau)R])\), ending at zero at \(R\). The gradient and the absolute Hessian have bounds
\[
 C_1=\frac{15}{8(1-\tau)R},\qquad C_2=\max\left(\frac{6}{(1-\tau)^2R^2},\frac{C_1}{\tau R}\right).
\]
Use the previous two block matrices with \(M=|B(0)|\), \(d=a(1+\lambda)/2\) and transverse diagonal \(MC_2\). Both sharp-sign and coarse transverse window estimates may therefore be used with the same positive and negative axial width construction.

Let \(P\) be the source, let \(v\) be tangent at \(P\) and let \(e\) be its chosen unit normal. Suppose \(Q\) is strictly inside both flat ranges. For \(Y=X+ce f(X)\) one has \(DY(P)=I\), while
\[
 Y(Q)-Y(P)=Q-P+\tfrac12 c\,[v\cdot(Q-P)]^2e .
\]
The common translation \(ce B(0)\) cancels in this difference. Thus a prescribed source-normal rolling-ball position on this chord has exactly the original one-variable quadratic endpoint equation, despite the much wider and weaker negative axial continuation. Both absolute positions still change. The transverse flat window uses a radial norm, so exact piecewise polynomial integration on an oblique chord from the preceding section applies to the quartic window only. The exact endpoint identity here needs no quadrature.
