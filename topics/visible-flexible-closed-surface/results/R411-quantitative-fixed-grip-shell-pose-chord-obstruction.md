# R411. A quantitative obstruction from the relative pose of the true grip and shell

Take the R407 material points $h=(.110999,.005)$ and $b=(.420,.005)$. The first lies strictly inside $H$, and the second lies on the static shell seam. At the phase $(\cos t,\sin t)=(-33/65,56/65)$, every deformation with the native relative placement of these two marks has normalized Gram maximum greater than $1.0597510755\,10^{-8}$. This also applies to all four R408 positions. The relative placement is invariant under the proper rigid transformation that registers the grip. This conclusion holds irrespective of the material-coordinate or temporal basis used in the interior. A physical change in the relative pose of the exterior and grip can remove this particular fixed-chord condition.

Let $\ell=.309001$, $y=.005$, and follow the material segment of constant $y$ from $h$ to $b$. Its squared $g_{48}$ length is at most $\ell\int g_{48,xx}\,dx$ by Cauchy–Schwarz. For each of the 48 native phases write $P_x=(X_x,Y_x,Z_x)$. The linear term $2(X_x-1)$ integrates to zero because $X=x$ at both endpoints. Therefore it suffices to integrate the nonnegative
$$
 D=(X_x-1)^2+Y_x^2+Z_x^2 .
$$

Here are the details of the fourth-order evaluation. At fixed phase, use $v=\theta p\,\mathrm{Re}(c_je^{it})$ and $b_2=\theta^2(1+r^2)m_2/(8q_0)$, where $m_2=\int_0^1p^2$ and $q_0=\int_0^1q$. On the positive transverse half take all integrals below from $y$ to $4w$, with $s$ the integration coordinate:
$$
 Z_1=-\int v,\qquad Y_2=-\int(b_2q-v^2/2),\qquad
 Z_3=-\int(b_2qv-v^3/6),\qquad
 U_2=2\int(s-y)(b_2q-v^2/2)+Z_1^2/2 .
$$
The sign in $U_2$ follows by integrating $2Y_2+Z_1v$ backwards from the rim. Put $A=aa''+(a')^2$. Since $Y=y+a^2Y_2+\cdots$, $Z=a Z_1+a^3 Z_3+\cdots$ and $X=x-aa'U_2+\cdots$, the contribution to $D$ through order four is
$$
 (a')^2 Z_1^2+A^2U_2^2+(aa')^2(4Y_2^2+6Z_1Z_3).
$$
All three longitudinal integrands are polynomials of degree at most 26 between each R407 taper and literal spline knot. Open Newton–Cotes integration at 27 rational abscissae is exact for them. The transverse partial-packet polynomial integrals and those quadrature weights are outward enclosed at integer scale $10^{39}$. Every temporal factor is an even trigonometric polynomial of degree at most four. Its mean on the eight phases $j\pi/8$ equals its mean on the frozen 48. The even Taylor tail starting at order six is bounded by one half the R407 radius-24 two-phase majorant for $E$. The numerator of that majorant includes both $D$ and the additional absolute nonnegative linear-term bound $2|X_x-1|$. Applying the single-phase bound and then taking a positive-weight mean suffices here. This gives
$$
 \ell\int g_{48,xx}\,dx< .095481623247336438.
$$

The two marks have longitudinal separation $\ell$. At the indicated phase the true transverse height of the grip has magnitude greater than $.0000791088109283564$. This follows from $Z_1$ at $a=1$ with error at most $4w(b\theta q_1+(1+b)\theta^3m_3/6)$, using the R407 upper bound on the compensator. Dropping the nonnegative transverse horizontal contribution already gives a squared physical chord greater than $.095481624259203966$. If $I\preceq(1+\epsilon)g_{48}$, this chord is at most $\sqrt{1+\epsilon}$ times the $g_{48}$-length of the marked path. The ratio of the two directed squared bounds proves the assertion.

Run `node scripts/3f95_strong_unequal_packet_marked_chord.cjs` from the topic root. The directed numerators at scale $10^{39}$ for the metric-path upper bound, physical-chord lower bound and relative lower bound are respectively 95481623247336437161909293316107667995, 95481624259203966498442172844723855287 and 10597510755712461301853689008029. The proof makes no endpoint-reflection assumption and leaves the R408 finite sub-part-per-million bounds valid.

## Relation to the full problem

Let $P_t$ have the relative placement of the two marked points at the stated single phase; no other part of $P_t$ needs to equal the R407 position. Every path from one mark to the other on that surface has physical length at least the Euclidean chord. The proof uses a particular material path as an upper bound for their intrinsic distance in $g_{48}$. In particular this error floor persists with arbitrary material changes in the interior that fix both marks, every signed Cartesian coefficient and temporal harmonic available, and no reflection restriction at the two endpoint phases. It is independent of reach and of any curvature estimate.

The floor lies below $10^{-6}$. It is compatible with the four genuinely sub-part-per-million families of R407/R408. R409 gives a different restriction involving orientation on an intrinsically elliptic patch at the two endpoint phases. Dropping the endpoint-reflection restriction alone leaves the present fixed-pose chord unchanged.

There is a constructive way to change the relative pose without changing the R407 material metric on the central band. Fix its original longitudinal position at $x=.110999$ and its original planar grip tangent, and in the cross section solve for a new turning angle of the three remaining positive packets while imposing $Z_H(.005)=0$ and horizontal closure. On this different central position the same squared chord is smaller than the squared length of the same original material path by more than $4.4352\,10^{-11}$. The directed computation fixes the 48-phase metric and gives a new boundary input for the outer shoulder. Completing the entire deformed inlay and certifying its remaining Gram entries and global geometry are separate tasks. The wider admissible problem permits a moving rigid pose of the complete exterior relative to the fixed grip.

The original marked-chord consumer is [3f95_strong_unequal_packet_marked_chord.cjs](../scripts/3f95_strong_unequal_packet_marked_chord.cjs), commit 0ce291559535741bd27a2914130856dd329b0fb4 and SHA-256 881767fc61c9065fd073fa40a3b8b79268436b09241f6977181cb7d8aa146c17. The independent central release uses [3f95_r262_unequal_fixed_grip_shell_chord_release.cjs](../scripts/3f95_r262_unequal_fixed_grip_shell_chord_release.cjs), commit 80bf288bae0a3aa3cb822670619e0d20a055a75a. The native first form, all static exterior pieces, the actual two marks, and the directed normalization are the ones defined in [R407](R407-unequal-packets-whole-one-part-per-million.md).
