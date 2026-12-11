# A cylindrical test for the full normal tube, allowing inflections of horizontal sections

**Proved.** This provides an alternative to the [horizontal curvature and nesting condition](./R940-the-actual-horizontal-normal-curvature-on-nonplanar-material-latitudes-and-two-eliminated-scales.md) on the actual Cartesian cap. The new scalar test uses positions and normals. No sign of the horizontal normal curvature $c$ and no bound for $K/c$ are required. In particular failure of the earlier sufficient inequality at the [eight-coefficient waist return](../notes/R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#eight-active-arclength-curvature-coefficients) need not itself rule out the tube.

## Criterion

Take an oriented $C^2$ immersion $X$ of a connected compact sphere, with unit normal $N$. Use a fixed vertical axis, denoting horizontal components by subscript $h$. Suppose that

* only two points have $N_h=0$. Both lie on the axis, with heights $z_-<z_+$ and normals $-e_3,+e_3$ respectively,
* $z_+-z_-\ge 2R>0$, and the absolute principal curvatures are at most $1/R$,
* everywhere else,
$$
                 X_h\cdot N_h\ \ge\ R |N_h|^2 .
$$

Then $X$ is embedded and has reach at least $R$. All assumptions refer only to one instantaneous surface. The same estimates with $R$ independent of time apply without joint injectivity in the time variable.

## Proof

For $-R<s<R$ the offset $X_s=X+sN$ is immersed with the same normal by the principal curvature bound. Its height function has precisely the same two critical points with values $z_- -s$ and $z_++s$. They are distinct and ordered, hence are the global minimum and maximum. Off those points,
$$
 (X_s)_h\cdot N_h\ \ge\ (R+s)|N_h|^2>0 ,
$$
so the offset misses the axis there.

Consider the map from the twice-punctured sphere to the open cylinder
$$
  p\longmapsto
 \left((X_s)_h/|(X_s)_h|,\ (X_s)_3\right)
 \quad\in S^1\times(z_- -s,z_++s).
$$
It is a local $C^1$ diffeomorphism: the kernel of the ambient cylindrical projection consists of horizontal radial vectors, which are transverse to the immersed tangent plane by the strict inequality. It is proper by compactness and the extreme height values. In particular its open image is closed in the target, so it is onto, and each fiber is finite of locally constant cardinality (take disjoint inverse neighborhoods and use properness to exclude more sheets).

This cardinality is one. Near the upper pole the immersion is a graph over a horizontal disk about zero by its vertical normal. With upward orientation the displayed strict inequality means the graph height has strictly negative radial derivative at every nonzero point of that disk. Every sufficiently high level below the maximum is confined to this chart by compactness and uniqueness of the maximum. Each ray then has at most one point at that height. Thus the cylinder map is bijective throughout.

Write the resulting radial graph as $(r(s,\theta,z)e_\theta,z)$, where $e_\theta=(\cos\theta,\sin\theta)$ is the horizontal unit radial vector. The inverse function theorem with the offset parameter gives continuous first derivatives in $s$. At fixed angle and height,
$$
       (\partial_s r)\, e_\theta\cdot N_h=1 .
$$
In fact differentiation of $X+sN$ at the moving preimage gives $N$ plus a vector tangent to the offset. The left coefficient of $\partial_s r$ is positive. The admissible $s$ for a fixed $z$ form an interval, since the two vertical limits depend affinely on $s$. Radii strictly increase over that interval. This proves that distinct offsets cannot meet off the axis. On the axis the two pole trajectories are injective and their open ranges are disjoint by $z_+-z_-\ge2R$. Hence the entire open normal tube is injective, including its middle surface. For a point of distance less than $R$, compactness gives a nearest point and stationarity places it on a normal with signed distance in $(-R,R)$. Injectivity gives uniqueness.

## Physical Cartesian implementation

In the upper half take a regular material parametrization $(v,\phi)$ with waist $v=0$, upper pole $v=1$, reflection in height for the lower half and $N$ outward at the waist. It suffices to have $X_{3,v}>0$ for $v<1$, vertical upward normal at the upper pole of height $H\ge R$ on the axis and the principal curvature bounds above. Indeed $X_{3,v}>0$ excludes every other height critical point on the upper half. In addition one must test the scalar inequality above, which is identical on both halves. A convenient quantity is
$$
 \frac{X_h\cdot N_h-R|N_h|^2}{(1-v)^2}.
$$
For a regular pole with horizontal displacement $L(1-v)e_\phi+O((1-v)^2)$ and upward graph height $H-\tfrac12 X_h^T B X_h+o(|X_h|^2)$ of class $C^2$, the directional limit is
$$
 L^2 e_\phi^T(B-R B^2)e_\phi .
$$
This is uniformly positive for a positive definite $B$ with largest eigenvalue below $1/R$. Equivalently, away from the poles one may compare $R$ to the infimum of $X_h\cdot N_h/|N_h|^2$. This does not require dividing by a normal curvature that can vanish. In the special case of strictly convex horizontal sections of support $h$, the same inequality reads $h\ge R|N_h|$ in the support direction.
