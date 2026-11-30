# R937. The normal image next to a genuinely folded circular disk

This gives a necessary condition on an exact rotational material adjacent to a prescribed developable disk. It also applies to a surface containing only an open portion of that disk near its outer circle. The rest of the disk in the argument is a geometric extension of the prescribed portion. No change of the actual closed surface is needed.

## Data at the circle

In spatial coordinates write the prescribed disk as
$$
Y(x,y)=(C(x),y,B(x)),\quad x^2+y^2\le R^2,\qquad
(C',B')=(\cos\gamma,\sin\gamma),\quad C(0)=0.
$$
Assume $|\gamma|\le b<\pi/2$, $\gamma'$ has one weak sign, and the prescribed disk is $C^2$. A constant vertical translation is immaterial. Write $\ell=\sup\gamma-\inf\gamma<\pi$. The entire set of upward normals of the boundary is contained in a single great-circle arc of length $\ell$. Both unequal fold amplitudes and any planar sectors are allowed.

Use the actual outward radial distance $s$ after removing the radial twist by its primitive. Suppose the proposed $C^2$ extension has exact metric $ds^2+D(s)^2d\theta^2$ on $[0,s_1]\times S^1$, with $D(0)=R$, $D'(0)=1$, and the full outward disk traces at $s=0$. Assume $D$ is $C^2$, $D>0$ and $K=-D''/D>0$ on $0<s\le s_1$. The outward meridian at $s=0$ is the image of the outward unit vector of the developed flat disk. The angle parameter at this circle is its original material polar angle, up to a common shift or reversal.

Suppose both absolute principal curvatures are at most $1/r$, as necessary at an embedded surface of reach $r$. Set $q=R(1-\cos b)$ and suppose
$$
q+s_1<R,\qquad b+s_1/r+\arcsin((q+s_1)/R)<\pi/2 .
$$
For every $0<s<s_1$ such that
$$
s+q<r\,[\sin(b+s_1/r)-\sin b],
$$
one must have
$$
2\pi[1-D'(s)]\ \le\ 2\ell\sin(s/r)+2\pi[1-\cos(s/r)].                 \tag{1}
$$
For a single contiguous material arc $I$, replace $2\pi$ on the left by the length of $I$ in radians and $\ell$ on the right by the range of $\gamma(R\cos\theta)$ on $I$.

## The horizontal disk on which the normals are counted

Let $P$ be horizontal projection, $E=(\cos\theta,\sin\theta,0)$ and $T=(-\sin\theta,\cos\theta,0)$. At the hard circle the horizontal position lies within $q$ of $RE$, its length is at most $R$, and the two spatial unit tangents are within angle $b$ of $E,T$, respectively. These statements follow directly from the disk formula and $\cos b\le C'\le1$. In the warped metric the outward unit meridian and the unit latitude tangent are both parallel along each meridian. Their ambient derivatives along it have length at most $1/r$ by the normal-curvature bound. The upward normal obeys the same speed bound and continues with positive vertical component through the whole strip.

At $s'\le s_1$, the polar angle of $P Y$ differs from its original material angle by at most $\arcsin((q+s')/R)$, since $|P Y-RE|\le q+s'$. The spatial unit latitude tangent has angle less than $\pi/2$ to the *current* horizontal azimuthal direction. Consequently the projected latitude is a positive polar graph of degree one. At fixed projected azimuth its radius increases strictly with $s'$: the orientation determinant of the two horizontal tangents is positive, and the angular derivative at fixed $s'$ is positive. The known disk and this whole strip therefore form one graph on the enclosed horizontal domain. The hard disk itself is a graph since $C'>0$, with a star-shaped projected boundary by the same angular test at zero. The common hard traces glue the graphs in $C^2$.

At the outer latitude the radial component against the *initial* $E$ is at least
$$
R-q+\int_0^{s_1}\cos(b+u/r)\,du
=R-q+r[\sin(b+s_1/r)-\sin b].
$$
Every projected point through $s$ has radius at most $R+s$. Hence a full horizontal **round disk** inside the graph domain contains all of the narrower strip and the prescribed disk. This extra width justifies using straight planar segments between any two points in the narrower strip.

On that round disk the graph Hessian has one weak sign. It is definite on the connected positive-curvature part of the full annulus. If the prescribed disk has nonzero second form, such a boundary point exists on its outer circle, since that circle attains each $x$ in $[-R,R]$. Continuity there selects the same sign as the semidefinite cylindrical disk. A planar disk admits either sign. If two distinct interior points of the narrower positive-curvature strip had the same upward normal, their graph gradients would agree. Integrating the Hessian along the straight segment joining them would give zero derivative difference in the segment direction. The integrand has one sign everywhere and is strictly of that sign near a positive-curvature endpoint, a contradiction. This proves the required injectivity even where the entire physical cap includes unrelated marks beyond the prescribed open collar.

## Spherical area

The upward Gauss map on the narrower positive-curvature strip is $C^1$, injective there, and has Jacobian $K$. Its spherical area is consequently the integral of $K\,dA$, namely $2\pi[1-D'(s)]$. On each meridian its normal moves a spherical distance at most $s/r$ from its hard value. The $a$-neighborhood of a great-circle arc of length $\ell<\pi$, for $0<a<\pi/2$, has area at most $2\ell\sin a+2\pi(1-\cos a)$. In longitude and latitude the part whose nearest foot is internal has area $2\ell\sin a$; the two end semicaps contribute the second term. Applying this to the hard arc proves (1), also after restricting the material angle to $I$. Boundaries have area zero.

A violation with directed bounds would rule out the specified exact metric, prescribed hard circle and curvature radius together. For an approximate metric measured only by three zeroth-order Gram inequalities, its curvature area and $D'(s)$ need further control. No numerical exclusion of the R937 metric is asserted here.
