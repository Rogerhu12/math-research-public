# A thick isometry transports two angular moments of a marked curved pipe

Take a material annulus with
\[
 g=h^2 ds^2+a^2du^2,\qquad h=1-j(s)\cos u,\quad j=a\kappa,\quad |j|<1.
\]
Here \(a>0\) is constant and \(s\) is the original centerline arclength. Let \(Y\) be **any exact** \(C^2\) isometric immersion with both principal curvature magnitudes at most \(1/r\). In particular this hypothesis applies to a closed embedded completion of reach at least \(r\). Define the actual spatial moments
\[
 c=\langle Y\rangle,\quad A=2\langle Y\cos u\rangle,\quad
 B=2\langle Y\sin u\rangle,\qquad
 \langle f\rangle=(2\pi)^{-1}\int_0^{2\pi} f(u)\,du.
\]
For a rigid round end these are its center and two marked radius vectors. No planarity or circularity is assumed at intermediate sections. The following coupled bound holds pointwise in \(s\):
\[
 \frac{|A'+j c'|^2}{(2-j^2)^2/2+j^2/8}
 +\frac{|B'|^2}{2+j^2/8}
 \le \frac{a^2}{r^2}-1.                                         \tag{1}
\]

Indeed \(f=Y_u/a\), \(T=Y_s/h\) are orthonormal. The coefficient \(g_{uu}\) is constant, so each closed angular circle is a geodesic and \(f_u\) is normal. Differentiating the orthogonality and unit lengths gives \(T_u\) normal as well. The two components of the shape operator in the direction \(f\), multiplied by \(a\), are the normal components of \(T_u,f_u\). The curvature bound gives their joint square bound \(a^2/r^2\). The periodic mean of \(f\) vanishes since \(Y\) closes. The periodic Poincaré inequality now gives \(\langle |f_u|^2\rangle\ge\langle |f|^2\rangle=1\). Thus \(a\ge r\) and \(\langle|T_u|^2\rangle\le a^2/r^2-1\).

The derivatives on the left of (1) are the averages of \(T\) multiplied respectively by \((2-j^2)\cos u-j\cos2u\) and \(2\sin u-j\sin2u\). After integration by parts their weights on \(-T_u\) become
\[
 (2-j^2)\sin u-(j/2)\sin2u,\qquad -2\cos u+(j/2)\cos2u .
\]
These two functions are orthogonal, and their squared norms are the two denominators in (1). Bessel's inequality on each Cartesian component proves the coupled assertion.

For a finite length \(S\), any constant \(j_0\), \(\Delta c=c(S)-c(0)\) and likewise for \(A,B\), integration gives the directly testable hard-circle condition
\[
 \sqrt{\frac{|\Delta A+j_0\Delta c|^2}{2}
       +\frac{|\Delta B|^2}{2+\|j\|_\infty^2/8}}
 \le S\sqrt{a^2/r^2-1}
       +\frac1{\sqrt2}\int_0^S |j_0-j|\,ds.                       \tag{2}
\]
The first denominator in (1) is at most two for \(|j|<1\), and \(|c'|=|\langle hT\rangle|\le\langle h\rangle=1\). These estimates and the triangle inequality give (2). In the smooth quarter elbow of [the eccentric sphere](R940-an-eccentric-stationary-shell-and-a-rotating-closed-handle-have-a-whole-unit-normal-tube-and-a-large-unmarked-diameter-change.md), \(j_0=a/R_c\), \(S=R_c(\pi/2)/(1-.024)\), \(0\le j\le j_0\). The final integral is exactly \(a(\pi/2)(.024)/(1-.024)\). This keeps the full physical width of the two transitions.

The endpoint \(a=r\) forces \(T_u=0\) and equality in the circle Poincaré inequality for \(f\). Hence \(Y=c+A\cos u+B\sin u\), the two radius vectors are orthogonal with lengths \(a\), \(c'=T,\ A'=-jT,\ B'=0\). Orthogonality \(T\perp A,B\) and the unit length of \(T\) then give \(T'=(j/a^2)A\). A rigid initial material frame determines the entire pipe. For \(a>r\), (2) retains a quantitative bound without imposing rigidity.

A revolving flare with \(g=ds^2+a(s)^2du^2\) has its own compatible estimate. Now \(f_u\cdot T=-a'\) and \(T_u\cdot f=a'\). Using the actual curvature bound as before gives
\[
 \langle |T_u-a'f|^2\rangle\le a^2/r^2+(a')^2-1,\qquad
 \left|\left(A/a\right)'\right|^2+\left|\left(B/a\right)'\right|^2
 \le 2\{1/r^2+[(a')^2-1]/a^2\}.                                 \tag{3}
\]
For the second bound differentiate the normalized moments and integrate \(T-a'Y/a\) by parts in \(u\). The sine and cosine test functions are orthogonal. One may further bound the right side by \((1/r-rK)^2/2\), where \(K=-a''/a\). Indeed if \(k_1,k_2\in[-1/r,1/r]\) and \(k_1k_2=K\), then \(|k_1-k_2|\le 1/r-rK\); squaring that inequality leaves the nonnegative product \((r^{-2}-k_1^2)(r^{-2}-k_2^2)\). The off-diagonal component of the shape operator has magnitude at most \(|k_1-k_2|/2\). This includes changes of sign of \(K\). On any application of (3) the square roots use the minimum of the two valid bounds.

These estimates concern the specified exact material metric. Scalar \(C^0\) closeness of a different metric does not preserve its Christoffel symbols or its angular geodesics. A finite-tolerance application would need a corresponding bound on the connection or a limiting sequence giving an actual exact isometric immersion.
