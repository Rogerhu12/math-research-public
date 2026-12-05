# A centerline ball controls the true normal to a nonplanar section and its whole two-sided tube

**Proved.** Let $C$ be a compact embedded $C^2$ arc of positive speed, including its endpoints, with reach at least $\mathcal R>0$. For a regular interior center $x$, write $T$ for its unit tangent. Consider an arbitrary world point $y=x+b n+zT$, where $n\perp T$, $|n|=1$ and $b>0$. Put
$$
 d_*=\sqrt{b^2+z^2},\quad L=\sqrt{(\mathcal R-b)^2+z^2},\quad
 w=\frac{(\mathcal R-b)n-zT}{L}.
$$
If $d_*<\mathcal R$ and $0<L<\mathcal R$, the actual distance $D$ from $y$ to $C$ and the true unit direction $\xi$ from the nearest foot to $y$ satisfy
$$
 0<\mathcal R-L\le D\le d_*,\qquad
 \xi\cdot w\ \ge\ q:=\frac{\mathcal R b-b^2-z^2}{L d_*}.                 \tag{1}
$$
The same conclusion applies with any admitted endpoint unit normal $n$, taking $b n$ as the component of $y-x$ along that vector and replacing $zT$ by any perpendicular remainder of norm $|z|$. At an endpoint the normal directions form the full closed hemisphere with nonnegative scalar product with the outward endpoint tangent.

Indeed the open ball with center $x+\mathcal R n$ and radius $\mathcal R$ misses the whole arc, by its reach and the admitted normal direction. One may first take every smaller radius and pass to the limit. The point $x$ and this empty ball give the two distance bounds. The true nearest foot is $y-D\xi$ and lies outside the same ball. Squaring its distance to the center yields
$$
 w\cdot\xi\ge\frac{\mathcal R^2-L^2-D^2}{2LD}.
$$
Because $\mathcal R^2-L^2>0$, this is decreasing in $D$. Substituting $d_*$ proves (1). In particular, for any unit $N$, put $b_0=N\cdot w$. When $q>0$, $b_0>0$ and $b_0^2+q^2>1$, the actual normal component admits the strict lower bound
$$
 N\cdot \xi\ \ge\ b_0q-\sqrt{(1-b_0^2)(1-q^2)}>0.                      \tag{2}
$$
This follows by minimizing over the unit spherical cap $\xi\cdot w\ge q$. The full cap estimate still applies when the closest point on $C$ is an endpoint.

## Closing every normal fiber of the surface

Let $Y$ be a connected closed oriented $C^2$ immersed sphere and let $N$ be its chosen normal. Suppose $r$ is strictly below its minimum principal radius in absolute value. For each $y=Y(p)+dN(p)$ with $|d|\le r$, suppose one has proved $0<\operatorname{dist}(y,C)<\mathcal R$ and $N(p)\cdot\nabla\operatorname{dist}(y,C)>0$. Formulae (1) and (2) give one sufficient set of pointwise tests. On a known end cap these two conditions may instead be checked using its exact spherical or meridional description, including all points where the nearest center is the end of the arc. Then $Y$ has a whole two-sided normal tube of radius $r$.

To see this without assuming twice differentiability of the endpoint transition, choose $0<a<\mathcal R$ and let $S_a$ be the boundary $\operatorname{dist}(\,\cdot\,,C)=a$. Each interior center has its full unit normal circle. At each endpoint the admitted normal vectors fill the outward unit hemisphere, with its boundary glued along the limiting circle. At distances between zero and $\mathcal R$ the nearest center is unique and continuous, and each such normal ray keeps its nearest center. These statements follow from positive reach, or by taking the unique closest point continuously along any shorter normal segment. The resulting $S_a$ is a topological sphere. The map that takes a point $y$ to $x+a\xi$ on $S_a$, where $x$ is its nearest center and $\xi=(y-x)/|y-x|$, is continuous across the two hemisphere seams. The unit field on this reference sphere is continuous there. The radial coordinates $(x+a\xi,D)$ and inverse $x+D\xi$ are continuous throughout the punctured tube.

At each signed level the material map $Y_d$ is locally embedded and has normal $N$. At any intersection with a reference ray, take a local $C^1$ defining function of its image with gradient $N$ at the intersection. The derivative of this function along the ray is strictly positive. The nearby rays vary continuously in direction and position. Monotonicity and the intermediate value theorem therefore provide for each nearby ray exactly one nearby point of this local material sheet, with continuously varying height. This proves that its map onto $S_a$ is a local homeomorphism everywhere, including at an endpoint seam. Compactness gives a covering and connectedness plus simple connectedness of $S_a$ gives one sheet. Holding a single reference ray fixed, the derivative of its occupied height with respect to $d$ is $1/(N\cdot\xi)>0$: differentiate the local intersection and annihilate the material tangent variation with $N$. All the signed surfaces therefore meet every ray in strict order. The full normal map is injective on the closed $d$ interval and any nearest segment of length less than $r$ is unique.

For the [finite nonplanar latitude family](R939-two-finite-rotations-give-nonplanar-closed-material-latitudes-and-reduce-one-complete-sphere-metric-to-six-spatial-velocities.md), the relevant arc is the actual developed center up to the beginning of its two caps. If $C'=Rp$ and $R'=R[\omega]_\times$, its curvature is $|p\times(p'+\omega\times p)|/|p|^3$. The coordinates at a section are taken from the **actual** vector $Q+dN_{\rm body}$ and the tangent $p/|p|$. At a cap pole a direct spherical normal-cone test replaces the interior section formula. Applying these conclusions to one particular movie requires a common centerline reach bound, an immersion-curvature bound and the full signed tests through every time. The theorem provides no such numerical values for the currently retained 171 coefficients. [Comparison via signed distance to another surface](R939-the-signed-distance-to-any-tubular-comparison-surface-transfers-a-full-normal-tube-from-height-angle-and-actual-curvature.md)
