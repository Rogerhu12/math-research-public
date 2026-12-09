# R1460 — A shifted-wave estimate extends the fixed Fejér collar to width .95

**已证明 / proved, 2026-12-09, Astra-larger-6b811939-20261207.** The same actual periodic immersion as R1457 admits complete Fermi coordinates on $|s|\le.95$, with
$$g=ds^2+\cosh^2(cs)dq^2,\qquad c=329/500,\qquad \|S\|\le334/125.$$
This is an extension of its existing immersion with unchanged waist and curvature, not a different physical input. The expanded belt's Euclidean embedding, normal tube, support, diameter and closed-cap connection are not asserted.

## 1. Fix the same exact initial curve

Use the R1457 waist of arclength period $2\pi$ and turning function
$$\varphi=q+.57\sin2q+.114\sin4q+\frac{.076}{6}\sin6q.$$
Its curvature is
$$n(q)=\varphi_q=\frac6{25}+\frac{38}{125}(1+\cos2q)^3.$$
It decreases from $P=334/125$ to $6/25$ on $[0,\pi/2]$. Put
$$u(q)=\int_0^q\sqrt{n(w)^2+c^2}\,dw,\quad
L=u(\pi/2),\quad \Omega(u(q))=2\arctan(n(q)/c).$$
The scalar initial angle is even and $2L$-periodic; the full Cartesian waist has period $4L$ in $u$.

The construction of [R1404](R1404-a-complete-sine-gordon-waist-with-embedded-band-and-normal-neighborhood.md) uses
$$\omega_{vv}-\omega_{uu}=-\sin\omega,\qquad
\omega(u,0)=\Omega(u),\quad\omega_v(u,0)=0.$$
The semilinear wave equation has a unique smooth periodic solution for every finite $v$: the forcing is globally Lipschitz, and its bounded value prevents finite-time growth in the usual integral equation. It is even in $v$.

The metric and principal curvatures, while $0<\omega<\pi$, are
$$I=c^{-2}\{\cos^2(\omega/2)\,du^2+\sin^2(\omega/2)\,dv^2\},$$
$$p=c\tan(\omega/2),\qquad -c\cot(\omega/2). \tag{1}$$
Initial frame/position data are exactly the closed R1457 curve. Periodicity and uniqueness of the compatible Cartesian frame equations preserve its trivial period monodromy. Thus we continue that same periodic surface.

## 2. Keep the shifted initial average

The d'Alembert formula gives, for $v\ge0$,
$$
\omega(u,v)=\frac{\Omega(u+v)+\Omega(u-v)}2
-\frac12\int_0^v\int_{u-(v-t)}^{u+(v-t)}\sin\omega(x,t)\,dx\,dt.
$$
Consequently the global lower bound
$$B(u,v)=\frac{\Omega(u+v)+\Omega(u-v)}2-\frac{v^2}2
\le\omega(u,v) \tag{2}$$
needs no assumption on the sign of the solution. This retains the translated initial angles instead of replacing each by its separate minimum.

The complete rational calculation in §3 proves, for all real $u$ and $0\le v\le V=27/20$,
$$B(u,v)>.6534638413993655. \tag{3}$$
Before any first contact with $\pi$, (3) makes $\sin\omega\ge0$, and the same wave formula gives $\omega\le\max\Omega<\pi$. A first contact is therefore impossible. We obtain $0<\omega\le\max\Omega$ throughout the rectangle. From (1),
$$p\le P,\qquad c\cot(\omega/2)<1.941705<P. \tag{4}$$
Equality $p=P$ occurs on the initial major axis, so the uniform conclusion is $\|S\|\le P$, not a strict inequality.

## 3. The complete directed-interval calculation

The [self-contained kernel](../scripts/fejer_shifted_wave_width.js) uses integers with denominator $2^{64}$. Every multiplication, division and square root rounds outward. Machin's formula encloses $\pi$; trigonometry uses Taylor polynomials with the first omitted absolute term as remainder.

