# A closed full cone datum prescribed by its transverse vertical speed

This note uses the actual R877 cone, its right cut and original material angle, and the development in R884. Write \(U=-3/4\), \(.867<D_0<.972\), and \(.88<B<1.49\) for its width. All axial quantities below refer to one world coordinate system with the incoming oval at height \(Z_c\).

## A full-turn scalar equation

For \(|\gamma|\le .15\) put
\[
 v(\alpha)=v_0\exp(\gamma\cos2\alpha),\qquad
 k(\alpha)=\frac{|U|}{\sqrt{1-v(\alpha)^2}},\qquad
 \frac1{2\pi}\int_0^{2\pi} k\,d\alpha=1.
\]
The average increases strictly with \(\log v_0\). In the log variable \(K(x)=|U|(1-e^{2x})^{-1/2}\) is strictly convex. At \(v_0=\sqrt7/4\), Jensen gives an average at least one. At \(v_0=5/8\) the chord bound of the convex function and the vanishing mean of \(\cos2\alpha\) give an average bounded above by its endpoint half-sum for \(|\gamma|=.15\). This half-sum is less than one. For instance \(e^{.15}<1.162\), \(e^{-.15}<.861\) give respective values below 1.092 and .890. Thus the root is unique. The exponential bounds follow from its power series with a geometric remainder starting after degree five; the negative reciprocal can also be bounded using \(e^{.15}>1.1615\). In the whole family
\[
 .537<v<.769,\qquad 5/8<v_0\le\sqrt7/4 .
\]
The root is smooth. With \(A=v^2/(1-v^2)^{3/2}\), its amplitude derivative is \((\log v_0)'=-\int A\cos2\alpha/\int A\). The same monotone equation and derivative apply literally to the equally spaced positive full-turn sums with zero mean of \(\cos2\alpha\).

Integrate \(\theta'=k\), using \(\theta(0)=\pi/2\), and let \(T=(\cos\theta,\sin\theta,0)\), \(n=(-\sin\theta,\cos\theta,0)\). The curvature density has period \(\pi\), so \(T\) is antiperiodic and \(\Gamma'=D_0T\) has a closed centered primitive. Let \(P=\sqrt{1-v^2}\,n-v e_z\), \(N=P\times T\), \(c=-|U|v/\sqrt{1-v^2}\). The R884 frame equations hold, and their ruling coefficient simplifies to
\[
 w=-\frac{(\log v)'}{U}=\frac{2\gamma}{U}\sin2\alpha,\qquad
 w'=\frac{4\gamma}{U}\cos2\alpha .
\]
Thus the focusing coefficient is specified without division by the small cubic \(k(k^2-U^2)\). These expressions act on every marker of the original circle. The initial field, outgoing field and their full marked second traces are the R884 development evaluated with these data.

## Entire developed cone and both self-ball signs

With \(y=(\gamma/.15)\cos2\alpha\) one has \(|w|\le.4,\ w'=-.8y\) and \(w^2\le .16(1-y^2)\). On the actual outward branch \(-B\le\lambda\le0\) one has
\[
 C=D_0+|\lambda|[.75(1+w^2)-w']\ge .867-.05B>.792 .
\]
On the same branch extended into the adjacent .05 left shoulder the lower bound is still above .79. The discriminant on the short opposite extension and the positive lift of the polar angle follow as in R884, with .4 in place of .176: \(r_0>.867/.75\), \(r\ge r_0-.05\), \(L\ge(r_0-.05)^2-.16[.1r_0-.0025]>0\). The stable formula gives \(0\le\lambda<.051\) there (at worst \(r_0>.867/.75\), direct substitution into \(r_0-\sqrt{r_0^2-.1(1+w^2)r_0+.0025(1+w^2)}\) divided by \(1+w^2\)). Consequently \(H,C>0\) and every marked radius map has degree one. On both shoulders this is an auxiliary continuation beside the genuine R877 material. The shoulder blend and the old world still owe all three metric equations on those windows.

For a global self-collision test use planar sections of constant height on
\[
 Z_c-.20\le z\le Z_c+.769B+.20 .
\]
At fixed height \(\lambda=(Z_c-z)/v\) and \(F_\alpha|_z=C T\). If \(\lambda<0\), \(|\lambda|<2.51\) so \(C>.741\). If \(\lambda\ge0\), then
\[
 C\ge D_0-.20\frac{.87+.8y-.12y^2}{(5/8)e^{.15y}} .
\]
For \(y\le0\) the ratio is bounded by \(.87/.537\). For \(0\le y\le1\) use \(e^{.15y}\ge1+.15y\). The derivative of the rational upper bound has the sign of \(.6695-.24y-.018y^2>0\); its endpoint is less than \(2.157\). Hence \(C>.435\) everywhere. Every section is a strict closed oval because its tangent turns exactly once. Its support increases in every direction with height derivative \(\sqrt{1-v^2}/v>.83\). The nested section boundaries form a single height graph; the true material cone has planar margin \(>.166\) to both ends of that graph. Its slope is at most \(.769/\sqrt{1-.769^2}<1.205\); \(|c|<.904\) and the only nonzero principal curvature on the larger graph is bounded by \(.904(1+.4^2)/.435<2.411\). Thus its Hessian operator norm is below \(2.411(1+1.205^2)^{3/2}<9.4\). For any pair of actual cone points at distance at most \(2(.081)\), the straight segment of their projections stays in this graph. Taylor's integral remainder then gives \(2\tau|N_X\cdot(Y-X)|\le9.4\tau|Y-X|^2\) in both orders for \(\tau\le.081\). More distant pairs satisfy the strict ball inequality by Cauchy–Schwarz. Cross-pairs with a cap or a transition are part of the separate complete-shell check.

## A quantitative nonplanar outgoing mark

On the orthogonal symmetry axes \(w=0,\lambda=-B\). The left rim consequently contains two opposite points with height \(Z_c+Bv_0e^\gamma\), and the orthogonal opposite pair at height \(Z_c+Bv_0e^{-\gamma}\). At \(\gamma=.15\) their height difference is \(d=2Bv_0\sinh(.15)>.1875B>.165\). This alone compares heights in a chosen world frame. There is also a bound invariant under rigid motions of the *marked end circle*. The two opposing horizontal half-widths \(R_x,R_y\) are positive. The incoming oval is centered, strictly convex and reflection symmetric. Moving from the right to the left rim adds exactly \(B\sqrt{1-v^2}>.639B\) along each outward axis. Hence \(R_x,R_y>.639B\). In the direction of any unit vector \(u\) the four-point width is at least
\[
 \max(2R_x|u_x|,\ 2R_y|u_y|,\ d|u_z|)
 \ge \left[(2R_x)^{-2}+(2R_y)^{-2}+d^{-2}\right]^{-1/2}
 > .183B .
\]
The last strict inequality uses \(R_i>.639B,\ d>.1875B\). The circular \(\gamma=0\) left rim lies in a plane. Its Hausdorff distance to the \(\gamma=.15\) marked left rim under any Euclidean registration therefore exceeds \(.0915B>.0805\). This is a statement about the two boundary circles. Other parts of a complete surface can approach these points; the result does not grant a whole-image distance lower bound or any global .05 ratio.

The finite physical source solves the positive quadrature turn equation, retains its center and derivative, forms the angle from the integrated even trigonometric curvature interpolant, and independently integrates the odd Fourier interpolant of the tangent. The resulting periodic Cartesian \(\Gamma\), \(P\), \(T\) and their derivatives feed the same literal six-jet development. Their finite frame errors and complete shell are measured on the original material grids. The two Fourier transforms for the real fields and for their real amplitude columns are performed separately. The infinitesimal complex marker perturbation is only applied afterwards, avoiding division of native Fourier roundoff by the differentiation step. In the continuous ideal model the exact ODE and closure give unit material speed on all source circles. In the finite model that property is one of the measured full Gram coefficients.
