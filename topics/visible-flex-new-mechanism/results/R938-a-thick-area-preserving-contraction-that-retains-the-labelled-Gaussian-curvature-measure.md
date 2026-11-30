# A thick, equal-area deformation preserving the labelled Gaussian curvature measure of the original rounded strip

On the same initial surface and metric as the [direct strong turn](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md), there is a jointly $C^2$ family of embedded spheres $F_t$ for which
$$
 F_t^*(K_t\,dA_t)=F_0^*(K_0\,dA_0),\qquad
 |F_t(M)|=|F_0(M)|,\qquad
 \operatorname{reach} F_t(M)\ge .102,
$$
where vertical bars here mean surface area. The initial diameter is between $.988$ and $.993$. The same two actual cap labels give $\delta_{\rm mat}>.338$, and the images have $\delta_{\rm E}>.070$. These statements hold simultaneously. The first equality applies to every measurable labelled region, including its positive and negative curvature parts. In particular the negative curvature integral remains $.06\pi$, as determined in the [curvature calculation for the original family](R938-gaussian-curvature-distinguishes-both-complete-turns-under-every-material-registration.md).

## The axial and transverse changes

Use the original material sphere
$$
 h^2+p_\sigma(|u|-L/2)+p_\sigma(|y|-W)=R^2
$$
with $L=.78,\ W=.02,\ R=.105,\ \sigma=2^{-30}$. Here $p_\sigma$ is the original smoothed positive-part square. Its second derivative lies between zero and two. Let $T,N$ be the original planar tangent and normal with $T'=-kN,\ N'=kT$, $k=.03\alpha'$; the original radius in the turning zone is $.212$ before multiplication by $.03$. Keep $T,N$ at the original label $u$ at every time. For the clipped quintic $S$ of the original construction set
$$
 b(u)=1-S((|u|-.370)/.015),\quad
 j_t(u)=1-.9 S(t)b(u),\quad l_t=\int_{-.39}^{.39}j_t\,du=.78-.9(.755)S(t).
$$
The identity $\int b=.755$ follows from $S(1-x)=1-S(x)$. All the curvature lies inside $|u|<.343<.370$ and $j_t=1$ for $|u|\ge .385$. Thus $C_t' =j_tT$, $C_t(-.39)=C_0(-.39)$ defines a complete centre line with the original directions at its ends, physical curvature at most $.03/(.1\cdot.212)<1.42$ and total turn $.03\pi$.

Let $P$ be the perimeter of the single rounded planar section $h^2+p_\sigma(|z|)=R^2$. It is convex, contains the disk of radius $R$ and is contained in the disk of radius $R+\sigma$ by the hinge inequalities. Projection onto lines and integration of the projected widths give $2\pi R\le P\le2\pi(R+\sigma)$. Put
$$
 w_t=\frac{P(L-l_t)+2W(P+2L)}{2(P+2l_t)},\qquad
 Y_t(y)=y+(w_t-W)\{2S((y+W)/(2W))-1\}.
$$
Here $w_t\ge W$. The derivative $Y_t'\ge1$, and for $|y|\ge W$ the map is the translation $y\mapsto y+\operatorname{sgn}(y)(w_t-W)$. It maps the entire material interval $[-W,W]$ onto $[-w_t,w_t]$, with the correct two derivatives at each junction. In ambient coordinate order $x,y,z$ the surface is
$$
 F_t(u,y,h)=(C_t(u)+hN(u),\,Y_t(y)),
$$
where the planar expression occupies the $xz$ coordinates. At $t=0$ this is precisely the original initial map. For the finite expression the center correction can be obtained by integrating $(j_t-1)$ times the very same stored initial polynomial velocity; no replacement initial polynomial is needed.

## Every labelled curvature integral and the full area

On the central shell $|u|<L/2$, use $p$ for the original arclength of the transverse rounded stadium. In each curved side $|y|>W$ the $y$ change is a translation. The first form on that side is
$$
 (j_t+k h(p))^2du^2+dp^2,\qquad j_t+k h>.1-.03R/.212>0 .
$$
Its Gaussian curvature times the area density is $-\partial_{pp}(j_t+kh)=-k h_{pp}$, independent of time. On the remainder of the central shell $h=\pm R$ and extrusion in the $y$ direction makes the Gaussian curvature identically zero. Beyond either axial end the curve is straight and all cap regions with $|y|>W$ move by rigid translations. The parts of an end cap over $|y|<W$ are also straight extrusions in $y$. This exhausts the sphere up to their common smooth boundaries and establishes the labelled curvature identity.

