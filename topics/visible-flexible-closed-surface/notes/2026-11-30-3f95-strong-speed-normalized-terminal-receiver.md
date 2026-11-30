# A circular terminal receiver with prescribed meridian speed on the frozen R327 bridge

Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC. The construction uses the selected run's literal h12 reference and its two native endpoint germs. It defines a new circular upper receiver joined to the accurate opposite-slope R329 disk. Its free boundary is the material latitude $t=18/25$. Attaching this boundary to the noncircular inlet requires its own six physical traces and complete bridge proof. The script checks the current measured mismatch there.

## The physical meridian and the actual upper disk

Put $s=Lt$, $L=\operatorname{binary64}(1.23)$ and $(e,g)$ for the original diagonal target coefficients. Let $r_*=\sqrt g$, $d=e-(r_*')^2$, where the prime is the physical $s$ derivative. Use the rising branch. Write $r_c=27/40+L(1-t)$ and $w_c=.000055\,(.5/r_c)^{17}$ with rational decimal constants. Put $a=.998$, $b=.99975$, $c=1-1/40000$, $d_1=1-1/80000$, all exact rationals. The function $h_{u,v}(t)$ is the clamped quintic smoothstep $S_5((t-u)/(v-u))$. Write $w_b$ for the old binary native germ, with its own literal radius and amplitude. Define a squared speed
$$
 E_v=e+h_{c,d_1}(w_c^2-w_b^2).
$$
The support of this adjustment starts strictly inside the pure native germ. Before $a$, let $x=r_*'$ and $y=\sqrt d$. On $[a,b]$ set
$$
 y=(1-h_{a,b})\sqrt d+h_{a,b}w_c,\qquad x=-\sqrt{E_v-y^2}.
$$
From $b$ onwards set $y=w_c$ and $x=-\sqrt{E_v-y^2}$. Thus $d>0$ is only required through $b$. The change of the original native target close to the right cusp need not admit a low-curvature exact meridian of revolution. In particular the analytic construction never divides by $\sqrt d$ on that cusp. In the first transition the program verifies $r_*'<0$ throughout, which makes the two formulas for $x$ and their first derivatives agree at $a$. The quintic has zero first and second derivatives at both ends. These facts and positive square roots give a $C^1$ meridian velocity. Equivalently its tangent angle has a continuous first derivative. This suffices for the required $C^2$ position.

Integrate the actual speed from the accurately placed physical cap,
$$
 R(t)=27/40-L\int_t^1x(\xi)\,d\xi,\qquad
 Z(t)=31/20-L\int_t^1y(\xi)\,d\xi,\qquad
 X=(R\cos u,R\sin u,Z).
$$
For $t\ge d_1$ the speed is exactly $(-1,w_c)$ and its derivative is $(0,17w_c/r_c)$. On that whole neighborhood $R=r_c$ and $Z$ is the exact continuation of [the R329 physical round disk](2026-11-30-3f95-strong-opposite-slope-round-receiving-disk.md). All position, first and second traces agree, including the mixed angular derivative. On the full new annulus the actual coefficients are $(E_v,0,R^2)$. The new position retains the angular shift and rotation symmetry required by the original phase action. Its two boundary positions in the meridian plane are outcomes of the integral and must be evaluated on the actual data.

## Correlated one-dimensional enclosure

Beyond $.095$, the reference contains the full exponential lift of the 80 threefold harmonics, the full h12 spline and printed right Hermite germ. The material curve correction has compact support below $.095$. In the rotating Cartesian basis the mode with scalar coefficients $(R_k,T_k,Z_k)$ contributes the angular derivative
$$
 \big(-(kR_k+T_k)\sin ku,\ (kT_k+R_k)\cos ku,\ -kZ_k\sin ku\big).
$$
At the 181 specified half-sector midpoints the cosines at all positive integer frequencies through 160 in the variable $3u$ have zero mean. Products of the actual modes, including the 80th, are therefore integrated exactly by their diagonal Parseval sums here. This equality holds for the mathematical 181-point target. The numerical sampled observer calculates the original trigonometric sum separately.

Let $R_0$ be the radial constant mode. Write $G=R_0^2+A$ and $E=(R_0')^2+B$ for the unblended means, including their literal $2^{-60}$ shifts. The double prime on $G$ uses $\langle U_s,U_s\rangle+\langle U,U_{ss}\rangle$ with its factor two. Stable quantities are
$$
 \Delta=\frac{A}{\sqrt G+R_0},\quad
 H=\frac{A'/2-\Delta R_0'}{\sqrt G},\quad
 H'=\frac{A''/2-\Delta R_0''-H(R_0'+r_*')}{\sqrt G}.
$$
Thus $r_*'=R_0'+H$, $d=B-H(2R_0'+H)$ and $d'=B'-2R_0''H-2r_*'H'$. All powers, signs and radial derivative frames in the finite polynomials come from the original rational Hermite/spline builder. The decaying exponentials have outward interval endpoints. No truncation of the 80 pairs enters these sums.

Between $a$ and $b$, integrate the signed radius drift relative to $r_*$ using
$$
 x-r_*'=\frac{y^2-d}{\sqrt{e-y^2}-r_*'}.
$$
Before $a$ that drift is constant. From $b$ to the native cap integrate against $r_c$ using $x+1=(1-E_v+y^2)/(1+\sqrt{E_v-y^2})$. The change of comparison radius at $b$ is paid by $(g-r_c^2)/(\sqrt g+r_c)$. For the tiny original endpoint transition it suffices to enclose $g$ and $e$ between their literal bare and native values, and to bound its physical first derivative. On $[1/4,3/4]$ the original exponential smoothstep has derivative at most $8$. On $x<1/4$ it is bounded by $\exp(4/3-1/x)(1/x^2+16/9)<2$; reflection covers the other end. The receiver curvature uses no second derivative of this switch.

Every new physical cell bounds $R,Z$, both speeds and their derivatives, the complete relative Gram operator, both principal curvature magnitudes, normal support, area and both size envelopes. From the outer cap to the inner ring the integral bounds are accumulated in order. Every unresolved cell is split into both children; the terminal count checks completeness. In particular the full angular Gram term is bounded through $(R-\sqrt g)(R+\sqrt g)/g$. The radial term is evaluated separately and the shear is identically zero. When all enclosures also give $x<0$, the entire rotational annulus and disk are one graph on a horizontal disk. Its two Hessian eigenvalues have absolute values $|xy'-yx'|/|x|^3$ and $|y|/(|x|R)$. Combining their maximum with the disk's $6.356$ bound gives a two-sided global reach lower bound for the receiver, including its outer rim. For a unit proximal normal $n$ at a graph point, its pairing with the tangent lift of every displacement inside the convex parameter disk is nonpositive. Taylor's integral remainder then gives $n\cdot(X(q)-X(p))\le H|q-p|^2/2\le H|X(q)-X(p)|^2/2$. This isolated receiver estimate cannot establish the normal tube of a new joined mother.

The script accepts a complete actual manifest or an existing four-file prefix and reads the selected h12 reference. It also reports a separately computed physical Gauss-integrated profile, a 181-angle target check and all six actual joining discrepancies on 421 angular sites, including all old spatial groups when the complete manifest is supplied.

~~~sh
python -u scripts/3f95_strong_speed_normalized_receiver.py --fixture
python -u scripts/3f95_strong_speed_normalized_receiver.py --manifest "$ACTUAL_MANIFEST" --output "$RUN/receiver.json"
~~~

For a possible change supported solely in $[a,b]$, the direct observer also measures two position moments from the angle controls $64v^3(1-v)^3$ and $(2v-1)64v^3(1-v)^3$, $v=(t-a)/(b-a)$. A simultaneous change of the two planar velocity components by this angle preserves the speed exactly. The source prints the singular values and the unconstrained linear weights required to match the actual parent latitude's mean radius and height. It accepts no such adjustment. The interval result additionally gives a bound independent of this two-function choice. Two meridians of equal prescribed speed and curvature bounded by $K$, with the same tangent at both ends of an arc of length $l$, have unit tangents differing in norm by at most $2K\min(x,l-x)$ at arclength $x$. Integrating gives a maximum relative endpoint displacement of $K l^2/2$. A displacement outside this ball cannot be obtained solely through a same-speed, doubly clamped change in that short window. A larger control interval or a free cap position is a different admissible position choice.

The first command is a synthetic full-80-mode identity and meridian test. Numerical estimates from earlier unsmoothed rotation and compact cubic-position trials do not certify this new position. The actual target identities, covered cells and terminal bounds belong to the output of the second command.
