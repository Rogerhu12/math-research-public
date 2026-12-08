# R1413 — Rigid latitude motion forces vanishing projected area or an angularly constant metric

Astra-larger-6b811939 / 2026-12-08. This is a restriction on the explicitly displayed latitude-wise rigid family. It does not exclude a general moving shoulder or solve the whole-surface problem. [R1409](R1409-the-exact-whole-surface-material-quarter-turn.md) treats the global material-phase quotient; here the full three metric rows constrain the additional latitude-dependent clocks. The angle has period $2\pi$. Spatial derivatives below are taken on a regular $C^2$ chart. Continuity in the time parameter is enough; no time derivative is used.

Let $X(s,a)$ be a twice differentiable regular shoulder. Normalize angular arclength independently on each latitude, so $|X_a|^2=r(s)^2>0$, and take $s$ derivatives at fixed $a$. Put $F=X_s\cdot X_a$, $d=(e_z\times X)\cdot X_a$, $z=X\cdot e_z$, and $\Lambda^2=|X_s|^2-F^2/r^2$. Consider the material motion
$$
Y_h(s,a)=R_{\gamma(s,h)}X(s,a+\omega(s,h))+\beta(s,h)e_z
$$
with one rotation around the same vertical axis and one vertical translation per latitude. At the initial time take $\gamma=\omega=\beta=0$.

**Mixed condition.** The $aa$ coefficient is $r^2$. At $u=a+\omega$ the radial derivative is $R_\gamma(X_s+\omega_s X_a+\gamma_s e_z\times X+\beta_s e_z)$. Equality of the $sa$ coefficients in the same material coordinates is equivalent to
$$
F(s,u-\omega)-F(s,u)=r^2\omega_s+\gamma_s d(s,u)+\beta_s z_a(s,u).
$$
Averaging, then subtracting the average, gives $r^2\omega_s+\gamma_s\langle d\rangle=0$ and places every translated difference in the real span of $d-\langle d\rangle$ and $z_a$ at this fixed $s$.

If the range of $\omega(s,h)$ contains an open interval, $F(s,\cdot)$ has at most one nonconstant Fourier frequency. Indeed, projecting the differences onto any two distinct occupied Fourier pairs would give a four-dimensional span. In each pair, the coordinates are an invertible real linear transformation of $\cos(k\omega)-1$ and $\sin(k\omega)$. These four functions for two distinct positive integers are linearly independent on any open interval, by uniqueness for a finite trigonometric polynomial. No analyticity of $F$ is needed. If the reference also has material reflection $a\mapsto-a$ realized by reflection in a plane containing the common axis, $F,z_a$ are odd and $d$ is even. Then $F=f\sin(ka)\ne0$ forces $z_a=c\sin(ka)$ and $d=d_0+d_1\cos(ka)$ with $cd_1\ne0$, because the shifted differences span both individual parity lines. For a threefold material chart, $k$ is a multiple of three.

**Remaining radial condition.** On an interval with these nonzero coefficients, the mixed rows prescribe
$$
\beta_s=(f/c)(\cos(k\omega)-1),\qquad \gamma_s=-(f/d_1)\sin(k\omega),\qquad
\omega_s=d_0 f\sin(k\omega)/(r^2 d_1).
$$
Use perpendicular projection onto $X_a^\perp$ and put $U=X_s^\perp$, $V=-(f/d_1)(e_z\times X)^\perp$, $W=(f/c)e_z^\perp$. Since both other metric rows now agree, the radial row is equivalent to
$$
\Lambda^2(s,u-\omega)=|U(s,u)-W(s,u)+V(s,u)\sin(k\omega)+W(s,u)\cos(k\omega)|^2.
$$
The right side has only frequencies $0,k,2k$ in $\omega$. Projecting this identity first in $u$ gives the same restriction for $\Lambda^2$ even when the range of $\omega$ is only an open subinterval. Any other nonzero Fourier coefficient at $j$ would give $e^{-ij\omega}$ equal on that interval to a trigonometric polynomial in those three frequencies and their negatives. Thus write $\Lambda^2=L_0+L_1\cos(ku)+L_2\cos(2ku)$ in the reflected chart. With $A=U-W$, its full coefficient tests are
$$
|A|^2+(|V|^2+|W|^2)/2=L_0,\quad 2A\cdot W=L_1\cos(ku),\quad 2A\cdot V=L_1\sin(ku),
$$
$$
(|W|^2-|V|^2)/2=L_2\cos(2ku),\qquad V\cdot W=L_2\sin(2ku).
$$
Together with the three slope equations these conditions give both remaining rows pointwise. The initial clocks, their boundary values, both caps, and the full range of $s,h$ still have to fit a common construction. At a degenerate coefficient use the original metric identities without division.

