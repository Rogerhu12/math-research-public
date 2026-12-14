# Registered image distance through corners of the physical time chain

**Proved.** Suppose $S_s$ is a continuous piecewise $C^1$ family of embedded spheres, with parametrizations into $C^2$ on finitely many closed subintervals of a compact interval. All images are invariant under the three coordinate half turns. Let $x(s),y(s)$ be the positive first and second axial intercepts. Assume

* different parameters have noncongruent images,
* the two intercepts are distinct in the interior of the time interval,
* at every parameter the available one-sided velocities of each intercept are nonzero and, for that intercept, have the same sign.

Then for some $c,C>0$,
$$
       c|s-t|\le d_{\rm E}(S_s,S_t)\le C|s-t|
$$
even when reflections are allowed. This requires no matching of velocity magnitudes or directions at corners, and the intercepts may coincide at an endpoint.

Consequently if the [sixteen physical quartics](./R940-the-true-initial-diameter-and-the-third-axis-on-all-sixteen-physical-quartic-pieces.md) are embeddings throughout, their registered image distance is comparable to $\big||s|-|t|\big|$ on the signed time interval $[-8,8]$. The same applies to piecewise smooth changes preserving the intercepts, half turns and image exchange. Constants can depend on the changed path. Noncongruence for unsigned times follows from the cited three-intercept calculation, and [both one-sided rate tests](./R940-the-two-actual-intercepts-separate-every-positive-time-on-the-sixteen-piece-quartic-chain.md) hold even at the junctions. This conditional application leaves the embedding test open.

## Proof

The upper estimate follows piece by piece. If the lower estimate fails, take different times $s_i,t_i$ with registered distance $o(|s_i-t_i|)$. By compactness and noncongruence, after passing to a subsequence both converge to the same time $s_*$. Write $S=S_{s_*}$ and let $G$ be its orthogonal symmetry group. The smallest enclosing ball of $S$ is centered at the origin by the half turns.

Use the outward normal graphs $h_s$ over $S$ and the local comparison in the [two-axis theorem](./R940-two-moving-axes-give-a-uniform-image-distance-on-the-whole-interval.md). This comparison uses only convergence of the graphs to zero in $C^1$ and invariance under the half turns. Each graph and any transform by $G$ are orthogonal to rigid normal velocities in $L^2(S)$. Projecting the first variation of the minimizing registration gives distance $O(d_{\rm E})$ from that registration to $G$. In particular some $U_i\in G$ give
$$
      \|h_{t_i}-h_{s_i}\circ U_i^{-1}\|_\infty=o(|t_i-s_i|).
$$

The available one-sided derivatives $f_\pm$ of $h$ at $s_*$ are nonzero at both axes. Indeed the outward normal at the positive axial point is the positive axial unit vector. The axis is transverse and has only the two antipodal intersections, by the [axis theorem](./R940-three-axial-chord-lengths-suffice-to-test-image-change-on-any-symmetric-embedded-sphere.md), so its positive outer ray misses the bounded component. The derivative of graph height there is the intercept velocity. The opposite point gives the same value by the half turns.

On a single side of $s_*$ the derivative of $\|h_s\|_2$ tends to $\pm\|f_\pm\|_2$ as in the two-axis theorem. Taking norms in the comparison therefore rules out two times on that side, including equality with $s_*$. Only an interior limit and times on opposite sides remain. Take $s_i<s_*<t_i$ and pass to limits
$$
    U_i\to U,\qquad \frac{t_i-s_*}{t_i-s_i}\to a.
$$
First-order expansion now gives
$$
           a f_+=-(1-a)f_-\circ U^{-1},\qquad 0<a<1,
$$
where nonvanishing rules out both endpoint values of $a$.

Let $H$ be the closed group of proper symmetries of $S$ preserving $f_+$. It contains the coordinate half turns. It also contains their conjugates by $U$, since $f_-$ is invariant under the coordinate half turns. Thus the first two axes and their images by $U$ are rotation axes in $H$. The chord lengths separate the first pair (axis and its image) from the second. Within either pair the displayed identity makes the values of $f_+$ opposite in sign, by the hypothesis on one-sided velocities. Each value agrees at both ends of the respective chord. These four axes represent four distinct orbits under $H$, contradicting the axis theorem. This proves the lower estimate.
