# Exact geometry of a whole registered surface under a monotone height map

Let $F$ be a $C^2$ immersion. Fix the world $y$ coordinate, write $Y=y\circ F$, and choose an oriented unit normal $N$. Let $S$ and $II$ be the shape operator and form in the same orientation. Fix a positive diagonal linear-ray matrix $A=\mathrm{diag}(a_x,a_y,a_z)$ and its origin. The full focal, radial diameter and support constraints for $F'=(x,\Psi(Y),z)$ can be evaluated without a new partial differential equation. This calculation applies to every point of the actual immersion.

Set $p=\Psi'(Y)>0$, $a=\Psi''(Y)$, $n=N_y$, $m=1-n^2$, $\beta=1+(p^2-1)m$ and $\ell=\sqrt{\beta}/p$. For original tangent vectors the new metric, normal and second form are
$$
G'=G+(p^2-1)dY\otimes dY,\qquad
N'=\frac{(N_x,n/p,N_z)}{\ell},\qquad
II'=\frac{II+(a/p)n\,dY\otimes dY}{\ell}.
$$
These follow by applying the chain rule once and twice in the original material coordinates. In a $G$-orthonormal frame put $v=\nabla_GY$, so $|v|^2=m$. If $T=\mathrm{tr}\,S$, $K=\det S$ and $V=II(v,v)$, the rank-one inverse and two-dimensional determinant identities give
$$
T'=\frac{T-(p^2-1)V/\beta+(a/p)nm/\beta}{\ell},\qquad
K'=\frac{K+(a/p)n(Tm-V)}{\ell^2\beta}.
$$
In particular $T m-V=v^T\mathrm{adj}(S)v$, including at parabolic and umbilic points. The largest absolute principal curvature is $\tfrac12|T'|+\sqrt{T'^2/4-K'}$. The formula extends directly through horizontal tangent planes where $m=0$. A candidate's curvature can also be checked against the original raw world two-jets by forming the transformed metric and shape pencils.

Only eight real values per material point are needed for this curvature and the two world tests simultaneously:
$$
Y,\quad x^2+z^2,\quad n,\quad A_h=a_xN_xx+a_zN_zz,\quad
A_n=a_xN_x^2+a_zN_z^2,\quad T,\quad K,\quad V .
$$
At prescribed radius $r$ the support is
$$
N'\cdot A(F'-rN')=
\frac{A_h+a_y n\Psi(Y)/p}{\ell}
-r\frac{A_n+a_y n^2/p^2}{\ell^2}.
$$
The norm of $F'$ is $\sqrt{x^2+z^2+\Psi(Y)^2}$. Twice its maximum is the diameter for a centrally symmetric surface and the origin-centered bound in general. Each term is an actual nonlinear evaluation at the proposed height law. Sampling controls the saved feet. Certifying an entire surface requires the corresponding inequalities over the continuous source charts. The positive linear-ray theorem applies to a closed oriented sphere under its full support and focal hypotheses. The matrix $A$ here remains a world-space certificate and places no condition on the common intrinsic metric.

The physical pressure module contains an independent finite rank-one update for the material elliptic tensor. Both training test fields and the distinct quadrature may therefore be reused when choosing a direction. A final price on a new shape requires a new solve at the new metric. [Actual fitted fields and the failed unconstrained height direction](R940-both-genuine-polar-clipping-edges-are-fitted-to-the-two-closed-sphere-Green-fields-and-the-first-height-correction-is-too-curved.md). [Condition for preserving a common material metric over a full film](R940-one-nonexpansive-world-height-law-repairs-an-entire-material-movie-exactly-under-a-rank-one-compatibility-condition.md).
