# Exact nonlinear propagation and collision of supported waves on a ruled waist

**Proved, on the two-boundary annulus specified below.** Use a rotational background $dr^2+b(r)^2d\theta^2$, $b>0$, $p=b_r$, $a=\sqrt{1-p^2}>0$, $d\tau/dr=a/b^2$, $P=-b^3p_r/a^4$, $\gamma=pa/b$. Let $h$ be a second fundamental form in its orthonormal Fermi frame, with entries $L,M,N$, and put
$$
 B=abN-a^2,\qquad Q=b^2M,\qquad W=(PB^2+Q^2)/(a^2+B).
$$
These are finite-amplitude variables, with $B=Q=0$ on the rotational reference. As long as $a^2+B\ne0$, the full Gauss--Codazzi equations are equivalent to
$$
 B_\tau=Q_\theta+\gamma W,\qquad Q_\tau=-P B_\theta+W_\theta .
$$
Indeed Gauss $LN-M^2=Pa^4/b^4$ gives $L=(a/b^3)(Pa^2-PB+W)$. Codazzi is $(b^2M)_r=bL_\theta,\ (bN)_r=M_\theta+pL$, and $(a^2)_\tau=2P\gamma a^2$. Substitution proves both identities. The difference tensor relative to the rotational form has determinant $-a^2 W/b^4$.

Take $P=-J^2<0$ constant. This is a true rotational negative-curvature belt, since $b_\tau=pb^2/a,\ p_\tau=J^2a^3/b$ reconstruct it. The exact simple waves $Q=\pm JB,\ B=f(\theta\pm J\tau)$ solve the nonlinear system for any smooth angular profile with nonvanishing denominator. Each has rank-one shape difference on its nonzero set. An interaction can have rank two. Define
$$
 r_\pm=(Q\pm J a^2)/(a^2+B).
$$
Straight substitution gives
$$
 (\partial_\tau-r_\mp\partial_\theta)r_\pm
       =\gamma r_\mp(J^2-r_\pm^2).
$$
In particular $r_+=J$ and $r_-=-J$ each propagate exactly along their respective characteristics, including when the opposite signed family is present.

## A real closed planar waist and its outgoing packets

For specificity take $J=1,\ b(0)=1,\ p(0)=0$. Then $b=\sec\tau,\ a=(1+\sin^2\tau)^{-1/2}$ on a fixed interval around zero. Choose a nonzero $\pi$-periodic smooth function $f$ supported in one arc of width $<.1$ per $\pi$-period, with integral zero per period. On $\tau=0$ take $Q=0,\ B=t f$ for $t$ in a sufficiently small interval about zero. The waist has unit speed, geodesic curvature zero, normal curvature $1+t f>0$, and mixed form zero. It is realized by a convex planar closed curve: write its tangent angle as $\theta+t\int_0^\theta f$. This angle increases by exactly $\pi$ under $\theta\mapsto\theta+\pi$, so the tangents cancel in pairs over the full circle. In a plane transverse to the radial direction fix its position and oriented tangent frame at a point preceding the first active arc. This gives exact, periodic Euclidean position and Darboux frame, with vertical radial conormal.

The displayed $r_\pm$ system is a diagonal, strictly hyperbolic smooth system near the reference constants $+1,-1$; the variable change has a smooth inverse since $r_+-r_-$ stays positive. Its smooth solutions exist uniformly on $|\tau|\le .2$ for sufficiently small $t$ by the local energy theorem and continuous dependence about the constant solution on this compact interval. Integrating Gauss--Weingarten from the physical waist yields a single-valued immersion: the connection is flat and the affine period is identity on the waist. Uniform $C^1$ closeness to the compact reference annulus gives embedding. There is an open common material grip in a diamond over an initially fixed waist arc, by finite propagation followed by frame integration there. At the waist the determinant of the shape difference is strictly positive wherever $t f\ne0$. Moreover the central curve is the unique minimum-$K$ circle because $K=-a^4/b^4$ attains its strict minimum at zero. Its curvature is constant for $t=0$ and nonconstant for $t\ne0$, proving genuine unlabelled noncongruence. Since $b,a^2$ are even and $\gamma$ odd, uniqueness gives $B(-\tau)=B(\tau),Q(-\tau)=-Q(\tau)$. The geometry is the actual Schwarz reflection of either side in the plane of the waist.

For small $t$, the two characteristic speeds stay uniformly close to $+1,-1$. At time $\tau=.2$ the two exceptional supports of $r_+-1$ and $r_-+1$ lie in arbitrarily small enlargements of the initial support arcs shifted by $+.2$ and $-.2$ respectively: the zero states propagate by the scalar right hand sides of the diagonal equations, and the characteristic displacements are uniformly close to their background translations. The enlarged arcs are disjoint since their widths are $<.1$ and their translates are $\pi$-periodic. This remains true on a short open time interval. At every point there, at least one of $Q=B,\ Q=-B$ holds, hence $W=0$ identically. The outgoing portions are *exact* noninteracting simple waves on this interval, with profiles determined by the nonlinear interaction near the waist. This distinguishes the cell from superposition of linearized solutions. It supplies a true reflection waist and wave packets with compact angular supports. Its two transverse ends remain open; neither a macroscopic closed-surface stroke nor a compactly supported bend of the full hyperboloid follows.
