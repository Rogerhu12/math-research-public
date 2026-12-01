# The area required of an arbitrary initial image at the cubic-compatible quartic width

Let $X_\ell(z,p)=(\ell\sqrt{P(z)}\cos p,\ell\sqrt{P(z)}\sin p,z)$ where $P=(1-z^2)(b+(1-b)z^2)$, $x=\ell^2$ and $0<b<1/2$. Write $g_\ell=dX_\ell^\top dX_\ell$. The [all-width cubic result](R935-a-linear-horizontal-bearing-equation-and-the-cubic-over-all-meridian-widths.md) and its public enclosure select a unique possible positive width for the specified smooth twofold first velocity at the exact isolated ground $b_*$. The curvature test at that particular middle image previously used the diameter of the middle itself. Here the initial image may occur at either end of the family or elsewhere and may be nonrotational.

Suppose the initial image is an embedded $C^2$ sphere of actual diameter $D_0$ and satisfies $h_0\succeq(1-\eta)g_\ell$. Operator relative error at most $\eta$ suffices. In a $g_\ell$-orthonormal frame, bounding each of the three independent Gram components by $10^{-6}$ gives the safe choice $\eta=2\cdot10^{-6}$ by the row-sum bound. Then $A(h_0)\ge(1-\eta)A(g_\ell)$. If its reach is at least $D_0/10$, the two-sided tube volume and the isodiametric inequality, already used in the two-annulus comparison, give
$$
 2rA(h_0)+8\pi r^3/3\le \pi(D_0+2r)^3/6
 \quad (0<r<D_0/10).
$$
The normal parametrization is injective in this open tube and the quadratic coefficient in its Jacobian integrates to $4\pi$ by Gauss–Bonnet. Passing to $r=D_0/10$ gives $A(h_0)\le(107\pi/75)D_0^2$.

If the same path contains the exact image $X_\ell$, its equatorial meridional principal curvature has magnitude $\ell(1-2b)/\sqrt b$. The common reach requirement at that time gives $D_0^2\le100b/[x(1-2b)^2]$. Direct integration of the actual meridian gives
$$
 A(g_\ell)/(2\pi)=\int_{-1}^1 \sqrt{xP(z)+x^2P'(z)^2/4}\,dz.
$$
Thus a necessary condition involving no unobserved initial diameter is
$$
 2(1-\eta)\int_{-1}^1 \sqrt{xP+x^2P'^2/4}\,dz
 \ \le\ {107\over75}\,{100b\over x(1-2b)^2}.                 \tag{1}
$$
This compares the initial area with the reach at a specified, possibly different, image. A diameter lower bound obtained from some other time has not been substituted for $D_0$.

Here is a rational test over the full returned root rectangle. Let $x_0$ be the recorded lower endpoint for the squared width and $b_-\le b\le b_+$ the recorded ground enclosure. On $0\le l\le z\le r\le1$, use
$$
 P\ge (1-r^2)[b_-+(1-b_-)l^2],\qquad
 |P'|\ge 2l\,\mathrm{dist}\big(0,[1-2b_+-2(1-b_+)r^2,\ 1-2b_--2(1-b_-)l^2]\big).
$$
Both inequalities follow by monotonicity of the two factors. Each integrand increases with $x$. A rational lower square root on every cell and symmetry about zero yield a lower bound for the left of (1). The right is bounded above by replacing $x$ by $x_0$ and $b$ by $b_+$. The accompanying short public computation records the exact two sides and their signed difference.

A strict reversal of (1) rules out every initial image meeting the stated area tolerance and reach on a path containing this exact middle at the cubic-compatible width. The third-order obstruction at all other widths concerns the differentiability and first velocity specified in the all-width result. Neither part supplies a quantitative obstruction for paths merely close to that middle in their first metric or for other initial modes. The previously measured binary width-selected embeddings have their own frozen metrics and continue separately.
