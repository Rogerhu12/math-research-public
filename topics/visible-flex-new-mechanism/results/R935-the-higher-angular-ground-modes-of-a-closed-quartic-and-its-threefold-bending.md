# The higher angular ground modes of a closed quartic and the complete threefold bending field

Consider the entire material sphere with $S=1-z^2$, $U=b+(1-b)z^2$ and $\rho=\sqrt{SU}$. Its position is $(\rho\cos p,\rho\sin p,z)$. Each calibration below chooses one $b$ before any loading starts. Its frozen metric is the Euclidean pullback of this position, including the two regular polar disks. The different angular ground modes choose different metrics.

## Ordered calibrations

For an integer $m\ge2$ take
$$
 V=a\cos(mp)e_r-\frac a m\sin(mp)e_\theta+c_0\cos(mp)e_z,\qquad
 c_0=-\frac{\rho a'+(m^2-1)\rho'a}{m^2}.
$$
The bearing and mixed first strains vanish directly. The radial first strain vanishes precisely when $a''+(m^2-1)(\rho''/\rho)a=0$. At a pole the regular branch is $a=S^{(m+1)/2}A(z)$ and the excluded branch has leading exponent $(1-m)/2$. The positive ground solution is even. The regular singular recurrence for the larger exponent has no positive-index resonance. It gives an analytic $A$ at each pole with nonzero limiting value.

Let $b_m$ be a zero of the ground eigenvalue of the corresponding Dirichlet energy on $(-1,1)$. Write $c=(1-b)/b$. For the Wronskian $W=\rho a'-a\rho'$ on the positive half interval, $W(0)=W(1)=0$ and $W'=-m^2 a\rho''$. The numerator governing the sign of $\rho''$ is strictly decreasing on $(0,1)$, by $(2PP''-P'^2)'=2PP'''$ for $P=\rho^2$. A ground zero therefore gives $W<0$ on $(0,1)$. The form derivative argument of the [twofold calibration](R935-a-unique-twofold-calibration-and-a-second-order-bending-of-the-whole-quartic.md) applies with factor $m^2-1$. In detail $\partial_c(\rho''/\rho)=(\rho^2\ell')'/\rho^2$ with $\ell'=z/(1+cz^2)^2$, using the harmless constant normalization $\rho^2=(1-z^2)(1+cz^2)$. Integration against $a^2$ gives $-\int ((a/\rho)^2)'\rho^2\ell'>0$ on the half interval. The ground eigenvalue thus crosses strictly down as $c$ increases. At $b=1/2$, $\rho''/\rho<0$ off the equator, so the ground energy is strictly positive. At $b=b_m$ the trial $a_m$ gives negative ground energy for order $m+1$, since $\int(\rho''/\rho)a_m^2=\int(a_m')^2/(m^2-1)>0$. Induction from the proved second ground gives a unique $b_m$ for every $m$ and $b_m<b_{m+1}<1/2$. For each fixed $b<1/2$ there is an open region with $\rho''/\rho>0$. A fixed interior trial supported there has negative energy for all sufficiently large $m$. Consequently $b_m\uparrow1/2$. These are distinct static calibrations.

In the unit material coordinates $\zeta=n_x+in_y$, $R=\sqrt U$ and $C=c_0/S^{m/2}$ the genuine global velocity is
$$
 V_x+iV_y=\frac{m-1}{2m}A\zeta^{m+1}+
 \frac{m+1}{2m}SA\overline\zeta^{\,m-1},\qquad
 V_z=C\operatorname{Re}\zeta^m,\qquad
 C=\frac{m(m+1)zRA-S[RA'+(m^2-1)R'A]}{m^2}.
$$
This follows by rotating the cylindrical components into a fixed Cartesian frame. The polar expressions have all spatial derivatives on both disks.

## A threefold image witness

