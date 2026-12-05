# A common foliation by convex horizontal circles determines the physical height difference

Let an annulus with $C^1$ Riemannian metric $g$ have a regular $C^2$ circle foliation $q=\mathrm{constant}$. Suppose that two $C^2$ isometric immersions $X_i$ send each of these **same material circles** to a regular, simply traversed convex planar curve in a horizontal plane. The vertical direction can be chosen separately for each immersion. Orient it so that the corresponding height $z_i(q)$ is strictly increasing, with $a_i=z_i'(q)>0$. Then $a_1=a_2$ on the annulus. In particular the physical height difference between any two of those material circles is the same in both realizations. The metric can depend on both material coordinates and have a nonzero mixed term.

## A single intrinsic scalar equation on each circle

Write $s=|\nabla_g q|$, let $T$ be a material unit tangent to the circle, and set $V=\nabla_gq/s$. Its signed geodesic curvature is $k_g=\langle\nabla_T T,V\rangle$. These functions and the arclength measure $d\ell$ are common. In realization $i$ the vertical component of $dX_i(V)$ is $a_i s$. Its horizontal part is perpendicular to the planar unit tangent $dX_i(T)$ and has length $\sqrt{1-a_i^2s^2}$. The actual planar acceleration is horizontal and perpendicular to that same tangent. Tangential projection gives the pointwise identity
$$
 |k_g|=|\kappa_i|\sqrt{1-a_i^2s^2},\qquad a_i s\le1,
$$
where $|\kappa_i|$ is the magnitude of the planar curvature of the realized leaf. The identity holds at vanishing curvature and at a vertical material conormal.

Suppose on one leaf that $0<a_1<a_2$. The first square root is strictly positive everywhere. At every point with $k_g\ne0$ the identity forces $|\kappa_2|>|\kappa_1|$. At the other points $|\kappa_1|=0$. There must be an open arc with $k_g\ne0$: otherwise the first position curve would have zero acceleration everywhere and could not close regularly. Consequently the second curve has strictly larger total absolute planar curvature. A simply traversed convex closed plane curve has total absolute curvature $2\pi$, including when its curvature vanishes on a set. This contradiction proves the claimed equality of height speeds. The same comparison shows more generally that different positive height speeds force a strict, identically ordered difference of total absolute turning for arbitrary regular closed planar leaves. Equal total absolute turning suffices in place of convexity.

Here is a reconstruction that also covers a leaf with a flat arc. Let $a_{\max}=1/\max s$ and set
$$
 F(b)=\int_{q=\mathrm{const}}\frac{|k_g|}{\sqrt{1-b^2s^2}}\,d\ell,
 \qquad 0\le b<a_{\max}.
$$
For an existing convex realization the physical speed is
$$
 a=\sup\bigl\{ b\in[0,a_{\max}):F(b)\le2\pi\bigr\}.
$$
If $a<a_{\max}$, the integrand is continuous through $b=a$ and $F(a)=2\pi$. The integral is strictly increasing for $b>0$ since $k_g$ is nonzero on an open arc. If $a=a_{\max}$, then for every $b<a$ the integrand is bounded pointwise by $|\kappa|$, so the supremum is again $a$. This argument also covers $k_g\equiv0$, in which case $a=a_{\max}$. When the actual planar curvature is positive everywhere, any single point where $k_g=0$ gives $a=1/s$ there. For a candidate annulus whose speed stays in a compact subinterval of $(0,a_{\max})$, the derivative
$$
 F'(b)=\int\frac{|k_g|\,b s^2}{(1-b^2s^2)^{3/2}}\,d\ell
$$
turns an independent bound on the scalar integral error into a bound on the speed error wherever a positive lower bound for $F'$ is available.

## Physical consequence for the moving bridges

If additionally $|\nabla_g z|<1$ on an entire connected open subannulus, both horizontal projections are local plane isometries of the same positive metric $g-dz^2$. In any projection chart their composition has orthogonal derivative. A plane local isometry is a single rigid motion on a connected chart: writing its derivative as an orthogonal frame, equality of the two mixed derivatives forces both derivatives of the frame angle to vanish. The rigid motions agree on overlapping charts and hence across that subannulus. The original positions there differ by a horizontal plane rigid motion and a constant vertical translation, with the selected signs of height.

For the true polar construction the source ends are registered at fixed shoulder arclength and fixed intrinsic polar radius. Their constant-height cuts are generally **different material sets** at different times. The actual formula $z=z(x,u)$ and the positive angular reparametrization preserve this freedom. Imposing one common collection of constant-height material leaves would force the equality of physical height budgets just proved. If an entire moving sphere, up to both pole limits, had such a common convex foliation, its total physical height would be invariant. The conclusion uses exact equality of the first fundamental forms. A single uniform relative tensor tolerance gives no direct control of the derivatives entering $k_g$. The result supplies a choice of coordinates and an intrinsic check for exact solutions; it gives no numerical exclusion at one part per million without separate derivative or compactness estimates. [Constant-height polar construction and the full signed-offset argument](R939-five-moving-analytic-waists-admit-a-closed-family-with-two-constant-height-convex-rims-and-certified-horizontal-support-through-the-whole-bridge.md)
