# A round port cannot change axis at any fixed material angular bandwidth

Consider the full collar \(du^2+j(u)^2d\theta^2\) of a true planar circle of radius \(j(0)>0\), with its tangent planes horizontal and its arclength labeling at the rim. On any sufficiently small collar \(j'\ne0\). If the height \(H\) in the fixed direction perpendicular to the circular seam has a finite trigonometric expansion in the **material** angle, uniform in \(u\), then the whole collar is a surface of revolution about the rim axis. This conclusion holds for a \(C^{1,1}\) isometric immersion and smooth positive \(j\), whatever the order, vanishing, or sign changes of \(K\). The other spatial coordinates need no Fourier cutoff. It complements the [finite-order unrestricted-frequency result](R940-a-finite-order-planar-circular-seam-preserves-its-rotation-axis-on-both-curvature-signs.md).

In fact height independence of \(\theta\) propagates from any one complete latitude with \(H,H_u\) constant there, across a connected interval on which \(j'\) never vanishes. Only the horizontal rim data are needed to interpret the rotation axis physically near that rim.

### The coefficient at twice the maximal frequency

Write \(h(u)\) for the coefficient of \(e^{in\theta}\) in the real height, with \(n\ge1\) the highest available frequency. The scalar Darboux equation is
\[
 H_{uu}(H_{\theta\theta}+jj'H_u)
 -(H_{u\theta}-j'H_\theta/j)^2
       +Kj^2(H_u^2+H_\theta^2/j^2-1)=0.
\]
At frequency \(2n\) the only pair of coefficients that can occur is \((n,n)\). Thus the complex scalar \(h\) satisfies
\[
 (jj'h'-n^2h)h''+n^2(h'-(j'/j)h)^2
          +Kj^2\bigl((h')^2-n^2h^2/j^2\bigr)=0.                       \tag{1}
\]
These are algebraic squares, including their complex signs. Absolute values enter only in the estimates below. For a \(C^{1,1}\) immersion the identity holds almost everywhere. Indeed the orthonormal moving frame is Lipschitz, and differentiating its connection one-form in distributions gives the Gauss equation with the products of its \(L^\infty\) second-form coefficients. The intrinsic metric here is smooth. The covariant Hessian of \(H\) equals the second form times the normal component in the height direction at almost every point. Its determinant gives precisely the displayed equation. Each \(h\) is \(W^{2,\infty}\) in \(u\), so projection onto \(2n\) and the one-dimensional estimates are legitimate.

On a compact interval with \(c=\inf|jj'|>0\) let \(A=1+2n^2/c\). Where \(|h'|\ge A|h|\), the absolute value of the coefficient of \(h''\) is at least \(c|h'|/2\), and the remaining terms are bounded by \(C_n|h'|^2\). Where \(|h'|\le A|h|\), the height derivative is already controlled by the height. Consequently
\[
                   G(u)=\max\{|h'(u)|^2,\ A^2|h(u)|^2\}
\]
is absolutely continuous and satisfies \(G'\le C'_nG\) almost everywhere. At a tie each active derivative obeys this upper bound, including at \(G=0\). The initial traces vanish. Gronwall gives \(h=0\) on the interval. After removing this frequency, equation (1) applies to the next available coefficient. Finite descent proves the claim. The same proof applies in the opposite direction and on compact subintervals of an open interval where \(j'\ne0\).

This also gives a quantitative test on the leading mode of an approximation. If the right side of (1) is \(r_{2n}(u)\), then almost everywhere
\[
       G'\le C'_n G+4|r_{2n}|/c,\qquad
       G(u)\le e^{C'_n u}\left(G(0)+4c^{-1}\int_0^u|r_{2n}(v)|\,dv\right).
\]
For example one can take \(C'_n=2\max(A,2B/c)\), with
\[
 B=n^2(1+\|j'/j\|_\infty/A)^2
    +\|Kj^2\|_\infty(1+n^2/(A^2\inf j^2)).
\]
The residual here is a scalar Darboux residual on that very collar.

Near the planar circle the horizontal projection has full rank. With radial height its metric is \((1-H_u^2)du^2+j^2d\theta^2\), a flat metric. Changing radial variable by \(d\ell=\sqrt{1-H_u^2}\,du\) shows that \(d^2j/d\ell^2=0\) in distributions. At the planar seam \(|dj/d\ell|=1\). Thus planar coordinates \((j\cos\theta,j\sin\theta)\) give the genuine horizontal projection up to the fixed Euclidean isometry set by the rim. A Lipschitz first derivative suffices for uniqueness of this flat development. The height is radial, which finishes the spatial assertion.

In particular, if a sequence with bounded material bandwidth converges in \(C^0\) to a \(C^{1,1}\) exact common-metric collar with these data, the limit retains that bandwidth by Fourier projection and has the same axial conclusion. A fixed finite-order representation of the **physical** projected polar angle alone is a different condition.