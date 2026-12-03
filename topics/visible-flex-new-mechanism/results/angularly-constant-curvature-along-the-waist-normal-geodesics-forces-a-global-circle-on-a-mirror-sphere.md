# A curvature condition along the geodesics normal to a mirror waist gives a global material circle on a sphere

Let $(M,g)$ be a connected **smooth** Riemannian two-sphere. Let $C:\mathbb R/L\mathbb Z\to M$ be a unit-speed embedded closed geodesic. Suppose an isometric involution $R$ fixes $C$ pointwise and reverses its unit conormal $\nu$. A true embedded mirror sphere with a flat generalized-cylinder waist has these data when its induced metric is smooth. The conclusion concerns an intrinsic circle. It does not require its action to extend to ambient rigid motions.

From every actual waist label shoot the complete unit-speed geodesic
$$
Y(s,v)=\exp_{C(s)}(v\nu(s)).
$$
Fix any $s_0$. Put $k(v)=K(Y(s_0,v))$ for $v\geq0$ and solve
$$
j''+k(v)j=0,\qquad j(0)=1,\quad j'(0)=0.
$$
Write $T$ for its first positive zero, or $+\infty$ if it has none. Impose just the following condition on the **geodesic shots**, including any part past a possible first cut:
$$
K(Y(s,v))=k(v)\qquad(s\in\mathbb R/L\mathbb Z,\ 0\leq v<T). \tag{1}
$$

**Theorem.** Then $T<\infty$. The two terminal parallels $v=\pm T$ are distinct single points $q_\pm$, and $Y$ gives one global system of coordinates off those points. Its first form is
$$
dv^2+j(|v|)^2 ds^2,\qquad |j'(T)|=2\pi/L .
$$
Consequently $s\mapsto s+h$ defines a smooth effective isometric $\mathbb R/L\mathbb Z$ action on the entire sphere, with the indicated action on the actual waist. No independent no-cut, simultaneous-pole, covering-degree or terminal-angle test enters (1). This criterion on a smooth *closed* candidate does not permit a meridional ray to stop at an unfilled boundary of a proposed cap.

### Jacobi fields before the focus

The Gauss lemma for this unit normal congruence gives $\langle Y_s,Y_v\rangle=0$ and $|Y_v|=1$. Equivalently, $Y_s$ is a normal Jacobi field. At $v=0$ its data are $C'(s),0$ because the conormal of a geodesic on an oriented surface is parallel along that geodesic. In the oriented parallel unit frame along each ray it therefore has signed length $j(v)$ by (1) and uniqueness of the scalar Jacobi equation. The isometry $R$ sends $Y(s,v)$ to $Y(s,-v)$, so the same length formula holds below the waist. This computation is valid on the parameter cylinder even if several shots have reached the same physical point.

If $T=\infty$, the resulting local isometry has source the entire cylinder with metric $dv^2+j(|v|)^2 ds^2$. It is geodesically complete. An escaping curve to unbounded $|v|$ has infinite length, and in every bounded closed $v$ interval the metric is uniformly comparable to the ordinary cylinder metric. A local isometry with complete connected source covers the connected target: paths built from short geodesic segments lift to their endpoints by completeness; on a small target normal ball each lift from a point in its central fiber gives a single inverse sheet by lifting radial geodesics, and reversing those lifts accounts for the entire preimage. Such a cover of the simply connected sphere is one sheet. A cylinder cannot be homeomorphic to a sphere. This proves $T<\infty$.

### Both ends are finite positive local degrees