For the area of the complete shell at length $l$ and material half-width replaced by $w$, let $A_{00}$ denote the combined area of the four corner regions $|u|>L/2,|y|>W$. Each is rigid in its own end frame and the combined area is independent of $l,w$. In the central curved transverse sides the area integral is $lP$: these arcs make one copy of the simple section of perimeter $P$ and their integrated height is zero by reflection. The two central flat faces have combined area $4wl$ because their terms $+kR$ and $-kR$ cancel. The two straight extruded end strips have combined area $2wP$, by interchanging the two coordinates in the single rounded section. Thus
$$
 A(l,w)=A_{00}+P(l+2w)+4wl .
$$
The displayed $w_t$ solves $A(l_t,w_t)=A(L,W)$ exactly. In particular the full area is constant even through the entire duration of the deformation. On a given subregion the area form itself may change.

## Thickness, material displacement and image displacement

Use physical arclength on the centre line, with origin at its midpoint. In these coordinates the image is the same smooth rounded rectangular-strip construction with axial length $l_t$, half-width $w_t$, and rounding radius $R$. Outside the ends $j_t=1$, so the excess axial coordinate entering $p_\sigma$ is exactly $|u|-.39$. The curvature is nonnegative, its bound is stronger than the previous $1/.212$ and the symmetric end tangents have nonnegative inner product with every inward chord (in fact the total turn is below $.1$). The support-line and endpoint-cone proof of the [complete chart and rounded normal balls](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md) therefore applies to the shortened centre segment and its product with $[-w_t,w_t]$. On chords of length $d\le .001$ the segment joining the endpoints lies at distance below $.106$ from this product, its defining Hessian has norm at most two and its gradient has norm at least $2R-2\sqrt2\,\sigma$. This gives both ordered balls at $.102$. On longer chords $w_t\le w_1<.314$: monotonicity follows by differentiating the area identity and the final bound uses $l_1=.1005$ and $.659<P<.661$. All diameters are therefore below $\sqrt{.78^2+.628^2}+2(R+\sqrt2\,\sigma)<1.23$. The earlier comparison with the unsmoothed offset yields directly
$$
 2(.102)|n_x\cdot(y-x)|\le (.102/R)(d+4\sigma)^2
                      +.204(4\sigma+28\sigma d)
 <.972d^2+20\sigma<d^2
$$
for $.001\le d<1.23$. The nearest point comparison proves the asserted reach and the global normal chart gives an embedding in every phase.

Take the two original opposite axial cap tips, $h=y=0$ and $|u|=L/2+d_\sigma$ with $p_\sigma(d_\sigma)=R^2$. Their initial distance exceeds $(L+2R)\cos(.03\pi/2)>.988$ and their terminal distance is at most $l_1+2(R+\sigma)<.311$. Consequently every rigid registration, with either determinant, has maximum labelled error greater than $(.988-.311)/2>.338$. For the image comparison the entire terminal shell lies within $R+\sqrt2\,\sigma$ of the product plate, so
$$
 D_1\le\sqrt{.1005^2+.628^2}+2(R+\sqrt2\,\sigma)<.847 .
$$
It follows that $\delta_{\rm E}\ge (D_0-D_1)/2>.070$. The terminal diameter estimate uses the entire opposite shell and remains valid irrespective of the material registration. The original bound $D_0<.993$ gives the required scales for both material displacement and reach.

## The first form and the actual repair space

The analytic initial metric is unchanged. At a point on a central plane face with $b(u)=1$, the axial length coefficient changes from $1+kh$ to $.1+kh$ at the terminal time. On that face the two labels $(u,\pm W,R)$ have initial intrinsic distance exactly $2W$ along a straight segment, and final Euclidean separation $2w_1$. Thus a near-isometry fixing that whole terminal face is impossible. If the initial map is retained, any terminal correction with uniform amplitude $e$ must satisfy $e\ge w_1-W\sqrt{1+\eta}$ for operator error $\eta$. This explains why the actual spatial solve releases both sides of the flat face as well as every cap and allows large physical motion. The uncorrected analytic family gives the claimed physical inequalities and the curvature-measure and area equalities. Equal first forms, uniform convergence and thickness after arbitrary spatial corrections require further work.
