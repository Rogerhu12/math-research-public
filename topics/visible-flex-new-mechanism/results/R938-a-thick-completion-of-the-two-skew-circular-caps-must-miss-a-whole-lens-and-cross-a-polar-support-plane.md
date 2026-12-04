# A thick completion of the skew circular caps must miss a spatial lens and cross a hard polar tangent plane

**Status: proved for every completion at the single stated metric tolerance.**

Keep the two radius-$a=1.003$ flat material circles in the [elliptic-cylinder geometry](R938-an-explicit-elliptic-cylinder-core-keeps-two-tilted-round-disks-a-whole-exact-rotational-waist-and-a-larger-tube-budget.md), with separation $l=2.87$. The following tests use only the true circles, their common half-turn and outward normals. The free parts of the closed embedded sphere may have any shape and parametrization.

Set $H=l/2$, $x_a=a/\sqrt2$ and $z_a=H-x_a$. At angle zero in each disk’s own given circular parametrization the two hard circles contain $A_\pm=(x_a,0,\pm z_a)$. The global longitudes of these two points may differ. The material half-turn on the putative common rotational metric takes these points to $A'_\pm=(-x_a,0,\pm(H+x_a))$. Any constant relative cap phase and either consistent choice of the longitude orientation give this same conclusion, since on each circle every point goes to its antipode. This uses a single material half-turn acting on both caps. Their outward normals are $n_\pm=(1,0,\pm1)/\sqrt2$.

Assume a $C^2$ sphere bounding the solid $\Omega$, with diameter $D$ and reach at least $D/10$. Suppose its induced metric $I$ has all eigenvalues relative to one rotational reference in $[1-10^{-6},1+10^{-6}]$. The half-turn is then $k$-bilipschitz in the actual intrinsic distance for $k=\sqrt{(1+10^{-6})/(1-10^{-6})}$.

Write $r=D/10$. The radius-$r$ inward tangent balls at $A'_+$ and $A'_-$ lie in the solid (take radii increasing to $r$ if necessary). Its diameter equals the diameter of its boundary. The diameter of the union of these balls is at least $l+2x_a-\sqrt2r+2r$, by projection on the vertical axis and the two extreme ball points. Consequently
$$
r\ge(l+2x_a)/(8+\sqrt2)>.455=:r_0 .
$$
The argument will only use this lower radius $r_0$. Its strict relation to the true reach avoids endpoint conventions.

## Forbidden physical points, independent of material labels

The whole sphere is disjoint from the open intersection
$$
\mathcal L=B(A_+,2r_0)\cap B(A_-,2r_0).
$$
Indeed, if a surface point $X$ belongs to both balls, the reach distortion bound $d_I(U,V)\le 2r_0\arcsin(|U-V|/(2r_0))$ for each chord shorter than $2r_0$ gives $d_I(A_+,A_-)<2\pi r_0$. Its rotated pair must then have distance less than $2\pi r_0 k<2.86$. Their actual Euclidean chord is $l+2x_a>4.28$. This is already a contradiction at the single finite tolerance. A point anywhere in $\mathcal L$ may have any material label. The distance estimate is Theorem 1 of [Boissonnat, Lieutier and Wintraecken (2019)](https://doi.org/10.1007/s41468-019-00029-8).

A pair of angularly aligned half-circles also gives the corresponding rotated families of forbidden intersections whenever the half-turned endpoints' chord exceeds $2\pi r_0 k$.

For example the true waist of the convex parent passes through $((b-\rho)/\sqrt2+\rho,0,0)$ with $b=1.006$ and $\rho=.55$. Its displacement from $(x_a,0,0)$ is less than $.164$, whereas the cross-section of $\mathcal L$ in the plane $z=0$ is the open disk centered at $(x_a,0,0)$ of radius $w=\sqrt{4r_0^2-z_a^2}>.548$. Thus this parent fails even if the whole waist registration is released. If this physical equator were held as a material latitude, there would also be a simpler distance contradiction from one hard cap to the whole horizontal oval: the low marked point has a chord shorter than $.75$ to the waist, whereas the high marked point's distance to every point of the waist is greater than $2.14$.

## A necessary displacement beyond at least one hard tangent plane

The two inward radius-$r_0$ balls at $A_\pm$ contain the same point $V=(x_a-r_0/\sqrt2,0,0)$ in their interiors, since $0<z_a-r_0/\sqrt2<r_0$. Hence $V$ is interior to $\Omega$. The positive horizontal ray from $V$ has a first exit point $X_0=(x_0,0,0)$. Since $V\in\mathcal L$ and every boundary point avoids $\mathcal L$,
$$
x_0\ge x_a+w>1.257.
$$
Let $N$ be the outward normal at this point. The inward ball with center $X_0-r_0N$ and radius $r_0$ lies in the solid. Over this ball the larger of the maxima of the two linear forms $x+z$ and $x-z$ is
$$
x_0-r_0N_x+r_0|N_z|+\sqrt2r_0
\ \ge\ x_0+(\sqrt2-1)r_0 .
$$
Therefore some surface point lies beyond at least one of the two true polar tangent planes $x\pm z=H$ by perpendicular distance
$$
\frac{x_a+\sqrt{4r_0^2-z_a^2}+(\sqrt2-1)r_0-H}{\sqrt2}>.007.
$$
All displayed coarse numerical inequalities can be checked by squaring positive quantities with $1.4142135<\sqrt2<1.4142136$ and $3.14159<\pi<3.14160$. No convexity, equatorial symmetry, curvature sign, internal hard strip, or particular shape of either flank was used. The condition rules out even nonconvex flanks if the two hard polar tangent planes both support the entire solid. A compatible free geometry must create actual new space outside one of these planes while preserving the true disks. This finite exclusion complements the two-circle displacement bound. It does not settle the existence of such a complete common metric beyond the forbidden lens.
