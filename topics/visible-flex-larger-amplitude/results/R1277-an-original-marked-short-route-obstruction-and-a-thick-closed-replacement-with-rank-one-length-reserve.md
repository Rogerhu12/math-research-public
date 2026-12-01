# R1277. A marked short-route obstruction on the helix tube and a thick closed replacement with a rank-one length reserve everywhere

## 1. A necessary inequality for every pair of labels

Fix a material metric $g$. If $F^*g_{\rm Eucl}\le g$ as quadratic forms, every rectifiable material path has image length at most its $g$-length. In particular $|F(p)-F(p')|\le d_g(p,p')$ for every pair. More generally the upper Gram bound $(1+\varepsilon)g$ gives the factor $\sqrt{1+\varepsilon}$. The following original pair fails this necessary condition for the prescribed terminal pose of the comparison in R1273. We then give a different explicitly closed input which satisfies it for *all* labels at *all* phases, with real normal-tube and macroscopic displacement bounds. The new input has a positive longitudinal metric deficit.

## 2. Two actual labels on the original input

Retain the notation of R1273, $b=1/4$, $\rho=69/200$, $\gamma(q)=(1+b\cos2q)e_r+b\sin2q\,e_z$, and the actual initial target $g=F_0^*g_{\rm Eucl}$ of its formula (5). The following proof works also for $\rho\in[.34,.35]$. The pair here is
$$
p=(\pi/2,\pi),\qquad p'=(3\pi/2,\pi)
$$
in the material $(q,v)$ of that formula. Its initial and terminal clocks must be accounted for. The integrand $\tau(s(q))W(q)$ depends only on $\cos2q$: this follows either by the displayed derivative and determinant formulas of R1273 or by the two symmetries of its center. It is $\pi$-periodic and symmetric about $\pi/2$. Thus $P(q)=\int_0^q\tau W\,dq-\Omega q$ has $P(0)=P(\pi/2)=P(\pi)=0$ and period $\pi$. Both original labels therefore have *physical* Frenet angle $\pi$ at both endpoints. At $q=\pi/2,3\pi/2$ the original Frenet normal is $+e_r$. At the terminal shifted center angles $\pi,2\pi$ it is $-e_r$. The actual terminal Euclidean distance of the pair is consequently
$$
2[1.01(1.25)+\rho]\ge3.205 .
\tag{1}
$$

