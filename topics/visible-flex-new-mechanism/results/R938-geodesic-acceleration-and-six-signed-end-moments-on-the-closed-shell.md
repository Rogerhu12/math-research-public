# Geodesic acceleration and six signed spatial moments on the same closed shell

Give the moving annulus the fixed metric $ds^2+d(s)^2\,d\phi^2$. Fix any material meridian and any two of its labels $a<b$. Write $L=b-a$, $T=X_s$, $V=X_\phi$, $N=(T\times V)/|T\times V|$. For a $C^2$ immersion, the two tangential derivatives of the metric involving radial acceleration are

$$
\partial_s |T|^2=2T\cdot X_{ss},\qquad
\partial_s(T\cdot V)=V\cdot X_{ss}+\tfrac12\partial_\phi |T|^2 .
$$

In particular on an exact isometry $X_{ss}=kN$, and $|k|\leq 1/\tau$ when the shell has reach at least $\tau$. Conversely, if both tangential components of $X_{ss}$ vanish identically on a band and its starting circle has the correct first form, then the first identity gives $|T|=1$ throughout. The second gives $T\cdot V=0$ throughout. If in addition $V\cdot X_{s\phi}=dd'$ everywhere, integration gives $|V|^2=d^2$. This sufficiency concerns the three metric components only. Each assertion uses the physical two-jet and a single material chart.

Twice integrating the acceleration gives the two spatial vector moments

$$
T_b-T_a=\int_a^b kN\,ds,\qquad
(X_b-X_a)/L-T_a=\int_a^b ((b-s)/L)\,kN\,ds.
$$

For every fixed $u,v\in\mathbb R^3$ these imply

$$
\frac{\tau}{L}\left[u\cdot(T_b-T_a)
+v\cdot((X_b-X_a)/L-T_a)\right]
\leq \frac1L\int_a^b |N(s)\cdot(u+((b-s)/L)v)|\,ds .
$$

For a prescribed continuous normal trace these are exactly the joint support inequalities for the two vector integrals with a single measurable scalar acceleration bounded by $1/\tau$. Indeed the unit ball of $L^\infty$ is weak-star compact and convex. The moment map is linear and weak-star continuous. In each supporting direction the maximizing scalar is $\operatorname{sign}(N\cdot(u+((b-s)/L)v))/\tau$, with arbitrary admissible value at its zeroes. Finite-dimensional separation now proves the converse for the moment integrals. Existence of such a scalar for one meridian does not imply realization of the normal trace by a periodic surface.

For approximations one can directly integrate the **measured derivatives** of the three metric defects. With $e=|T|^2-1$, $f=T\cdot V$, $h=|V|^2-d^2$, their radial derivatives are $2T\cdot X_{ss}$, $V\cdot X_{ss}+T\cdot X_{s\phi}$ and $2(V\cdot X_{s\phi}-dd')$. If the two boundary values of one defect vanish, its absolute interior value is bounded by the smaller of the integrals of the absolute radial derivative from the two ends. Sampling these derivatives at finitely many points supplies search rows. A certified integral bound would require control between those points.

## Finite spatial step

Retain the actual 69-coordinate predecessor. Add three Cartesian components of a scalar basis of 18 clamped radial splines and 13 real angular modes on the same annulus. Removing the three basis functions at each clamped end makes every new field vanish through second order there. All hard data and every material label persist. The 702 new coefficients change the actual image. They allow the radial first form to change alongside the mixed and angular terms, with all three measured.

The new rows differentiate the same spatial two-jet at both original meshes. The differential of $N$ is determined by $\delta N\cdot T=-N\cdot\delta T$ and $\delta N\cdot V=-N\cdot\delta V$. For a current simple principal direction $z$ of unit first-form length, the corresponding curvature differential is $z^\top(\delta II-k\delta I)z$. A choice of eigendirection at a repeated eigenvalue selects a directional test. The actual finite trial recomputes both eigenvalues and both source ball signs. The opposite phase has its own diameter and nearest opposing triangle. Its diameter cannot be replaced by the reference diameter when bounding the interior branch of a displacement witness.

For each material angle on both optimization meshes the dual moment computation uses all acceleration nodes from the true first rim to the common middle circle, from that circle to the true last rim, and across the full free strip. The sampled trapezoidal model maximizes the signed support defect over $\max(|u_i|,|v_i|)\leq1$. Its resulting normals, two-trace data and selected support multipliers give actual new local search rows. Windings, continuous curvature and unsampled contacts are outside this finite test. A third complete triangulation checks trial steps independently of the two meshes forming the spatial Jacobian. All three remain finite observations.
