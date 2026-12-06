# Uniform scalar type and elliptic cutoff transitions for the first R487 N46 field

Take the actual first degree-46 field at commit `4bb2a665f35cbd85fa9c6f5b2cca2822c9fb29b1`. The Möbius coefficients of $v,v_\tau$ at 848 fixed material knots are the three lossless parts of [the direct scalar receipt](2026-12-06-e68bc6c3-R487-direct-scalar-first-receipt.json). The radial acceleration coefficients are the binary64 outputs of the supplied 201-angle scalar projection at those same knots, with the receipt's held physical metric amplitude, nonphysical scalar multiplier, and frozen KW time evaluator. Their joint row-major Float64LE SHA256 is `d771fd203c9ada8fcef6a3a986c8919a506dbf62ad0c9c5288f517323f9f3c59`. The proof treats these actual nodal coefficients as dyadic data and permits independent perturbations of every value, first derivative and acceleration coefficient by $2^{-48}$. It uses the quintic Hermite interpolant of the specified jets, so it covers an entire function of radial time and angle. It does not require that the nodal accelerations equal the exact continuum equation at those knots.

Hold this scalar fixed and vary the true material metric of R487 over $|\eta|\le1.5\,10^{-6}$, with zero compact log-radius control. For every physical angle and every continuous conformal time in the 847 closed panels,
$$
 W> .6319622,\qquad B_{\theta\theta}<-.3886208.
$$
Here $B_{\theta\theta}$ is in the orthonormal azimuthal frame. In addition, on every panel meeting either end interval of width .5 in conformal time, one has
$$
 B_{ss}<-1.249657,\quad B_{\theta\theta}<-1.289362,\quad
 |B_{s\theta}|<.006079,\quad \det B>1.61126 .
$$
The frozen corrected operator of the low Schur observer uses $0\le\chi\le1$ supported off the two artificial cuts and $\chi=1$ more than .5 away from both. Its principal determinant has the same sign as $(1-\chi)\det B+\chi K W$. The transition and both exterior collars have $K>0$ in the actual two-control metric theorem, so this determinant is positive there. On the rest of the annulus its sign is the sign of $K$. In particular there are exactly two simple type changes, and the finite physical Galerkin matrices $D_M=\langle e_i W^{-3/2}B_{\theta\theta}e_j\rangle$ are strictly negative definite at every time and every cutoff $M$. This proves that the continuous low Cauchy equations in the pinned normalized observation are defined across both roots.

## Interval calculation

The global base radius and slope intervals are obtained from the directed R490 metric ladder at 2048 cells per unit time. The [two-control primitive receipt](2026-12-06-e68bc6c3-amplitude-two-control-log-radius-primitive-receipt.json) bounds the absolute running amplitude primitive by $1.235$. Thus the base radius is multiplied by $[e^{-.00000186},e^{.00000186}]$. On the amplitude window the difference of the two companion slope hulls is bounded on each of the 2048 cells of the polar metric audit. Multiplication by $16384$ bounds the absolute amplitude slope column by $1062.112<1100$, whence the actual change in $u=(\log w)'$ is at most .00165. Outside $[1/64,17/8]$ it vanishes. Every call to the base ladder inflates the material time endpoints by $10^{-12}$ in addition to the R490 enclosure of the southern join.

Use the Möbius angle $y$. For warp $a$, $J=dy/d\theta=3(1+a^2+2a\cos y)/(1-a^2)$. Thus the complete physical angular derivatives of a finite polynomial $v(y)$ are $Jv_y$ and $J\partial_y(Jv_y)$ with at most 48 harmonics. The map from physical to Möbius circle is a diffeomorphism. The proof never truncates the infinite expansion in physical angular harmonics. On each radial panel translate the left endpoint value to zero; the six degree-five Bernstein coefficients of the translated value are
$$
 0,\quad hp_L/5,\quad 2hp_L/5+h^2q_L/20,\quad
 \delta v-2hp_R/5+h^2q_R/20,\quad \delta v-hp_R/5,\quad \delta v .
$$
Adjacent differences give the first and second radial derivative controls exactly. Apply the sparse cosine and sine multiplications by $J$ to their interval hulls. The resulting coefficient intervals enclose $v$, $p/w$, $v_\theta/w$, $B_{\theta\theta}$ and, on the polar panels, also $B_{ss}$ and $B_{s\theta}$.

There are 256 angular cells of the reflection sector. Dyadic half-angle square roots enclose all sine and cosine endpoint factors. For any of these interval Fourier series add $\pi^2\sum j^2\sup|c_j|/(8\cdot256^2)$ to the linear interpolation interval, using $\pi^2<10$. Coefficients and factors round out to $2^{-21}$ and the products and sums are checked to lie in the exact binary64 integer range. The remaining rational arithmetic has directed $2^{-128}$ precision. The sign and product test pays the determinant on each of the 24 polar panels, including every transition point. None of these statements bounds the full linear inverse or the remaining scalar residual. [Directed kernel](2026-12-06-e68bc6c3-R487-low-schur-type.mjs) · [fixed-state reader](2026-12-06-e68bc6c3-R487-low-schur-input.mjs) · [replay](2026-12-06-e68bc6c3-R487-low-schur-type-check.mjs) · [receipt](2026-12-06-e68bc6c3-R487-low-schur-type-receipt.json)
