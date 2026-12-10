# One literal closed reference from angular development and the signed lid

The [single physical layer](../notes/2026-12-10-one-turn-adapted-physical-cap-on-the-rolling-mouth-removes-the-missed-focal-excess.md) uses a trigonometric trace at the end of a physical development. A small angular derivative residual would not by itself identify the two spatial jets. Here is a finite representation in which equality of those jets is an identity even before passing to a limit.

Use the true symmetric planar waist $\gamma(\phi)$ with its circular sector and material angle; take the horizontal center of the waist as origin. Let $\Pi$ be the same linear periodic interpolation of angular nodal vectors used in the lid, including its symmetry projection and its real Nyquist convention. The belt starts at height $z_0>0$ with vertical tangent. On a partition of physical meridional length $s$, including the two ends $0,S$ and all cell junctions, store three Fourier traces at each node:
$$
 \Pi X,\quad \Pi V,\quad \Pi(aN_{\rm in}),
$$
where the last quantity is the projection **after** multiplication. Use the prescribed value zero at entry, and $a=m^2/k$ at the terminal parabolic latitude, with $k$ the circumferential curvature and $m$ the mixed curvature there. At entry prescribe $\Pi(\gamma,z_0)$ and the exact constant vertical tangent.

Take the componentwise quintic Hermite interpolant $U$ in $s$. Fix any $0<\ell<S$. With $\chi(v)=(1-10v^3+15v^4-6v^5)$ on $[0,1]$ and zero above 1, use
$$
 B(s,\phi)=U(s,\phi)+\chi(s/\ell)\big((\gamma(\phi),z_0)-\Pi(\gamma,z_0)(\phi)\big).
$$
Thus the literal arc is restored on the cylinder, not replaced by a finite harmonic curve. At $s=0$ the correction has zero first and second meridional derivatives. At $S$ it vanishes with both derivatives. The construction works equally if the higher angular traces are obtained by a different linear fit, as long as exactly the same three end functions enter the lift.

Write $y=1-(s-S)/L$ in the disk and put $D=(U(S),-L U_s(S),L^2U_{ss}(S))$. In each Fourier mode add the three terminal jets of $D$ minus those of the Cartesian pole polynomial to that polynomial, using the outer basis with $p=\max(3,|m|)$,
$$
 y^p\big(1+p(1-y)+p(p+1)(1-y)^2/2,\;
              -(1-y)-p(1-y)^2,\;(1-y)^2/2\big).
$$
Its value, first derivative and second derivative at 1 form the identity matrix. Free corrections vanish with two derivatives at 1 and are $O(y^3)$ at zero with the same order after angular differentiation and the corresponding reduced orders for radial derivatives. These conditions hold for the clamped quintic radial splines and $C^2$ angular splines in the physical solver.

The polar chart $u=y\cos\phi,v=y\sin\phi$ takes these remainders to $C^2$ functions with zero two-jet: each Cartesian derivative costs at most one factor $1/y$, so the second derivatives are $O(y)$ and tend to zero. At the outer seam the three identities in $s$ give all six derivatives of total order at most two by angular differentiation. The same argument applies at the planar cylinder and all intermediate knots. Reflection across the waist therefore gives a single $C^2$ map on a closed sphere; it is a regular map when the polar affine part has rank two and all nonpolar cross products are nonzero.

This is a representation result, not a transfer of curvature or isometry from the sampled frames. For example, if $e_j$ bounds the angular error of $\Pi(\gamma,z_0)$ through order $j$, the correction in a derivative with $i$ meridional and $j$ angular differentiations is bounded by $\ell^{-i}\|\chi^{(i)}\|_\infty e_j$. One must actually price the Hermite and correction terms, the entire cap, and the rolling geometry. One must also choose the same physical length scale in the radial target before making a whole-surface comparison.