There is a short actual initial surface path between these labels. Let $P_{\rm xy}$ be the speed of the planar projection of $\gamma$, $\alpha$ its horizontal tangent angle and $E=(-\sin\alpha,\cos\alpha,0)$. Then
$$
Z(q)=\gamma(q)+\rho E(q),\qquad \pi/2\le q\le3\pi/2
$$
lies on the initial tube since $E$ is a unit normal to the space tangent. It has exactly the two specified endpoints: at either end the horizontal tangent is $e_\theta$, so $E=-e_r=-N$. Its inverse material path is well defined even across a chosen angular seam by the diffeomorphic normal-circle chart of R1273. The horizontal derivative of $Z$ is $(P_{\rm xy}-\rho\alpha')(\cos\alpha,\sin\alpha,0)$ and the vertical derivative is $2bc$, with $c=\cos 2q$. Direct planar differentiation yields
$$
P_{\rm xy}^2=\tfrac54+\tfrac12c-\tfrac{3}{16}c^2,\qquad
\alpha'=\frac{\tfrac32+\tfrac32c-\tfrac3{16}c^2}{P_{\rm xy}^2}.
$$
For $-1\le c\le0$ the numerator minus $1.2 P_{\rm xy}^2$ is $.9c+.0375c^2\le0$. For $0\le c\le1$ the numerator minus $1.8P_{\rm xy}^2$ is $-.75+.6c+.15c^2\le0$. In the first region $P_{\rm xy}\ge.75$, and in the second $P_{\rm xy}\ge\sqrt{1.25}$. It follows that $A=P_{\rm xy}-\rho\alpha'\ge .33$ everywhere; an upper bound on $\alpha'$ suffices even where the projected curvature is negative. The tangent heading gains $\pi$ on this half period, since it is $q+\pi/2$ plus a $\pi$-periodic arctangent with positive radial denominator. With Jensen's inequality for $P_{\rm xy}$ and $\sqrt{A^2+B^2}\le A+B^2/(2A)$, we obtain
$$
d_g(p,p')\le\operatorname{length}(Z)
\le \pi\sqrt{37/32}-\rho\pi+\frac{\pi/8}{.66}<2.92.
\tag{2}
$$
Indeed the mean of $P_{\rm xy}^2$ is $37/32$ and $\int(2bc)^2\,dq=\pi/8$ on this half circle.

In particular the terminal coordinates (1) force a relative Gram error of at least $(3.205/2.92)^2-1>.20$ somewhere, as long as both terminal label positions are held. If each terminal coordinate moves by at most $\delta$ in a single rigid registration, the numerator becomes $3.205-2\delta$. At one part per million, equality with even the upper end of (2) would require $\delta>(3.205-\sqrt{1+10^{-6}}\,2.92)/2>.142$. This does not constrain an arbitrary free terminal pose on that metric, or the local isometric scattering of R1273. In particular the *different* pair witnessing macroscopic contraction in R1273 need not be coupled to prescriptions on this expanding pair.

## 3. A separate, completely specified nonplanar closed input

Choose $\epsilon=1/100$, $\rho=3/10$, and use the center
$$
C(q)=(\cos q,\sin q,\epsilon\sin2q),\qquad q\in\mathbb R/(2\pi\mathbb Z).
$$
Its regular plane projection is the unit circle and its height is a nonzero second harmonic. It lies in no plane: a linear relation on its coordinates and a constant would be a vanishing sum of distinct Fourier harmonics. It is embedded. Write $s$ for its true arclength, $\kappa,\tau$ for its Frenet curvature and torsion, and $T,N,B$ for its periodic oriented Frenet frame. The third component of $C'\times C''$ is one, so the frame is smooth even at zeros of $\tau$. We have
$$
1\le |C'|,\qquad |C''|\le\sqrt{1+16\epsilon^2}<1.001,\qquad
\kappa\le\sqrt{1+16\epsilon^2}.
$$
For two unequal points $q,q'$, writing $\Delta=q'-q$, the exact chord projection at its first foot is
$$
C'(q)\cdot[C(q')-C(q)]
=\sin\Delta\,[1+4\epsilon^2\cos 2q\cos(q'+q)] .
$$
The bracket is strictly positive. Thus a double normal can only have $\Delta=\pi$ modulo $2\pi$. There the two heights are equal and the chord length is exactly two. By the normal-bundle first-collision argument of R1273 §2 the center has reach at least $1/\sqrt{1+16\epsilon^2}>.999$.

Let $\alpha(t)=\pi t/2$, $\lambda(t)=1-.61\sin(\alpha(t)/2)$ for $0\le t\le1$. With $e(s,v)=N(s)\cos v+B(s)\sin v$, take the true world position
$$
\widetilde F_t(s,v)=\lambda(t)C(s)+\rho e(s,v+\alpha(t)).
\tag{3}
$$
Both periods hold for this single Cartesian map and all its derivatives. Freeze the actual initial metric $\widetilde g=\widetilde F_0^*g_{\rm Eucl}$. Each surface image is the full radius-$\rho$ normal tube around $\lambda(t)C$. Scaling the center leaves its unit normals in the same material directions. The whole signed normal map is therefore obtained by replacing $\rho$ by $\rho+z$ in (3), with the same angular and longitudinal labels. Its normal-bundle radius is at least $\min(\rho,\lambda(t)\operatorname{reach}(C)-\rho)>.268$ because $\lambda(t)\ge1-.61/\sqrt2>.5686$. This is an all-pairs bound on both signs of the signed distance. It also proves the reach assertion for the closed embedded surface. The initial diameter obeys
$$
2.6\le D_0\le 2(\sqrt{1+\epsilon^2}+.3)<2.601 .
\tag{4}
$$
The lower bound uses the two outward radial offsets at $q=0,\pi$, where $N=-e_r$. In particular the whole movie has strictly more than the required $.1D_0$ reach.

The no-shear comparison is exact after the constant angular change in (3):
$$
\widetilde F_t^*g_{\rm Eucl}
=H_t^2ds^2+\rho^2(dv+\tau ds)^2,\qquad
H_t=\lambda(t)-\rho\kappa\cos(v+\alpha(t)),\qquad
H_0=1-\rho\kappa\cos v.
$$
Here $H_t>.5686-.3003>0$. Uniformly on the complete torus,
$$
H_0-H_t
=.61\sin(\alpha/2)+\rho\kappa[\cos(v+\alpha)-\cos v]
\ \ge\ (.61-.6006)\sin(\alpha/2).
\tag{5}
$$
This includes the initially vanishing deficit and is strictly positive at every point for $t>0$. Consequently $\widetilde g-\widetilde F_t^*g_{\rm Eucl}=(H_0^2-H_t^2)ds^2$ is positive semidefinite of rank one for every $t>0$, and is zero initially. All material paths, not only certain meridians, obey the length inequality in §1. Thus for every pair of labels and every time the new world chord is at most their distance in this single preselected initial metric. The two rows involving the $v$ derivative are already exact.

For a macroscopic witness use $q=0,\pi$ at $v=\pi$. At either station $N=-e_r$. The binormal there is $(e_z-2\epsilon e_\theta)/\sqrt{1+4\epsilon^2}$, with its own local $e_\theta$ at each station. The initial half chord is $1.30$. At $t=1$ the shifted normal equals $-B$ at both stations, giving half chord
$$
\sqrt{\lambda(1)^2+\frac{4\rho^2\epsilon^2}{1+4\epsilon^2}}<.570 .
$$
The difference of half chords is greater than $.730$ for any rigid registration, including reflections; by (4) it exceeds $.2D_0$. The terminal diameter is at most $2(\lambda(1)\sqrt{1+\epsilon^2}+.3)<1.740$. Together with (4) this gives Hausdorff image separation modulo every Euclidean motion greater than $.430$. All these estimates belong to (3) on its own initial metric.

The replacement changes the actual center, the clock, and the fixed metric once. The negative-domain transversality of R1273 has not been transferred to it. Equation (5) identifies the remaining pointwise length to be supplied by a real three-dimensional return. Shortness pays the material distance obstruction, but neither a rank-one deficit nor the strict reach margin gives a $C^2$ isometric correction with that margin.
