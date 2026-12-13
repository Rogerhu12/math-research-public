# R3202. A singular transverse force requires a curved asymptotic arc of zero mean curvature

**Correction and replacement theorem for R3154.** In the setting of R3114 with strict support on $K$, failure of strict descent has the following alternative at an obstructing frame.

1. A positive-area family of the straight $K$ to $I_\sigma$ rays of R3154 occurs, for at least one sign.
2. There is a nonconstant open arc contained in $K$, tangent throughout to one of the two active lines. Both normal curvatures on the active lines vanish along it. Its geodesic curvature in the moving surface is nowhere zero.

The second case has zero mean curvature and nonpositive Gaussian curvature throughout the arc. The alternative holds also with the chamber support of R3190. The positive-area assertion alone remains open. In R3158 the Jacobi conclusion applies in case 1. In R3186 it suffices to exclude case 2 on each limiting pair in addition to its intrinsic and support tests. The intrinsic resultant alone was only used on a positive-area family of rays.

## Why a term survives

Use the simultaneous coordinates, speeds $a,b$, measures $m,n$ and connection coefficients $k_u,k_v$ of R2942. In R3154 the proof up through
$$
 \partial_s(am_{\rm sing})=0,\qquad \partial_r(bn_{\rm sing})=0
$$
is valid. Mutual singularity gives $h_{uu}m_{\rm sing}=h_{vv}n_{\rm sing}=0$ by the undifferentiated normal equation. It does **not** give $k_u m_{\rm sing}=0$. In the equation $\partial_r(bn)=k_u m$ the derivative of the area density can charge the singular support of $m$.

For instance on a planar annulus in coordinates $(s,r)=(\theta,r)$ take the circumferential and outward radial unit fields. Then $a=1/r$, $b=1$, $k_u=-1/r$, $k_v=0$. The measures
$$
 m=d\theta\,\delta_{r_0},\qquad n=r_0^{-1}{\bf1}_{r<r_0}\,d\theta\,dr
$$
satisfy the local equilibrium equations. For $0<E<1$, $\lambda=1+E,\ \mu=1-E$, take the reference
$$
 g=dr^2/\mu+(r/\sqrt\lambda+c(r-r_0)^2)^2 d\theta^2,\qquad c>0.
$$
On a sufficiently narrow annulus this is induced by a surface of revolution since the radial function has derivative of absolute value less than $1/\sqrt\mu$. The upper angular contact occurs exactly at the middle circle and the lower radial contact everywhere. This is a local example of the jump, without any conclusion about global equilibrium on a sphere.

## Vanishing of the other normal curvature

Suppose $k_u m_{\rm sing}$ is nonzero somewhere. Interchange the fields if required. Shrink the box about a point of its support and orient $v$ so $k_u\ge c_0>0$. On this box
$$
 a m_{\rm sing}=ds\,d\tau(r)
$$
with $\tau$ a nonzero positive singular measure. The corresponding divergence on the support of this mass is in $K$: its $v$ component is $k_u m$ and the common divergence vanishes off $K$. More explicitly the $v$ component of the divergence of the positive stress is exactly $k_u m$, with no derivative of $m$ in this component. Hence for each interior $r_0\in\operatorname{supp}\tau$ the horizontal arc at $r_0$ is in $K$ and $h_{uu}=0$ on it.

Assume $|h_{vv}|$ is bounded below on a smaller box about a point on such an arc. Choose the normal so that $h_{vv}>c_1>0$ there. The equation $\partial_r(bn)=k_u m$ gives, on a fixed shorter horizontal interval $J$ and on one side of $r_0$,
$$
 n\ \ge c_2\,ds\,dr,\qquad c_2>0 .
$$
To see this for an atom use the jump at $r_0$ and the interval just above it. Otherwise take a compact interval of positive $\tau$ mass strictly below $r_0$ in the box and work above it. If there is mass only above $r_0$, choose a support label in the box above $r_0$ with positive mass below that label. Such a choice always exists for a non-atomic accumulation from above, and any atom there can itself be used. Relabel the chosen horizontal arc $r_0$. For a formal verification test with each nonnegative smooth function of $s$ supported in $J$. The projection of $bn$ has a nonnegative nondecreasing density and its increase is bounded below by a positive constant times the selected transverse mass times the integral of the test function. This proves the measure inequality on $J\times(r_0,r_0+\delta)$.

By the normal equation $h_{uu}m=h_{vv}n$ we now have $h_{uu}\ge0$ throughout this strip and $h_{uu} m_{\rm ac}\ge c_1 c_2\,ds\,dr$, writing $m_{\rm ac}$ here for the area-absolutely continuous measure. Yet for $r>r_0$,
$$
 0\le\int_J h_{uu}(s,r)\,\frac{ds}{a(s,r)}\le C(r-r_0).
$$
Indeed on each horizontal side of the rectangle this integral is minus the integral of $u\cdot dN$ for the physical unit field $u$ and the physical unit normal $N$. On the bottom it vanishes. The two vertical sides contribute $O(r-r_0)$ and the integral around the rectangle is the integral of $\sum_i du_i\wedge dN_i$, bounded by a constant times its area. Stokes here follows by $C^1$ approximation of both maps. This estimate needs no differentiability of the second form.

Cauchy–Schwarz now gives $\int_J dm_{\rm ac}/(ds\,dr)\,ds\ge c_3/(r-r_0)$ for almost every such $r$: apply it to the square roots of $h_{uu}$ and of the density. This contradicts local finiteness. Thus $h_{vv}=0$ along the original horizontal arc, proving case 2.

## The remaining alternative

If no such arc occurs, both singular curvature forces vanish. The singular parts then separately have zero divergence in every double box by the two time derivatives above, the two curvature forces and the normal equation. Away from $K\cup I$ use the product decomposition of R3114. This gives exactly the absolutely continuous restriction needed in R3154. Its cutting of rays, graph estimate and integral contradiction, or the chamber version of the integral, now prove case 1. The argument works unchanged for R3186's exact limiting marks because it only requires the two simple orthogonal lines of class $C^1$ near $K$, the signed equilibrium, and a $C^2$ immersion. In particular a sufficient additional test for R3186 is that the zero mean curvature locus in $K$ contain no nonconstant arc.