At $T$, every $Y_s(s,T)$ vanishes. The whole upper circle therefore maps to a point $q_+$ and the lower circle to $q_-=R(q_+)$. The zero of $j$ is simple by uniqueness for the scalar ODE. At the upper end set $V_+(s)=-Y_v(s,T)$, a unit tangent vector at $q_+$. For small $\rho>0$ the actual geodesic identity reads
$$
Y(s,T-\rho)=\exp_{q_+}(\rho V_+(s)).
$$
Differentiating in $s$ and commuting the covariant derivatives of $Y$ shows $|dV_+/ds|=|\nabla_vY_s(s,T)|=|j'(T)|$. The derivative is tangent to the unit circle, continuous and nowhere zero. The direction map is a constant-speed covering of the unit tangent circle, of absolute integer degree $m=L|j'(T)|/(2\pi)\geq1$. The same holds at the lower end by reflection. Thus the quotient of the closed parameter cylinder by collapsing each terminal circle to one point is a topological sphere $S$. Its map $F:S\to M$ is a local diffeomorphism off the two added points and is the usual polar covering near each end. The source orientation can be chosen to make every interior local degree positive, since the open cylinder is connected and $j>0$. The end models extend this orientation and give positive local degree $m$ at each end. In particular $F$ is open everywhere. Its image is also compact, hence it is onto.

### The simple waist fixes the global degree

All fibers are finite by compactness and the preceding local models. Remove the set $B=\{q_+,q_-\}$ from the target and **all** its preimages from the source. The restriction is a connected finite-sheeted cover: the source sphere with finitely many points removed stays connected, and properness on each compact subset of the punctured target follows from properness of $F$. Write its sheet number as $n\geq1$.

If $q_+=q_-$, this would be a connected cover of the plane, hence a homeomorphism to the plane. Its source is the sphere punctured at at least the two distinct parameter ends, so has nontrivial fundamental group. The two branch values are consequently distinct, even if some of the local degrees happen to equal one.

For two distinct removed points the target has Euler characteristic zero. Its finite cover has Euler characteristic zero as well (lift a finite cell decomposition of an annular core, or use the degree formula for punctured surfaces). A sphere punctured at $b$ points has Euler characteristic $2-b$. Thus exactly two points were removed upstairs: the two parameter ends. There are no additional preimages of either value, and the true waist avoids both. The waist is a generator of the source annulus. Under a connected $n$-sheeted annular cover its class maps to $\pm n$ times a generator. Its physical image is an embedded circle traversed once, by the hypothesis on the original parametrization $C$. By the Jordan curve theorem such a loop on a twice-punctured sphere has homology class zero if both punctures lie on the same side, and $\pm1$ if they lie on opposite sides. Hence $n=m=1$. This rules out earlier intersections as well as a multiply covered pole.

In the target exponential chart at either pole, translating $s$ acts by an ordinary tangent-plane rotation of angle $\pm2\pi h/L$, because the one-sheeted direction map is constant speed. The rotations extend smoothly across both poles and preserve $g$ there by continuity. The action has period exactly $L$ by its restriction to $C$. The global chart also verifies the cut assertion in the minimizing sense: a path from the waist to the parallel $v$ has length at least $|v|$, and, away from the poles, equality forces the signed normal segment of constant $s$.

### Consequence for the wide waist

On a physical product collar $X(s,v)=\gamma(s)+ve_z$ the action just obtained is the original arclength shift $(s,v)\mapsto(s+h,v)$. The two opposite-waist chords, and an open low-curvature circular sector traveling through a quarter phase by a single ambient rigid motion, therefore retain their actual material labels. If the closed static embedding also supplies the strict whole-surface thickness and material margins, the one-disk modification supplies positive unmarked shape displacement on one new fixed metric. Existence of such a closed embedding satisfying (1) and the geometric margins remains open. A small sampled angular oscillation, the scalar signed-Gauss bound on a short conical strip, and failure of a preassigned material-angle parametrization each leave (1) undecided. The proof uses smooth geodesic and Jacobi fields across the entire sphere and claims no automatic extension at the problem's bare $C^2$ embedding threshold.

[Earlier true-waist Fermi criterion with a prescribed complete fan](fermi-closure-and-the-first-intrinsic-jet-of-a-true-grafted-waist.md) · [One transported disk](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md) · [Wide single-position ansatz](R938-a-single-closed-wide-waist-position-with-exact-circumferential-speed-and-free-mirror-axes.md)
