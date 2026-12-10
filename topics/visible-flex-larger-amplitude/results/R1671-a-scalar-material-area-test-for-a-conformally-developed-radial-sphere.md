# R1671. A scalar material area test for a conformally developed radial sphere

**Status: proved within the stated regularity hypotheses.** Use the material sphere and the full radial development in [R1639](R1639-a-closed-conformal-radius-path-and-the-true-free-waist-of-the-dihedral-sphere.md). Let $g$ be the fixed material metric, $u>0$ a candidate with $h=g-du^2>0$, and $n$ its normalized conformal development to the unit sphere, so that $h=a^2 n^*\gamma$ with $a>0$. Write $F=an$. Then testing a single nonlinear area density suffices to recover all three Gram entries if $a+u$ has isolated critical points, or if the stated analytic branch condition holds. This is a constraint on the actual radial conformal development. The area-preserving movies in R1665 are not asserted to belong to this class.

Put $A=a+u$ and $C=a-u$. Direct differentiation in $\mathbb R^3$ yields
$$
 I_F=h+da^2,\qquad I_F-g=\tfrac12(dA\otimes dC+dC\otimes dA).
$$
The determinant lemma for the two rank-one updates of $h$ gives
$$
 (dA_F/dA_g)^2-1
 =\frac{\langle dA,dC\rangle_h}{1+|du|_h^2}.
 \tag{1}
$$
Consequently exact agreement of area means that $C$ is constant on each trajectory of $\nabla_h A$. If $A$ has finitely many critical points, every positive gradient trajectory has accumulation points and all are critical: $A$ increases with derivative $|\nabla A|^2$ and bounded $A$ has finite integrated derivative. An accumulation point with nonzero gradient gives infinitely many subintervals of a common positive length with derivative bounded away from zero, by compactness and continuity of the vector field. At least one limit point therefore gives $C(p)$ in the finite set of critical values of $C$ at those points. Connectedness makes $C$ constant everywhere. The exact full metric follows. Interchanging $A,C$ proves the corresponding statement if $C$ has finitely many critical points.

There is also a weaker analytic test that is often local to verify. Suppose $A,C$ are analytic on a connected dense open subset, $A$ has an isolated strict local minimum or maximum there, and there are no other critical points in a sufficiently small neighborhood of that point. Choose a small compact sublevel or superlevel neighborhood whose boundary is separated in value from the extreme. Gradient trajectories in the inward direction from a nonempty open subset stay there, and their only possible limit is the indicated critical point. Hence $C$ is constant on an open set and then constant throughout the connected analytic domain, extending by continuity to the material sphere. No condition of analyticity is needed on finitely many omitted polar points when this test works elsewhere.

For genuinely real analytic nonconstant $A$ on the *whole* sphere, there is always an isolated strict local extremum. Here are the topological details. A compact real analytic critical set has finitely many connected components by the triangulation theorem for semianalytic sets. Its components have constant level (use their piecewise analytic paths). If a maximum component is not a point, it contains a simple closed curve: the level of a nonconstant real analytic function on a surface is locally a point or a finite union of real analytic curve branches with an even number of incident half branches. These local descriptions follow from the plane analytic curve parametrization theorem; a small neighborhood of each component of the zero set can be taken disjoint from the others at that level. A compact positive-dimensional connected maximum set is therefore a finite graph all of whose nonisolated vertices have positive even valence and it contains a cycle. Bound a closed disk by such a cycle. Unless $A$ is globally constant, there is in the interior an extreme value different from the boundary value, obtained by taking a maximum or a minimum of $A$ over the disk. The component of this extremal set stays strictly inside the disk and consists of local extrema. If it is not a point, take one of its cycles and its inner subdisk. No earlier bounding component can enter the inner disk: it is connected, disjoint from the new component, and contains its earlier boundary curve outside. Iteration would produce infinitely many distinct critical components. Hence some extremal component is a single point. The real analytic critical set structure isolates it locally among critical points. Applying the preceding argument proves that exact area in (1) gives the full metric. A constant $A$ or a constant $C$ already makes the displayed Gram difference zero.

A quantitative version needs no analytic continuation. Suppose $A$ is Morse on the compact sphere, $\|dC\|_h\le B$, $\|\nabla_h^2 C\|\le M$, and $\|\langle dA,dC\rangle_h\|_\infty\le\eta$. Write $N$ for the number of critical points and $a_i$ for their values. For small $r>0$, outside the radius-$r$ balls around them one has
$$
 |\nabla A|_h^2\ge c\max\{r^2,\min_i|A-a_i|\}.
$$
In a Morse coordinate ball, the gradient is bounded below by a positive multiple of distance from the critical point and $|A-a_i|$ is at most a constant times its square. On the compact complement use a positive gradient minimum. Along any gradient trajectory, before entering its first such ball the running time is bounded by
$$
 c^{-1}\int_{\min A}^{\max A}\frac{ds}{\max(r^2,\min_i|s-a_i|)}
 \le C_A(1+|\log r|).
$$
Thus every value of $C$ lies within $B r+\eta C_A(1+|\log r|)$ of one of the $N$ values at the critical points. Its connected range gives
$$
 \operatorname{osc}C\le 2N[B r+\eta C_A(1+|\log r|)] .
$$
The geodesic Taylor estimate in the direction of $\nabla C$ yields $\|dC\|^2\le2M\,\operatorname{osc}C$: take geodesic length $|dC|/M$ on the complete metric. For $0<\eta<1$ take $r=\eta$ when sufficiently small. In a $g$-orthonormal frame $h\le g$ gives
$$
 \|I_F-g\|_g\le \|dA\|_{h,\infty}\sqrt{4MN\,[B\eta+\eta C_A(1+|\log\eta|)]}.
$$
All constants are those of the actual fixed candidate. Uniformity in a time family requires uniform Morse, Hessian and metric bounds. The transport estimate cannot be applied directly to a finite Green solve with a nonzero conformal residual; the three world Gram rows remain the independent audit there.

The [physical trials](../notes/2026-12-10-r1671-physical-area-and-two-ended-carriers.md) include two complete seven-phase area tests and the separate two-ended, sixth-mode design census.
