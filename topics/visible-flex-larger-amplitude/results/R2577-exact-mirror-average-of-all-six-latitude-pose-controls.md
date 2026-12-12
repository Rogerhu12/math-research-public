# R2577. An exact convex test on four mirror points for all six rigid motions of a material latitude

**Proved.** Let $X(x,q)$ be the three-dimensional angle-exact sphere of R2569 at any clock, with the fixed metric $g=E\,dx^2+2F\,dx\,dq+G\,dq^2$ and the two material vertical mirrors. The assertions below also apply to any regular ring of another twice-mirrored surface with $|X_q|^2=G$. Every rigid pose of each circle separately is allowed, with arbitrary angular velocity and translation relative to its neighbors. The convex calculation below describes **exactly the average of the four pulled-back error matrices** on every mirror orbit. Its optimal worst spectral norm is therefore a necessary lower bound for the fully physical problem. A separate scalar test gives necessary and sufficient conditions on each ring in the mirror-preserving vertical-translation family.

Write a changed position as $Y=R(x)X+p(x)$. In body coordinates define $R^\top R'=[\omega]_\times$ and $R^\top p'=v$. Then
$$
 R^\top Y_q=X_q,\qquad R^\top Y_x=X_x+w,\qquad w=v+\omega\times X .
$$
Conversely any continuous $v,\omega$ integrate by these two ordinary differential equations to a true family of ring poses over a material interval. Smooth controls supported away from the waist and poles can be extended by constant poses over the end caps. No independent compatibility around longitude is introduced.

Use $S=E-F^2/G$, $T=X_q/\sqrt G$, $U=X_x-(F/G)X_q$. In the fixed target-orthonormal frame the error of the unaltered ring is $(a,b;b,0)$ with $a=|U|^2/S-1$ and $b=U\cdot T/\sqrt S$. Let $X=(\xi,\eta,\zeta)$. Pulling the four errors back to a common frame by the two material mirrors transforms the body translation as a polar vector and the angular velocity as an axial vector. The nontrivial pairs of components with matching mirror signs are $(v_x,\omega_y)$, $(v_y,\omega_x)$, and the remaining singleton $\omega_z$. Only $c=v_z$ survives the group average in the linear terms. Orthogonality of the signs in the squared term gives
$$
 \overline b=b+\frac{T_z}{\sqrt S}\,c,\qquad
 \overline a=a+\frac{2U_z}{S}\,c+
 \frac{A+2\zeta B+(\zeta^2+\xi^2)C+(\zeta^2+\eta^2)D+(\xi^2+\eta^2)J}{S},
$$
where
$$
 A=c^2+v_x^2+v_y^2,\quad B=v_x\omega_y-v_y\omega_x,\quad
 C=\omega_y^2,\quad D=\omega_x^2,\quad J=\omega_z^2 .
$$
For example the first nontrivial squared contribution is $(v_x+\zeta\omega_y)^2+\xi^2\omega_y^2$. The second is $(v_y-\zeta\omega_x)^2+\eta^2\omega_x^2$, and vertical rotation contributes $(\xi^2+\eta^2)\omega_z^2$.

The exact feasible set of these six averaged coefficients is
$$
 C,D,J\ge0,\qquad
 \begin{pmatrix}A&c&B\\c&1&0\\B&0&C+D\end{pmatrix}\succeq0 .
$$
Necessity is Cauchy–Schwarz on $(v_x,v_y)$ and $(\omega_y,-\omega_x)$. Conversely if $C+D>0$, choose the two indicated angular velocities with those squares, take a vector in their signed direction with dot product $B$, and fill its perpendicular component until its squared norm is $A-c^2$. Positive semidefiniteness permits exactly this. If $C+D=0$ the block forces $B=0$. Any horizontal translation of length $\sqrt{A-c^2}$ works. Choose either sign of $\omega_z=\sqrt J$. This proves sufficiency with one twist common to all points of the circle. The pointwise inequalities
$$
 -\delta I\preceq
 \begin{pmatrix}\overline a&\overline b\\\overline b&0\end{pmatrix}
 \preceq\delta I
$$
are affine matrix inequalities in this same convex set. Their optimum over finitely many or all longitudes bounds the largest actual relative Gram error for **every** rigid pose history on that ring, since pulling back preserves the norm and taking an average cannot increase it. An averaged optimizer can still have larger errors before averaging.

**A two-longitude lower bound independent of all six pose sizes.** Set $m=T_z/\sqrt S$. The exact minimum of $\sup_q|b(q)+m(q)c|$ over real $c$ is
$$
 \max\left\{
 \sup_{m(q)=0}|b(q)|,\quad
 \sup_{|m(q)|+|m(p)|>0}
 \frac{|m(q)b(p)-m(p)b(q)|}{|m(q)|+|m(p)|}
 \right\},
$$
where a supremum over an empty set contributes zero. For a trial price each nonzero-slope longitude specifies a closed interval for $c$. The displayed pair bound is exactly their pairwise-intersection condition. Any one of the intervals is compact. Pairwise intersection of intervals then gives a common point even for a continuum of longitudes. The zero-slope conditions handle the rest. Because every spectral norm bounds its mixed entry, this calculation is a full six-pose test. Two actual angles with separated intervals suffice for a witness.

**Constructing the mirror-preserving changes.** Take $Y=X+h(x)e_z$, $c=h'$. Then $\overline a$ and $\overline b$ equal the true entries with $A=c^2$ and $B=C=D=J=0$. At $\delta>0$, exact feasibility is the intersection over $q$ of the two scalar quadratic inequalities
$$
 (b+mc)^2\ \pm\ \delta\big(a+2U_zc/S+c^2/S\big)\le\delta^2 .
$$
At $\delta=0$ both entries must vanish. On $|c|\le H$, deleting $c^2/S$ changes the operator price by at most $H^2/\min_q S$. The resulting affine-in-$c$ price has interval sublevels. On a fixed smooth radial coordinate and compact regular annulus, if there are continuous admissible choices $c_-,c_+$, zero near the ends, with strict uniform slack for this quadratic allowance and $\int c_-\,dx\le0\le\int c_+\,dx$, a convex combination can be chosen with zero integral. Indeed solve the scalar linear equation for its mixing weight. With strict integral signs the solution is continuous in a clock parameter. Smoothing the two choices inside the slack, with the zero end collars kept, preserves strict signs. Their primitive is an actual spatial $C^2$ height on the same surface and fixes all the jets on its end collars. One can use a single common smooth material radius across the shoulder–cap join. A clamped quintic height with its first three and last three control coefficients zero gives exact matching through second order at its two ends. In the current physical tests the height itself, its derivative, and its second derivative also vanish at both poles and at the waist. A uniform-in-time strict price and global curvature bounds for the altered B surfaces remain to be tested.

The two difficult physical inputs are R2569's $.972$ five-layer and $31/48$ four-layer spheres. The numerical implementation first differentiates the actual three-dimensional Fourier primitive at shifted angular grids. It fits and reintegrates the vertical center at three radial resolutions, exports the resulting complete physical mesh, and compares the independently measured peak and Frobenius RMS. It also evaluates the two-longitude test and finite supporting inequalities of the full convex block. The latter floating-point tests are numerical diagnostics. The formulas above give the exact finite witnesses to enclose if any numerical price straddles the target.
