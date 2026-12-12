# R2322. Avoiding characteristic parabolic arcs at every positive time while keeping the initial sphere

**Theorem.** Let $P_t$ be a continuous movie of $C^2$ embeddings of the standard two-sphere. Suppose its second form never vanishes as a tensor. Cut each sphere along finitely many fixed ambient height levels lying in complete open strictly negative-curvature bands. No cuts are required if the following condition already holds on the whole sphere. Suppose, on each resulting closed chamber $C$ at each time,
$$
 \int_C (K_t)_+\,dA_t<4\pi .
$$
Here several components of the cut surface may be grouped into one chamber according to their height ranges. Use regular cutting levels with uniform strict margins. A second sufficient test, replacing the area inequality in a chamber, is as follows. For one chosen continuous normal, all positive-curvature points have the same second-form sign, **also at their parabolic limits**, and their signed Gauss images omit a common open cap. For stability impose the weak sign and the same omission on the entire nonnegative set, with a strictly separated cap. The sign refers to the nonzero principal curvature at rank one.

Then arbitrarily close to $P$ in $C([0,1];C^2)$ there is a physical movie $Q$ with **exactly the original initial position** and this property. For each continuous tensor path $H_t$ with $H_0=0$, there are physical movies with
$$
 Y^\epsilon_0=P_0,\quad
 \|Y^\epsilon-Q\|_{C([0,1];C^2)}=o(1),\qquad
 G(Y^\epsilon_t)=G(Q_t)+\epsilon H_t+o(\epsilon)
$$
uniformly. Strict open geometric bounds can be preserved. The center $Q$ can be chosen before $H$ and without knowing how the elliptic components vary in time.

### One height works for every surviving component in a chamber

For a fixed analytic nonflat immersion, suppose the parabolic set is a finite graph of analytic arcs and their exceptional points, and along the arcs the kernel line is tangent at only finitely many points. On the positive set use the signed normal making the second form negative definite. By the area formula the **union** of its images over the chamber has area at most the displayed integral. Closure adds only images of the parabolic set of area zero. Include both signs of that boundary image. The resulting compact set misses an open set of directions. The second test gives the same conclusion after deleting both boundary images from the available cap.

Use [R2385](R2385-open-supporting-heights-for-elliptic-components-in-a-curvature-area-chamber-or-weighted-half-space.md) and avoid the finitely many exceptional great circles as well. For this one direction every component maximum has nonzero height differential and noncharacteristic level. Order the components by decreasing maximum, breaking ties arbitrarily. The maximum of the next closure is then a maximum over **all remaining closures**. This is why a common area budget suffices even when the signs of the second forms in two components differ. Analyticity gives elliptic continuation as in R2286, so the ordered support theorem [R2302](R2302-one-exposed-level-per-positive-component-even-with-saddle-holes.md) applies.

### Five spatial derivatives exclude whole characteristic arcs simultaneously in time

Approximate $P$ for $t>0$ by a smooth-in-time, real analytic-in-space family $S_t$, with error in $C^2$ tending to zero at zero time. For example choose a locally finite partition on $(0,1]$, approximate one representative on each short interval by a vector polynomial restricted to the sphere, and use the time partition of unity to combine them. Such approximation follows by radially extending to a neighborhood, smoothing with a cutoff, and polynomial approximation with two derivatives on a box. Take all errors sufficiently small. The chamber area integrals are continuous under this approximation, since the cut levels are regular and have zero area, the integrands converge uniformly and the surface is compact. This also gives uniform stability over the compact time interval by subsequences. For the alternative test use compactness of the nonnegative sets in spacetime, nonflatness and strict separation. Chamber labels defined by the height ranges are unchanged away from the strictly saddle bands.

Add $tA$ to $S_t$, where $A$ varies over restrictions of vector polynomials of degree at most five. These span all spatial five-jets at every point, using two independent linear projections as local coordinates. Near a rank-one second form let $X$ be a smooth local unit eigenvector field of the simple principal curvature close to zero. On the space of regular jets the four equations
$$
 K=XK=X^2K=X^3K=0
$$
are independent at every common zero. In $X^jK$ the highest derivative, of order $j+2$, enters through the derivative of the determinant in the null direction. In an orthonormal eigenbasis its coefficient on the pure normal derivative along $X$ is the other principal curvature, nonzero. Derivatives falling on the eigenfield have order at most $j+1$ in the immersion. The four different orders give triangular independence.

In the product of this finite-dimensional parameter space with space and positive time the common zero locus therefore has codimension four, in countably many coordinate neighborhoods. Its projection to the polynomial parameters has measure zero since the material and time dimensions sum to three. Use the endpoint separately or extend smoothly near $1$. Hence one arbitrarily small $A$ works for **all** positive times. Set $Q_t=S_t+tA$ there and $Q_0=P_0$. No symmetric perturbation is needed. At each fixed positive time the position is polynomial on the sphere. Its parabolic set, with normalizing factors cleared, is semialgebraic, has no interior and has a finite arc decomposition. An arc of null tangencies would have $K$ identically zero on an integral curve of $X$ and would violate the four equations above. The tangencies on the regular arcs form a semialgebraic set, hence are finite.

Apply the first part at each positive time. To realize a tensor path, first suppress it near zero with a time cutoff, making arbitrarily small uniform error. Start on a compact interval $[a,1]$ on which the cutoff target vanishes at $a>0$. The polynomial family has uniformly bounded spatial derivatives there. R2258 gives the physical realization with unchanged section at $a$, so extend it by $Q$ on $[0,a]$. A diagonal choice proves the assertion. In particular one gets strict descent from $Q$ toward the original metric if the error there is positive. Neither the admissible step nor its decrease is uniform in the approximating centers. Consequently the statement gives no convergence rate and does not itself pass the tangent property back to $P$.
