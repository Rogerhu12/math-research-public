# Opposite material midpoints on a spatial transverse geodesic

Use the [translating full turn](R938-a-translating-complete-turn-with-two-rigid-caps-and-exact-longitudinal-length.md), with central metric $A(u,p)^2du^2+dp^2$, material transverse arclength $p$ of period $P$, and $A=1+h(p)\alpha'(u)$. The entire period satisfies $P<.520$. For an exact $C^2$ isometric immersion of this cylinder having reach at least $\tau$, fix one $u$ and write $Y=X(u,\cdot)$, $\omega=2\pi/P$. This section is a unit-speed geodesic, so $|Y''|\le1/\tau$. Its opposite midpoints $m(p)=[Y(p)+Y(p+P/2)]/2$ satisfy
$$
\operatorname{diam}m\ \le\ \frac{2}{\omega^2}\sqrt{2(\tau^{-2}-\omega^2)\left(\frac12-\frac{\pi^2}{24}\right)}.
$$
If $\tau^{-1}<\omega$, there is no such section. These conclusions require the exact metric. A pointwise bound on the metric error alone does not control the realized geodesic acceleration.

Write the real Fourier expansion $Y=c_0+\sum_{n\ge1}(c_n\cos n\omega p+s_n\sin n\omega p)$. Applying Parseval to $Y'$ and $Y''$ gives
$$
\frac{\omega^4}{2}\sum_{n\ge2}n^2(n^2-1)(|c_n|^2+|s_n|^2)\le\tau^{-2}-\omega^2.
$$
Only even modes contribute to $m-c_0$. The two-component sine/cosine evaluation vector at each mode has norm one. Cauchy–Schwarz and the absolute convergence supplied by the previous inequality bound $|m(p)-c_0|$ by the right side of the diameter estimate divided by two. Indeed
$$
\sum_{j\ge1}\frac1{4j^2(4j^2-1)}
=\sum_{j\ge1}\left[\tfrac12\left(\frac1{2j-1}-\frac1{2j+1}\right)-\frac1{4j^2}\right]
=\frac12-\frac{\pi^2}{24}.
$$
At a given material section and four opposite labels, the norm of the difference of the midpoints is convex in the four Cartesian positions, so it can be used with a finite affine position update. It places a budget on the actual noncentral motion allowed by curvature. The [planarity and central symmetry result](R938-planar-or-centrally-symmetric-transverse-sections-force-the-original-fold.md) explains why setting this difference identically to zero also loses a necessary shape freedom.

## A spatial closed comparison section

Let $(y(p),h(p))$ be the original smoothed stadium section with positive $y$ tip at $p=0$. At a fixed raw axial position, use its oriented frame $e_y,N,T$. For $|b|<1$ prescribe
$$
z_p=b\cos(2\omega p),\qquad
V=\sqrt{1-z_p^2}\,(y'e_y+h'N)+z_p T .
$$
Its speed is one. The plane summand changes sign when $p$ advances by half a period. The remaining summand integrates to zero on the full period. The curve determined by this velocity and its original $p=0$ position is closed. For $b\ne0$ its opposite midpoint has nonconstant velocity $z_pT$. It is nonplanar, since a constant vector perpendicular to all $V$ would by the sum at opposite labels be perpendicular to $T$, then by their differences be perpendicular to the span of the original plane tangents. Smoothly cutting off $b$ in the axial coordinate and in time preserves the cap germs and initial field. This supplies real interior comparison shapes. It fixes transverse speed for this profile and carries no claim of the other two metric equations.

In the attached finite use, the small plane velocity correction on the first half-period is interpolated by a cubic Hermite polynomial on each interval, then integrated. The opposite half uses the negative copy of that same velocity. The axial component is the periodic sine primitive. All six spatial partials come from that position formula. The narrow joining region of the rounded section uses the same finite positive arclength primitive in evaluation and differentiation. In the two axial transition strips and at intermediate times the implementation interpolates two Cartesian fields. General Cartesian controls are then added to the transferred field. The measured Gram, both principal curvatures and the two ordered normal balls are thus required throughout the numerical shell. The observed opposite labels are their canonical floating representations, with their actual material coordinates available in the state.
