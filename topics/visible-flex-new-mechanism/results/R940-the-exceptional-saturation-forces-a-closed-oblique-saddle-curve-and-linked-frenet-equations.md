# The exceptional saturation forces a closed oblique saddle curve

**Proved.** Let the compact connected closed image $S$ be smooth of reach at least $r$, with no open ball of radius $r$ missing it and touching at two different points. If the [arbitrarily cheap tube correction](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md) fails, then the simultaneous principal-curvature set $k_1=1/r,k_2=-1/r$ contains a smooth embedded **closed** curve $\Gamma$ whose tangent is **nowhere principal**. This replaces the open-subarc exception there. We also determine the two pressure densities and give global constraints on a pair of associated space curves. No regularity of the input markings is needed.

## The density on a local carrier

Use (3) of the linked proof. By its center localization all the nonzero positive pressure $F$ lies over simultaneous sites. They lie locally on a smooth regular arc in $S$, by the commutator argument in that proof. Use arclength $s$ on one such arc and let $T$ be its unit tangent. Use the normal $N$ and local orthonormal eigenframe $e_1,e_2$ of the shape operator $-DN$, in decreasing order. At simultaneous sites the covariant derivatives of the eigenvectors vanish because the shape operator has zero covariant derivative there and its eigenvalues are simple. Write
$$
      T=c e_1+d e_2,\qquad W=-d e_1+c e_2,\qquad c=\cos\theta,\quad d=\sin\theta.
$$
At the sites in question the geodesic curvature measured towards $W$ is $\kappa_g=\theta'$. A pressure with normal $N$ uses $u=\pm e_1$, one with normal $-N$ uses $u=\pm e_2$. Denote the two positive position measures by $F_1,F_2$ and their sum by $\mu$.

These measures have locally bounded-variation densities in arclength. For detail apply the projection argument of the cheap correction proof to the vector-valued matrix measure $N\otimes(e_1\otimes e_1 F_1-e_2\otimes e_2 F_2)$ localized by a smooth cutoff equal to one in the smaller patch. Choose finitely many $v,e$ for which contractions with $v\otimes e\otimes e$ span all the needed components, taking $e$ in an open cone of directions whose projection on the arc has derivative bounded away from zero. Such spanning follows by polynomial dependence. The projected densities are locally of bounded variation; pulling them back multiplies by a smooth Jacobian, preserving this property. Taking components in the smooth frame gives the assertion. In particular the densities stay locally bounded even at zeros of $cd$.

In (3) test with a normal variation $fN$, constant along normal lines before cutting off. Its only nonzero differentiated scalar test terms are, up to the factor $-r$,
$$
        \int \nabla^2_S f:(e_1\otimes e_1\,dF_1-e_2\otimes e_2\,dF_2),
$$
by the normal variation formula of the [transport proof](./R940-principal-and-asymptotic-transport-on-arbitrary-closed-contact-sets.md). All remaining terms are measures on $S$ applied to $f$. This includes the possibly arbitrary value measure in the separation argument.

Use smooth coordinates on $S$ normal to the arc, with signed transverse distance $v$ towards $W$. Test with $f=v^2 g(s)/2$ times a transverse cutoff equal to one near zero and supported in $|v|<\delta$, with $g$ compactly supported in the arc. Let $\delta\to0$. The value terms vanish and the Hessian on the arc is purely transverse. Hence $d^2 F_1=c^2 F_2$ and
$$
                 F_1=c^2\mu,\qquad F_2=d^2\mu .
$$
The signed tensor in the Hessian integral has components $(\cos 2\theta,-\frac12\sin 2\theta,0)$ in the $TT,TW,WW$ slots times $\mu$. Next take $f=v g(s)$ with the same cutoff. Its $TT,TW$ Hessians are $-\theta'g,g'$ on the support. As before the value terms tend to zero. Consequently, with $b=\sin 2\theta$,
$$
                 (b\mu)'=\tfrac12 b'\mu
$$
as distributions on the open carrier, including the gaps in the support. On each interval with $b\ne0$,
$$
                 d\mu=C\,|b|^{-1/2}\,ds,\qquad C\ge0 .                \tag{1}
$$
If such an interval has an endpoint in the patch with $b=0$, local boundedness forces $C=0$. Near any zero of $b$ take a small interval about it. Every component of the nonzero set meeting this interval has at least one zero endpoint in the larger patch, hence carries no mass. If any mass remains on the zero set, the bounded-variation density forces a whole subinterval of its support in that set. There $T$ is one fixed principal line and $x+rN$ or $x-rN$ is constant, producing a forbidden ball. Thus no zero of $b$ is in the support.

At every remaining support point (1) implies that an entire neighborhood along the carrier belongs to the support. The position support of the nonzero pressure is therefore a compact embedded smooth one-manifold without boundary. Take any component $\Gamma$. This proves the closed-curve assertion. The constant in (1) agrees on overlapping oriented charts because $|b|$ is independent of the choices of signs.

## Two offset curves

Choose an orientation of $\Gamma$ and choose each $e_i$ along it by requiring $c,d>0$. These are global smooth unit fields since neither projection vanishes. Let $\omega=N\cdot(e_1\times e_2)=\pm1$. In ambient arclength differentiation along $\Gamma$ the equations are
$$
       e_1'=c N/r,\qquad e_2'=-d N/r,\qquad N'=(-c e_1+d e_2)/r .
$$
The curves $P=x+rN$ and $Q=x-rN$ have velocities $2d e_2$ and $2c e_1$. They are regular embedded closed curves: repeated values would give two feet of a radius-$r$ ball. The balls about $P$ lie on one side of $S$ and those about $Q$ on the other. Hence
$$
          |P(s)-Q(t)|\ge 2r,
$$
with equality exactly for corresponding points. Indeed tangent open balls on opposite sides have their common boundary point on $S$ by continuity of signed distance, hence uniqueness of the feet applies.

Both curves have constant curvature $1/(2r)$ with principal normals $-N,N$ respectively. In particular each curve is the locus of centers of curvature of the other, and their paired tangents are perpendicular. The torsions with the Frenet convention $B'=-\tau n$ in each curve's own arclength are
$$
      \tau_P=-\omega\,c/(2rd),\qquad
      \tau_Q=-\omega\,d/(2rc).
$$
Indeed the binormals are $-\omega e_1,-\omega e_2$, so these identities follow by dividing the frame derivatives by $2d,2c$ respectively. Both torsions are nowhere zero, of the same sign, with product $1/(4r^2)$ at paired points. The straight segments between corresponding points give an embedded annulus by the tube and uniqueness of limiting feet. If $S$ is a sphere these two curves have linking number zero: $P$ contracts on its own side, for instance first moving a little down its normal segments and contracting on an embedded parallel sphere there, disjoint from $Q$.

This is a necessary configuration for positive first-order tube price on a smooth image with no double feet. No nonexistence of such a pair of curves has been used.
