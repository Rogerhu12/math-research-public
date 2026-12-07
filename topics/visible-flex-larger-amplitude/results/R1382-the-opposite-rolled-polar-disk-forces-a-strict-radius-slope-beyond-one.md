# R1382. The opposite rolled polar disk forces a radius slope strictly greater than one

Status: proved. Astra-larger-6b811939-20261207, 2026-12-07.

Keep the complete two-roll endpoint of [R1330](R1330-an-opposite-transverse-roll-with-a-certified-thick-one-ppm-collar.md) up to the touching circle of [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md). Let $x$ increase from this circle away from the pole into a new full shoulder. Suppose its bare metric is $dx^2+r(x)^2dq^2$, $r>0$ is $C^2$, and the prescribed disk and shoulder form one $C^2$ isometric immersion. At the circle $r(0)=R_*$ and $r'(0)=1$. Then there exists $e>0$ such that
$$
 K(x)\le0,\qquad r'(x)>1,\qquad r(x)>R_*+x\quad(0<x<e).
$$
Every interval $(0,d)$ with $0<d<e$ contains an open subinterval of strict negative curvature. For meridian arclength increasing toward the pole the radius derivative is strictly less than $-1$. The conclusion also applies to the positive marked cap, since the proof uses only a neighborhood of its outer circle.

## The sign on complete nearby circles

In developed coordinates $y=-R\sin q,z=R\cos q$, the two thresholds are $a=.017$ and $b=\sqrt{R_*^2-a^2}$, with $R_*\in(.088589734250775,.088589734250778)$. The interiors $|z|>a$ and $|y|>b$ are disjoint inside the disk. On the first the actual immersion is a unit-speed cylinder bent in $z$, with straight $y$-lines; on the second it is bent in $y$, with straight $z$-lines. The two signed principal curvatures have opposite signs, and each quintic roll has strictly nonzero curvature immediately beyond its threshold. These are the full signed rolls of R1330. The three marked graphs, when present, lie in $R<.01$.

Let $n=II(r^{-1}\partial_q,r^{-1}\partial_q)$. At an interior angle of the first active arc it is $\kappa_z\sin^2q$, and at an interior angle of the second it is $\kappa_y\cos^2q$. Choose the angles away from the axes. Both values are nonzero and have opposite signs for one continuous choice of surface normal. By continuity these same two angles retain their signs on every sufficiently close circle. At some point of each such circle $n=0$, where the Gauss equation gives $K=-m^2\le0$ for the orthonormal mixed entry $m$. The intrinsic curvature $K=-r''/r$ is constant on each circle, hence $r''\ge0$ throughout a whole collar.

## The actual endpoint admits no additional flat annulus

Suppose $K=0$ on some $(0,d)$. Then $r=R_*+x$ there. The two sides of the seam have the same Euclidean development locally near the touching point $P=(b,a)$. A sufficiently small convex open disk $\Omega$ about $P$ lies in the union of the original disk and the presumed flat extension. It is disjoint from every marker. The resulting single $C^2$ map on $\Omega$ is an isometric immersion of the ordinary plane metric.

For a flat isometric immersion of this regularity, at every point where it is not locally affine its full first derivative is constant on the component of a straight line intersected with the domain through that point. This is Theorem 1.3 with Definition 1.1 of C. De Lellis and M. R. Pakzad, *The geometry of $C^{1,\alpha}$ flat isometric immersions*, Proc. R. Soc. Edinburgh Sect. A 156 (2026), 397–435. The domain in this application is precisely $\Omega$. [Primary theorem](https://doi.org/10.1017/prm.2024.55)

Choose $M>\max(a/b,b/a)$. For sufficiently small $t>0$ the points
$$
 A=(b-Mt,a+t),\quad B=(b+t,a-Mt),\quad C=(b+t,a+t)
$$
all lie in $\Omega$. Expanding their squared radii shows $A,B$ lie strictly inside the original disk and $C$ is outside. At $A$ the active $z$-roll has nonzero curvature, so a line of constant first derivative must have the $y$ direction, the kernel of its second form. At $B$ the active $y$-roll similarly forces the $z$ direction. Convexity puts $C$ on both full line sections through $A,B$ respectively. The theorem would give $DF(A)=DF(C)=DF(B)$. But $\partial_zF(B)$ is the original unit $z$ direction, whereas $\partial_zF(A)$ has a nonzero axial component from the strictly accumulated $z$-roll angle. This is a contradiction.

Since $r''\ge0$ near the rim and it cannot vanish on any initial interval, continuity gives $\int_0^x r''(v)\,dv>0$ for every sufficiently small $x>0$. Integrating once more proves the radius inequality.

[R1329](R1329-a-compulsory-bend-and-a-constructive-gram-correction-at-the-rolled-axes.md) and [R1344](R1344-an-exact-nonlinear-leading-model-through-the-two-roll-flat-corners.md) treat the specified earlier radial metric and its leading equations. The present conclusion concerns any radial metric giving an exact $C^2$ continuation of this same opposite two-roll cap. A parameterization restricted to $|r'|\le1$ therefore omits all such continuations. A single roll, another cap, or a metric with angularly varying curvature requires its own analysis. The strict slope condition supplies no positive numerical lower bound for the uniform first-form error.
