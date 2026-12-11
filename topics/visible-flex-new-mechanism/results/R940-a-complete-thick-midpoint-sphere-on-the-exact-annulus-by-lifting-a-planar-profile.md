# A complete thick midpoint sphere by lifting a planar profile

At zero signed offset the [exact annulus](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md) admits a $C^2$ extension to a closed embedded sphere of reach at least $.91$. Here is an explicit full metric at that one phase.

## Section

At zero all slopes are zero by the contraction subspace. Use axial direction last so the map is $(u,v)\mapsto(\Gamma(u),v)$. The unit-speed planar curve $\Gamma$ of period 21 is simple by the embedding restricted to $v=0$. Its planar normals are surface normals there, so the [ordered balls](./R940-both-orders-of-the-radius-point-nine-two-normal-ball-hold-on-the-actual-whole-time-rolling-annulus.md) give planar reach at least $.92$. Indeed two distinct nearest feet to a point closer than $.92$ would contradict the inequality at either foot by subtracting squared distances.

Let $d$ be the signed distance to $\Gamma$, negative in its bounded Jordan domain. It is globally 1-Lipschitz, including across the sign change by intersecting the joining segment with the boundary. In the open $.92$ collar $d$ is $C^2$ with unit gradient. Normal coordinates are regular there by the curvature bound and injective by the two-sided balls. In particular $d(\Gamma(u)+x n(u))=x$ for $|x|<.92$ with the planar outward normal $n$.

## Planar profile

In coordinates $(x,y)$ for signed distance and axial position put $b=2.25$, $r=.91$, $r_*=.911$, $e=.001$, $L=r_*\pi/2+e$. Start with the vertical segment $x=0,\ |y|\le b$. Continue upward with unit tangent $(-\sin\theta,\cos\theta)$ and normal $(\cos\theta,\sin\theta)$ where
$$
 \theta(0)=0,\quad \theta'(s)=r_*^{-1} S(s/e) S((L-s)/e),\qquad 0\le s\le L.
$$
Here $S$ is the clamped quintic step $z^3(10-15z+6z^2)$ of integral $1/2$ on the unit interval. Thus $\theta(L)=\pi/2$. The endpoint is $(-a,b+a)$ with
$$
 a=\int_0^L\sin\theta\,ds=\int_0^L\cos\theta\,ds,\qquad r_*\le a\le r_*+e=.912 .
$$
The equality follows by reflection about $L/2$. For the bounds split the weight into $r_*\theta'$ and the nonnegative residual of integral $e$. Continue by the horizontal ray to the left. Reflect the upper half in $y=0$ and denote the closed inward side by $K$.

The profile is convex and $C^2$ and has both open tangent disks of radius $r$ on the indicated sides. Indeed on the upper half together with the full vertical segment any two points have monotone turning with speed at most $1/r$ and total angle at most $\pi/2$. In initial tangent and inward coordinates the chord has the form
$$
 r(\sin\beta,1-\cos\beta)+\int(1-r\theta')(\cos\theta,\sin\theta)\,ds
$$
using angles relative to the starting tangent. After subtracting the inward center $(0,r)$ the first vector has length $r$ and nonnegative scalar product with every excess direction. The outward disk is excluded by the nonnegative normal chord coordinate. Reverse the order to get the other tests, and reflect for the lower half. Points strictly on opposite rounded or horizontal ends are separated vertically by at least $2b>2r$. Thus the open tangent disks avoid the whole profile and lie on the correct sides by local orientation.

## Lifting and reach

Take the compact solid
$$
 B=\{(z,y)\in\mathbb R^2\times\mathbb R:(d(z),y)\in K\}.
$$
Its rounded boundary is regular and $C^2$ by the collar, and the planar interiors at $y=\pm(b+a)$ are flat even where $d$ ceases to be differentiable. The joins are $C^2$ by the profile. The set $d\le-a$ is a disk: compress the inward normal interval $[0,.916]$ of the closed Jordan disk linearly onto $[a,.916]$ and keep the deeper points fixed. The boundary of $B$ is therefore an embedded sphere with a cylinder and two disks. It contains the original annulus since $w(u)\le2.245$.

The map $(z,y)\mapsto(d(z),y)$ is 1-Lipschitz. With $A(s)=\int_0^s\sin\theta(h)\,dh$, both radius-$r$ normal translations on the rounded part project **exactly** to the planar profile centers since
$$
 -a\le -A(s)-r\cos\theta(s)\le -A(s)+r\cos\theta(s)\le r .
$$
In fact $A+r\cos\theta$ has nonnegative derivative $\sin\theta(1-r\theta')$ and final value $a$. The translations project to the correct centers also on the vertical and horizontal parts. Consequently the spatial open tangent balls project inside the corresponding open planar tangent disks, avoiding the entire boundary. The nearest-foot argument gives reach at least $.91$ on the closed sphere.

On the cylinder the induced metric is $du^2+dv^2$. On the two rounded strips it is
$$
 (1-\kappa(u) A(s))^2du^2+ds^2
$$
where $n'=\kappa\Gamma'$. Each final disk has the Euclidean metric. This construction adds a flat collar of width $2.25-.24$ past the return. Continuing with this particular metric would require that collar at every other phase, so the [ruling intersection restriction](./R940-a-flat-physical-continuation-stops-before-two-prescribed-ruling-families-can-intersect.md) must also be met.
