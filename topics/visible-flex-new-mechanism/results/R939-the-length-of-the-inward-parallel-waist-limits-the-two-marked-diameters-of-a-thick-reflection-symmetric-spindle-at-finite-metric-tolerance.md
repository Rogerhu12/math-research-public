# The inward parallel of a reflected waist bounds its two marked diameters

**Proved.** In the elliptic-cap reference with waist radius $\tau=1.8639196667260056$, the two orthogonal diameters of the material waist cannot by themselves certify the required material amplitude. This holds at the requested one-ppm tolerance, for arbitrary free cap and bridge geometry satisfying the symmetries below. A separate exact-metric estimate is substantially stronger for its present hyperbolic waist. These results constrain the specified witnesses. Material points elsewhere on the surface can give a larger amplitude.

## A finite-tolerance bound independent of Gaussian curvature

Let a closed $C^2$ embedded sphere of reach at least $r>0$ carry an embedded regular waist circle $\gamma$ lying in a reflection plane. Assume its surface normal is horizontal along this plane, so the surface normals there are the planar normals of the waist. Suppose the waist is invariant under rotation through $\pi$ about its center and under reflection in two perpendicular axes through that center. On each axis mark opposite material points with positions $\pm h_i e_i$ and tangent perpendicular to $e_i$, for $i=x,y$. The action of the symmetries on the material points and tangent lines of the finite Fourier worlds in the companion computation has these properties. Let $L$ be their actual waist circumference and $D_i=2h_i$.

For the two points on one axis the reach inequality gives
\[
  2r\,|N\cdot(2h_i e_i)|\le |2h_i e_i|^2 .
\]
Thus $h_i\ge r$. For $0<d<r$, take the parallel curve at distance $d$ along the inward planar normal. Reach gives $|\kappa_\gamma|\le1/r$ and the factor in its speed is $1-d\kappa_\gamma>0$ with the sign for which a positively oriented circle has positive curvature. The turning theorem for the simple closed waist gives $\int\kappa_\gamma\,ds=2\pi$, hence $L_d=L-2\pi d$. In particular $\gamma$ may have regions of negative planar curvature. The displaced opposite pair is still antipodal and its chord length is at least $2(h_i-d)$. The two arcs between it have equal length by the half turn, and either arc bounds the chord from above. Passing to $d\uparrow r$ gives
\[
 r\le h_i\le r+\tfrac14(L-2\pi r),\qquad
 \boxed{\ \frac{|D_x-D_y|}{4}\le\frac{L-2\pi r}{8}\ }.                 \tag{1}
\]
It is sufficient that the two half-turn partners be opposite at each marked pair. The shorter of the two parallel arcs always has length at most $L_d/2$.

If the fixed reference is exactly the initial metric, $\gamma$ has initial length $2\pi\tau$ and $I_1\le(1+\varepsilon)I_0$ implies $L\le2\pi\tau\sqrt{1+\varepsilon}$. If both realizations instead lie within $(1\pm\varepsilon)g$ for some arbitrary common metric, use $L\le2\pi\tau\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. The bound uses no derivative of the metric error. The individual change of either chord can supply at most
\[
 \max_i\frac{|D_i-2\tau|}{2}
 \le \max\left\{\tau-r,\ r+\frac{L-2\pi r}{4}-\tau\right\}.          \tag{2}
\]
These are upper bounds on the numbers obtained from these particular lower-bound tests for material displacement. Neither (1) nor (2) is an upper bound on the full material displacement.

## Frozen short elliptic caps

The actual cap at $z=8/5$ supplies opposite points at distance greater than $5.10$. With $\ell=.62$, $x=.4230105482865555$, $c=(1+\ell^2\tau^2)x$, $S^2=\tau^2(1+(1+\ell^2\tau^2)x^2)$, their squared distance is
\[
 4\left[S^2-(8/5-c)^2/\ell^2+(8/5)^2\right]>(51/10)^2 .
\]
For example the enclosing intervals $1.86391966<\tau<1.86391968$, $.42301054<x<.42301056$, $.61999999<\ell<.62000001$ give $.987932<c<.987935$, $S^2>4.9259$ and the displayed strict inequality directly. The level $8/5$ is in the positive cap; its upper pole is above $2.36$ and the transition ends below $.442$. An admissible family needs $r\ge D_0/10>.510$. With $\varepsilon=10^{-6}$, even the two-sided tolerance in (1) yields $|D_x-D_y|/4<1.064$, and (2) gives $\max_i|D_i-2\tau|/2<1.354$. The requested $0.3D_0$ exceeds $1.530$. The waist amplitude remains a nonzero continuation parameter for small steps. A successful large material displacement requires a different witness or different geometry.

## An additional exact bound using the equatorial Gaussian curvature

Assume now that the realization is exactly isometric to this fixed metric. Let its waist have intrinsic Gaussian curvature $K$ with $|K|=k>0$ constant. The second fundamental form is diagonal at the waist in the material directions tangent and perpendicular to the waist, because the reflection fixes one direction and reverses the other while preserving the outward normal. The absolute normal curvature along the waist equals its planar curvature magnitude. Gauss's equation and the reach bound give $|\kappa_\gamma|\ge kr$. It has constant sign along a connected waist, so the planar waist is strictly convex. Use its horizontal normal direction $\phi$ and let $h$ denote its support relative to the symmetry center. Its curvature radius $\rho=h+h''$ satisfies $\rho\le M=1/(kr)$ and has mean $\tau$ by the exact length. The two points with outward normal $\pm e_i$ are the actual axis marks.

The half-turn invariant function $M-h$ has nonnegative curvature measure $M-\rho$. It is the support of a centrally symmetric compact planar convex set, allowing a point or segment by a limit. One direct construction takes the support curve of $M-h+\eta$ for $\eta>0$ and then lets $\eta$ decrease to zero. Its limiting perimeter is $2\pi(M-\tau)$. Two maximally distant opposite support points are joined by arcs of length one half of this perimeter. The support therefore lies in $[0,\pi(M-\tau)/2]$ in every direction, and
\[
 \frac{|D_x-D_y|}{4} \le \frac{\pi}{4}(M-\tau).                       \tag{3}
\]
If $M<\tau$, there is no such exact realization. For the frozen hyperbolic waist $R(z)=\tau\sqrt{1+z^2}$ one has $k=|R''(0)|/R(0)=1$. Since $r>.510$, (3) is strictly below $.07608$. For the alternative quadratic waist perturbation with $R''(0)=\tau(1+2\mu)$, use $k=|1+2\mu|$ when nonzero; (1) continues to apply even when $k=0$.

[Finite full-surface computations on this reference](../notes/2026-12-06-47585420016-six-finite-corrections-of-the-frozen-ellipsoid-capped-sphere-reach-one-ppm-at-two-amplitudes-and-lose-the-outer-ball-at-both.md)