There are $N_q=2048$ equal quarter-waist intervals. Since both $n$ and $\sqrt{n^2+c^2}$ decrease there, left/right sums enclose every $u(q_i)$ and $L$. For the angle, use
$$\arctan x=\pi/4+\arctan((x-1)/(x+1)).$$
Here the transformed argument has absolute value below $.61$. The first 80 odd terms and the geometric bound for their remaining absolute tail enclose every $\Omega(u(q_i))$. No interpolated floating-point inverse is part of the proof.

Normalize $y=u/L$. Evenness and period two reduce (2) to $0\le y\le1$. Tile this interval into $N_y=512$ cells and $0\le v\le V$ into $N_v=270$ cells. In each cell, interval division encloses $y\pm v/L$. Folding modulo two and then reflecting about one gives the largest possible folded coordinate. Choose the first waist grid point whose *lower* enclosed normalized coordinate exceeds this largest value; the exact endpoint one is available if needed. Since $\Omega$ decreases, that point's lower angle is a valid bound throughout the cell. Combining the two angles and subtracting the upper $v^2/2$ proves (2) on the entire cell.

All **138240 cells** were evaluated, with no exclusions or early termination. For each $v$-cell let $B_j$ be the minimum over all its $y$-cells. The same calculation sums
$$W=\sum_j\frac{V}{N_v}\frac{\sin(B_j/2)}c,$$
which is a rigorous lower bound for the metric distance needed to reach $v=V$. All the enclosed half-angles lie in $(0,\pi/2)$, where sine increases.

With denominator $D=18446744073709551616$, the complete original return is:

| Quantity | Directed integer enclosure |
|---|---|
| $L$ | $[37328721048299198693,37357745564305730988]/D$ |
| Uniform lower angle | $12054280243717227422/D$ |
| Boundary-distance lower bound | $17663623586286454163/D>.9575469533108985$ |
| Negative principal-curvature upper bound | $35818134516016079696/D<1.941705$ |

The smallest certified cell is $(i,j)=(84,269)$. Its location is diagnostic; coverage is the full grid. The original run completed with $(N_q,N_y,N_v,V)=(2048,512,270,27/20)$. The prior R1457 budgets were not rerun or replaced.

~~~sh
node scripts/fejer_shifted_wave_width.js
~~~

Source SHA256: e7206c402819b3e8b2a5a2855d2010e6d3f6e69cc75e96b59d8bbff84b98fef4. The kernel contains only the independent rational waist, original budgets and elementary interval operations; no numerical surface array is an input.

## 4. Transfer to the full Fermi collar

For every path from $v=0$ to $v=V$, (1) gives length at least
$$\int\frac{\sin(B_j/2)}c\,|dv|\ge W.$$
The same holds for $v=-V$. Periodicity and the positive lower bounds for both metric coefficients also exclude finite-length escape in $u$. Hence every normal geodesic starting at the waist exists inside the regular metric strip for at least length $.95<W$.

On the simply connected lifted strip the waist is a geodesic, $K=-c^2$, and two distinct normal geodesics cannot first meet: a first intersection produces a simple triangle with two right waist angles, or a geodesic bigon; Gauss–Bonnet contradicts negative curvature. The same argument excludes a self-intersection of one such geodesic. Thus the normal exponential map is injective in this intrinsic lifted domain. Its transverse Jacobi field solves
$$J_{ss}=c^2J,\qquad J(0)=1,\quad J_s(0)=0,$$
so $J=\cosh(cs)>0$. Quotienting by the waist period gives the asserted entire Fermi cylinder and exact metric. This is intrinsic-coordinate injectivity; it does not establish injectivity of its Cartesian immersion.

All normal-geodesic points remain in the wave domain, so (4) applies to the entire Fermi collar. Further continuous spatial bounds and a genuine complete closed extension remain separate tasks.
