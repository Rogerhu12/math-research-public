# R3529. Sharp cubic interpolation on a trigonometric mesh

Let $f$ be real trigonometric of degree at most $n$, $M=\|f\|_\infty$, and $0<nh\le\pi$. On $[0,h]$ use the ordinary polynomial interpolant $P$ of degree at most three through $-h,0,h,2h$. Then
$$
 |f(sh)-P(sh)|\le \frac{16}{9}(1+s)s(1-s)(2-s)\,E(nh)\,M,\quad 0\le s\le1,
$$
where
$$
 E(v)=1-\frac{9\cos(v/2)-\cos(3v/2)}8
     =\frac12(1-\cos(v/2))^2(2+\cos(v/2)).
$$
The right side never exceeds $E(nh)M$ and equality occurs at $s=1/2$ for $f(x)=\cos(n(x-h/2))$.

**Difference bound.** The crossing proof of R3493 gives $|f'|\le n\sqrt{M^2-f^2}$. Indeed if violated, shrink $f$ slightly, keeping $M$ fixed. Match its value by a cosine of amplitude $M$ and frequency $n$ with derivative of the same sign. The difference crosses in the reverse direction to the one forced by the signs at adjacent extrema, giving at least $2n+2$ zeros. Hence $\arcsin(f/M)$ is $n$-Lipschitz, first for the shrunken function then by continuity. For $n\delta\le\pi$ this gives
$$
 \|\Delta_\delta f\|_\infty\le 2\sin(n\delta/2)M,\quad
 \Delta_\delta f(x)=f(x+\delta/2)-f(x-\delta/2).
$$

**The fourth divided difference.** For $0<s<1$ use the ordinary remainder identity with nodes $-h,0,h,2h,sh$. Its fourth divided difference is $1/24$ times the expectation of $f^{(4)}$ at the weighted mean with uniform simplex weights. This formula follows inductively by integrating the derivative along the line varying only the first and last weights with fixed sum. Division by the gap of the corresponding nodes gives the divided-difference recurrence, with simplex volume $1/24$.

Condition on the last weight $t$. The remaining four weights after normalization are uniform on their simplex. They have the law of spacings of three sorted independent uniforms in $[0,1]$, by the constant density of the order statistics. Their weighted mean of $-1,0,1,2$ therefore has the law of $1/2$ plus three independent uniforms in $[-1/2,1/2]$, by telescoping and symmetry. With $\delta=(1-t)h$ the conditional expectation is
$$
 \delta^{-3}\Delta_\delta^3 f'\big((1-t)h/2+tsh\big).
$$
Its modulus is at most $n M(2\sin(n\delta/2)/\delta)^3$ by the difference bound three times. For the stated cosine at $s=1/2$ the expectation equals this positive bound for every $t$. The averaged bound is independent of $s$. Multiplying by $h^4(1+s)s(1-s)(2-s)$ and comparing to the midpoint cosine proves the result, since the midpoint weights are $(-1,9,9,-1)/16$.

**Product grids.** With trigonometric degrees $n_i$, uniform steps $h_i$ and the piecewise cubic operators $P_i$ in separate variables on circles,
$$
 \|f\|_\infty\le\frac{\|P_1P_2 f\|_\infty}
 {(1-E(n_1 h_1))(1-E(n_2 h_2))}
$$
when both arguments are below $\pi$. Apply the lower estimate for $P_1$ first. For each fixed first coordinate the result remains trigonometric in the second variable. Apply the lower estimate there. This also proves the matrix version by fixed unit contractions.

In R3227 on a shoulder take $n_1h_1=34\pi/112$, $n_2h_2=294\pi/864$. The cosines of the half-arguments exceed $.888,.860$ respectively by $\pi<22/7$ and Taylor through degree six. Thus the denominator exceeds $.954$. With the same truncation and grid reserve $d$, the second estimate in the spatial numerator may use
$$
 (A'+1.563d)/.954 .
$$
The longitude reflection changes the sign of the off-diagonal entries and leaves the spectral norm unchanged. The radial cosine reflection is even. Neither needs additional samples.
