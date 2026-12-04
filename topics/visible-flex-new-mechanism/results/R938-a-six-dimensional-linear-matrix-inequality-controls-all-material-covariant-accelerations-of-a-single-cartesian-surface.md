# A six-dimensional linear matrix inequality for all material covariant accelerations

Fix a $C^2$ rotational metric $g=\lambda(q)^2dq^2+P(q)^2du^2$ on a regular material annulus. The following is a convex condition on the second jet of one actual Cartesian position $X$. All quantities in the condition use the prescribed metric. Let $A,M,C$ be the three $\mathbb R^3$ components of the $g$-covariant Hessian in the $g$-orthonormal radial and angular frame. Explicitly,
$$
 A=\frac{X_{qq}-(\lambda_q/\lambda)X_q}{\lambda^2},\quad
 M=\frac{X_{qu}-(P_q/P)X_u}{\lambda P},\quad
 C=\frac{X_{uu}+(P P_q/\lambda^2)X_q}{P^2}.
$$
Set $V=[A\ M\ C]$. For any $B\ge0$ the bound $|A a^2+2Mab+C b^2|\le B$ at every $a^2+b^2=1$ is equivalent to the existence of a real number $j$ satisfying
$$
 \begin{pmatrix} Q(B,j)&V^T\\ V&B I_3\end{pmatrix}\succeq0,
 \qquad
 Q(B,j)=\begin{pmatrix}
 B&0&j\\0&(B-j)/2&0\\j&0&B
 \end{pmatrix}.
$$
Thus every angular direction can be included in a single affine matrix constraint. The auxiliary $j$ can be chosen independently at each material point.

For $B>0$ apply a Schur complement and put $m=(a^2,2ab,b^2)^T$. Since $B m^TQ m=B^2(a^2+b^2)^2$, positive semidefiniteness implies the asserted bound. Conversely the homogeneous binary quartic $B^2(a^2+b^2)^2-|V m|^2$ is nonnegative. Every nonnegative real homogeneous binary quartic is a sum of two real quadratic squares. To see this, factor the quartic over the complex numbers, keeping half the multiplicity of each real linear factor and one of each conjugate pair. The nonnegative leading scale can be absorbed into the chosen quadratic, so the original polynomial is its squared modulus. A possible zero at the infinite projective direction has even multiplicity and is treated the same way. Thus the quartic has a positive semidefinite Gram matrix in the three monomials of $m$. Their six pairwise products span the five quartic monomials, and the only redundant coefficient comes from $m_2^2=4m_1m_3$. All Gram representations of this specific quartic therefore have the form $BQ(B,j)-V^TV$. For $B=0$, testing $(1,0),(0,1),(1,1)/\sqrt2$ gives $A=M=C=0$ and $j=0$ works.

If $X^*e\succeq a_0^2g$ with $a_0>0$, the maximum absolute principal curvature of the actual position is at most $B/a_0^2$. Indeed the normal annihilates the $dX(\nabla^g_vv)$ term. After projecting the Hessian onto that normal, division by $|dX(v)|^2$ gives the actual normal curvature on the same ray. Conversely every exact isometric immersion with maximum absolute curvature $B$ satisfies the displayed block at every point. Its whole covariant Hessian is normal. A small $C^0$ Gram error for an arbitrary individual immersion does not bound the tangential covariant Hessian.

## Keeping the horizontal normal tube while the full position varies

Write $T=dX\,g^{-1/2}$ and choose a fixed oriented reference orthonormal two-frame $E$ with unit normal $N_0$. The affine condition $\operatorname{sym}(E^TT)\succeq a_0 I$ gives $\sigma_{\min}(T)\ge a_0$ and fixes the orientation of the new unit normal $N$ relative to $N_0$. For fixed $0\le\delta<1$, impose the additional second-order cone $|N_0^TT|\le a_0\delta$. The length of the projection of $N_0$ into the actual tangent plane is then at most $\delta$: write the orthogonal projection as $T(T^TT)^{-1}T^T$ and use the minimum singular value. Positivity of the determinant of $E^TT$ gives $N\cdot N_0>0$. Consequently
$$
 |N-N_0|\le \eta=\sqrt{2-2\sqrt{1-\delta^2}}.
$$
At each point, with the subscript $h$ denoting horizontal projection, require
$$
 X_h\cdot N_{0h} > r|N_{0h}|^2 + \eta\,(|X_h|+2r).
$$
This is a convex constraint in $X$ for fixed reference data. Its left surplus dominates the change from $N_0$ to $N$, so $X_h\cdot N_h>r|N_h|^2$. An origin ball bound $|X|\le5r$ and an upper Gram bound $\|T\|_{\rm op}\le b$ are convex as well. A smooth background first jet or a fixed rotation can be chosen locally before testing; every imposed reference family must match the output orientation. Uniform strict estimates on an entire closed two-pole surface with the fixed regular pole neighborhoods and the hypotheses of the horizontal tube theorem would yield the full signed tube if $B/a_0^2<1/r$. Estimates on a finite layout alone are sampled constraints.

For a finite evaluation without a semidefinite solver, write $b_0=(A+C)/2$, $b_c=(A-C)/2$, $b_s=M$. The supremum sought is the maximum of $|b_0+b_c\cos t+b_s\sin t|$. Its square is a second-order trigonometric polynomial. With $x=\tan(t/2)$, let $p=b_0\cdot b_c$, $q=b_0\cdot b_s$, $d=|b_s|^2-|b_c|^2$ and $e=b_c\cdot b_s$. The stationary equations reduce to
$$
 (q+e)+2(d-p)x-6ex^2-2(p+d)x^3+(e-q)x^4=0 .
$$
The projective point $x=\infty$ and constant cases are included. For every evaluated angle one may instead take any unit $w\in\mathbb R^3$ and impose the affine cut $w\cdot(b_0+b_c\cos t+b_s\sin t)\le B$. This directly tests the actual material acceleration of one position and its linear variation.