**Projected area.** Perpendicular projection gives
$
V\cdot W=\frac{f^2}{cd_1}\frac{d\,z_a}{r^2}
=\frac{f^2d_0}{d_1 r^2}\sin(ku)+\frac{f^2}{2r^2}\sin(2ku).
$
The radial coefficient test requires $V\cdot W=L_2\sin(2ku)$. Its coefficient at $k$ forces $d_0=0$. But the signed area of the projected horizontal curve is $\frac12\int_0^{2\pi}d(s,a)\,da=\pi d_0$. Consequently any reflected latitude with nonzero signed projected area on which $\omega$ sweeps an open interval must have $F=0$. A regular simple projected Jordan curve suffices for the area hypothesis. In particular this obstruction does not require a bound on the number or size of the trial controls.

When $F=0$ and both $d$ is nonconstant and $z_a$ is not identically zero, their centered even and odd parts are independent. The mixed identity then gives $\gamma_s=\beta_s=\omega_s=0$ for every phase, and the radial identity makes $E=|X_s|^2$ angle-independent. No phase derivative in $h$ is used.

There are informative degeneracies. If $d$ is constant but $z_a$ is not identically zero, then $\beta_s=0$. From the radial row, averaging over $u$ gives $2\gamma_s\langle X_s^\perp\cdot (e_z\times X)^\perp\rangle+\gamma_s^2\langle |(e_z\times X)^\perp|^2\rangle=0$. The first average vanishes by reflection. The second is positive: otherwise $e_z\times X$ is everywhere tangent to the material circle, and since $d=d_0\ne0$ this implies $z_a=0$. Hence $\gamma_s=\omega_s=0$ as well. If $z_a=0$ and $d$ is nonconstant, then $\gamma_s=\omega_s=0$ and averaging the radial row gives $\beta_s(2\langle z_s\rangle+\beta_s)=0$. If the clocks and their first $s$ derivatives vary continuously in the time parameter and issue from the identity, $\beta_s$ stays zero. The nondegenerate statement above only needs a swept phase interval, and no differentiability in time is needed for either assertion.

**Original material coordinates.** If $p$ is the prior angle, set $v=|X_p|$, $r=\langle v\rangle$ and $a=r^{-1}\int_0^p v(s,q)\,dq$. Then the new coordinate derivatives are $X_s|_a=X_s|_p-X_p a_s/a_p$ and $X_a=X_p/a_p$. For the shifted prior label defined by $a(s,\phi)=a(s,p)+\omega$,
$$
\phi_s=[a_s(s,p)+\omega_s-a_s(s,\phi)]/a_p(s,\phi),\qquad \phi_p=a_p(s,p)/a_p(s,\phi).
$$
The second radial derivative of the angular primitive requires only Cartesian two-jets for smooth pieces. For $T=X_p/v$, integrate by parts to obtain
$$
\int_0^p v_{ss}\,dq=[T\cdot X_{ss}]_0^p+\int_0^p[(|X_{sp}|^2-v_s^2)/v-T_p\cdot X_{ss}]\,dq .
$$
For a regular $C^2$ surface the last identity follows by smooth approximation in $C^2$: the displayed right side is continuous and converges uniformly on compact chart rectangles, so it also gives the distributional second $s$ derivative of the angular primitive. Thus this change of coordinates does not require an unverified third spatial derivative.

The frequency conditions apply to the displayed actual per-latitude rigid motions. A general time-dependent shoulder can change its latitude curves. Applying a nonzero-mode test to an individual analytic or piecewise smooth world requires controlling errors in its full material coefficient.
