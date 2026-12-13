# A single real quadratic clock on a closed immersed surface gives a rigid motion

**Proved.** Suppose $F_t=C+\sin\alpha\, A-\cos\alpha\,B$, $\tan(\alpha/2)=t e^h$ as in the [local calculation](./R940-exact-variable-speed-rational-motions-are-ruled-at-every-moving-regular-level.md) on a connected closed surface. Use the same $C^2$ hypotheses, with positive metric independent of $t$ on a nontrivial interval. All the positions are congruent by direct rigid motions respecting the material labels. In fact either the motion is stationary or $h$ is constant. In the nontranslation case the linear part from zero to $t$ is a rotation about one fixed direction by $\alpha(t)$.

We first treat the constant clock calculation in a way that also applies across stationary sets. Put $Y=-B$, $Z=A$, $X=C+Y$. The metric is the same at time zero by rational identity. At moving points $dh=0$ by the local calculation. At every other point the angle differential terms in $dF_t$ vanish since $A=B=0$. Thus the first and second angular harmonics give at **every** point
$$
 dC\odot dY=dC\odot dZ=dY\odot dZ=0,\qquad
              dY^T dY=dZ^T dZ ,
$$
where $\odot$ denotes the symmetrized scalar product of two vector-valued differentials.

## A direction extracted from the differential

At each point with $dY\ne0$ we claim that there is a unit vector $n$ satisfying
$$
 dC=n(n\cdot dX),\qquad dY=(I-nn^T)dX,\qquad dZ=n\times dX.             \tag{1}
$$
At rank two take a basis with $dY=(e_1,e_2)$ orthonormal and complete it by $e_3$. Then $dZ=(a e_2+b e_3,-a e_1+c e_3)$ with $bc=0$ and $b^2=c^2=1-a^2$, hence $a=\pm1$, $b=c=0$. The projection of $dC$ into the plane is a skew matrix by the $Y$ identity, and its diagonal pairings with $dZ$ force that matrix to vanish. Take $n=a e_3$. At rank one write $dY=e_1\eta$, $dZ=e_2\eta$ for orthonormal vectors, which is possible by equality of Gram forms and the mixed identity. Since $\eta$ is nonzero each $e_i\cdot dC$ is zero by the symmetrized identities. Use $n=e_1\times e_2$.

For the norm on covectors induced by $X$, the operator norm of $dZ$ is one in (1), as some unit tangent direction maps into $n^\perp$ under $dX$. At a rank zero point it is zero. Connectedness therefore gives either rank zero everywhere or (1) everywhere. In the former case $Y,Z$ are constant, giving the stationary case or a translation with $h$ constant. In the latter the moving set is dense and $dh=0$ globally by continuity. The field $n$ is uniquely determined and $C^1$, because the map $v\mapsto v\times dX$ is injective with a $C^1$ left inverse, for instance its least squares inverse.

## The rotation field

Write $\eta=n\cdot dX$. From $d^2 Z=0$ we obtain $dn\wedge_\times dX=0$, using the cross product on coefficients. In an orthonormal tangent basis this says that $dn$ is tangent and the endomorphism $(dX)^{-1}dn$ has trace zero. From $d^2 C=0$ we obtain $d\eta=0$ and $dn\wedge\eta=0$ by resolving along and perpendicular to $n$.

At any point with $\eta\ne0$ we have $dn=v\eta$ for a tangent $v$ perpendicular to $n$. The identity $d\eta=0$ gives $\eta\wedge(v\cdot dX)=0$. Hence $v$ is a multiple of the nonzero tangential projection of $n$, so must vanish. On the open set $dn\ne0$, consequently, $n$ is a choice of surface normal, and $X$ is minimal by the trace equation. In particular
$$
                      T_{ij}=X_i\cdot n_j
$$
is everywhere symmetric and trace-free. It vanishes near a farthest point from a fixed center, since differentiating squared distance twice gives definite second form there.

Here is an elementary argument that this forces constancy, which avoids any extra regularity at a boundary of a minimal patch. On every sufficiently small oriented coordinate disk project $n$ orthogonally into a fixed plane, with orientation chosen so that the projection of the tangent plane of $X$ reverses orientation and has least singular value bounded below. Denote this two-coordinate map by $u$. Since a symmetric trace-free two-dimensional endomorphism has equal singular values and nonpositive determinant, on that disk for some constant $L$,
$$
                          |Du|^2\le L\det Du.                          \tag{2}
$$
Take Euclidean coordinate norms here. Suppose $n$ is constant on an open subset of the disk. Subtract that projected constant and rescale $u$ so $|u|\le 1/4$. This keeps (2). Put $r=|u|$, $\ell=\log(1/\sqrt{r^2+\epsilon^2})$, $0<\epsilon<1/4$. The smooth one-form in the target plane
$$
 \sigma=(\ell^{-1}-\log(1/\epsilon)^{-1})\,d\arg u
$$
extends at zero since the coefficient is smooth in $r^2$ and vanishes to second order. Its derivative is the area form divided by $(r^2+\epsilon^2)\ell^2$, and its norm is at most $2/(\sqrt{r^2+\epsilon^2}\,\ell)$. For $r\ge\epsilon$ the latter follows by dropping the subtracted constant. Below $\epsilon$ use
$\log(1/\epsilon)-\ell=\tfrac12\log(1+r^2/\epsilon^2)$.

For any smooth compactly supported real cutoff $\chi$, integration by parts gives
$$
 I=\int\frac{\chi^2 |Du|^2}{(r^2+\epsilon^2)\ell^2}
 \ \le\ L\int\chi^2 u^*(d\sigma)
 \ \le\ 4L\|D\chi\|_2 I^{1/2}.
$$
This uses only $C^1$ maps by local smooth approximation for fixed $\epsilon$. Hence $\log\ell$ has uniformly bounded Dirichlet energy on every concentric smaller disk. If $u$ also had a nonzero value, some such smaller disk would have both an open zero subset and an open subset with $r$ bounded below. The averages of $\log\ell$ on fixed positive-area pieces of these subsets would separate without bound, contradicting the Poincaré inequality. Thus $u=0$ everywhere in the disk, and so $dn=0$ there by tangency and injectivity of the projection on each tangent plane. The set of points near which $n$ is constant is now both open and closed, and is nonempty by the farthest point argument.

Finally integrate (1) with this constant $n$. The constants of integration contribute only translations. The other terms in $F_t$ give exactly
$$
           nn^T X+\cos\alpha\,(I-nn^T)X+\sin\alpha\, n\times X .
$$
This proves the assertion. In particular, obtaining a common exact metric by this one quadratic time dependence would give zero marked change regardless of the size of the local displacements.