Use $m=3$. At the middle quartic the entire centered third volume moment tensor vanishes by central symmetry. For a shape derivative with velocity $V$ the derivative of the centroid vanishes by the angular integral against the first and zeroth harmonics. Pair the differentiated third tensor with the real harmonic $\operatorname{Re}(x+iy)^3$. More generally the corresponding degree-$m$ moment derivative before centering is
$$
 \pi\int_{-1}^1 \rho^{m+1}(a-\rho'c_0)\,dz
 =\pi\int_{-1}^1\rho^{m+1}a
 \left[1-\frac{P''}{2m^2}+\frac{(m-2)(m+1)}{m^2}\rho'^2\right]\,dz .
$$
The normal derivative of volume gives the first equality. Substitute $c_0$ and integrate the $\rho^{m+2}\rho'a'$ term by parts to get the second, with zero endpoint contributions. The true quartic has $P''=2(1-2b)-12(1-b)z^2<2$. If $A>0$ the displayed derivative is positive, also for the retained numerical seed defined by a true polynomial and this exact $c_0$. Sufficiently small nonzero loads of a regular path starting with this velocity have a nonzero third tensor. Its norm is invariant under both proper and improper rigid motions after centering. This certifies strictly positive image discrepancy somewhere along a path that also contains the middle quartic. For finite paths the initial material ratio still uses the actual diameter of the *initial* configuration. The equatorial pair at $p=0,2\pi/m$ yields the first-order chord lower bound $|t|a(0)\sin(\pi/m)+O(t^2)$ after any rigid registration, by the reverse triangle inequality.

## The zero and sixth harmonics as one physical field

Set $k=2m$, $v=m-1/m$, $E_c=a'^2+c_0'^2$, $E_s=a'^2/m^2$ and use coefficients of the forced equation $L_XW_2=-dV^\top dV$ in the cylindrical frame. The $k$-th harmonic has
$$
 A_k=\frac{v^2a^2+m^2c_0^2}{4\rho},\qquad
 D_k=\tfrac12(vaa'+m c_0c_0'),\qquad B_k=-(E_c-E_s)/4 .
$$
Its radial, azimuthal and vertical functions $f,q,h$ satisfy $q=(A_k-f)/k$ and
$$
 k^2h=\rho A_k'-\rho'A_k-kD_k-\rho f'-(k^2-1)\rho'f .
$$
Putting $f=-A_k/(k-1)+w$ gives
$$
 w''+(k^2-1)(\rho''/\rho)w
 =\frac{k}{k-1}A_k''+k(\rho''/\rho)A_k-kD_k'/\rho-k^2B_k/\rho .
$$
This follows by substituting the bearing equation into the mixed row and then using $\rho'f'+h'=B_k$. The axisymmetric radial function is $-A_k$ and its vertical derivative is $-(E_c+E_s)/4+\rho'A_k'$. A numerical solution of the even sixth-mode weak system records its own spectrum and radial residual. Existence of the first-order ground mode alone gives no conclusion about exact invertibility of this new sixth-mode operator.

Write $w=S^{(k+1)/2}W$ and $F=(v^2SA^2+m^2C^2)/(4R)$. Then
$$
 (W_2)_x+i(W_2)_y=-S^{m-1}F\zeta+\frac{k-1}{2k}W\zeta^{k+1}
 +\left[-\frac F{k-1}+\frac{k+1}{2k}SW\right]\overline\zeta^{\,k-1},
 \qquad (W_2)_z=H_0+H_k\operatorname{Re}\zeta^k.
$$
Let $T=-zR+SR'$, $B=-(m+1)zA+SA'$, $E=-mzC+SC'$, $G=-(k-1)zF+SF'$ and $J=-(k+1)zW+SW'$. The regular coefficients are
$$
\begin{aligned}
 H_0'&=S^{m-2}\{-[(1+1/m^2)SB^2+E^2]/4+TG\},\\
 k^2H_k&=\tfrac k2v(1+1/m)zA^2-\tfrac k2vSAA'-\tfrac{km}2CC'
 +\tfrac{k}{k-1}RF'+kR'F-RJ-(k^2-1)TW .
\end{aligned}
$$
Substitution in the vertical component cancels its apparent $S^{-1}$ term by $4RF=v^2SA^2+m^2C^2$. The two radial derivatives and position in the finite source derive from the same retained polynomials. The vertical primitive has one fixed integration constant. The two angular cubic stress channels are read from the unprojected solution on an independent quadrature rule.

The physical solver selects a positive amplitude, returns from that noncircular shape to the undeformed middle and follows its conjugate under one material/ambient angle, with the [two smooth clocks](R935-two-conjugate-legs-of-a-quartic-bending-and-its-unprojected-polar-correction.md). The sign-reversed bare path is already included up to conjugation through $\pi/m$. The finite double-mode field is even under this conjugation. Subsequent three-dimensional corrections have independent Cartesian coefficients, with endpoint and intermediate dependence $s^3$ and $s^3(1-s)$. Both legs are fully replayed. The initial search and all accepted updates use a joint merit for actual registration, full relative Gram, curvature and both ordered normal balls. The sampled initial diameter used in these proposals is a lower bound. Final whole-sphere interval enclosures on that initial shape give a separate upper diameter and two-handed material lower certificate. The program rechecks both legs at the resulting conservative radius and records the time-polynomial bounds on independent spatial labels. All fields, both angular registrations, the static coefficient and finite residuals are retained. A macroscopic exact bending is open.
