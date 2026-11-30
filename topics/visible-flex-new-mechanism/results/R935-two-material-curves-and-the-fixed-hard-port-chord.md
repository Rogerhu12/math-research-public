# Two curves reaching the prescribed hard rims of the circumference-protected R937 material

This test concerns the frozen circumference material constructed from the zero-control R937 physical shell at commit `18323954a7024c9edcb876ae32d246dc141eadf9`. The two full physical hard collars and their common material labels are part of its endpoint conditions. The measured two-port chord in public run 46330928468 motivated the test. The following argument eliminates the numerical integral of the mixed coefficient and gives an independent criterion involving two positive real integrals.

## An endpoint estimate independent of the total twist

Write the exact rotational material as
$$ M=(m/d)^2dy^2+d^2(d\alpha+f\,dy/d^2)^2,\qquad H=\int_0^1 m/d\,dy,\quad J=\int_0^1 m/d^2\,dy. $$
For any $0<a<\pi/2$ take both curves with
$$ \alpha'=-f/d^2\ \pm (a/J)m/d^2. $$
Their lengths are both $H\sqrt{1+(a/J)^2}$. The final labels differ from their initial labels by $\Delta+a$ and $\Delta-a$ for the same unknown $\Delta$. Since the mean of $\cos(\Delta+a)$ and $\cos(\Delta-a)$ is at most $\cos a$, at least one of these offsets $\gamma$ has $1-\cos\gamma\ge1-\cos a$. Every initial angle is available with this same offset and the same length.

The hard inlet at the end of the open cylindrical collar is a horizontal oval at height $.26+.04+.78/1024$. At common angle $p$ its horizontal distance from $(.55,0)+(.825\cos p,.825\sin p)$ is less than $.06$. Indeed the support perturbation and its angular derivative have amplitudes at most $(1/2+\sqrt2/4)/80$ and $(1+3\sqrt2/4)/80$. The arclength label differs from the true normal angle by at most $(3/4+2(1+\sqrt2)/3)/(.825\cdot80)$. The Euclidean norm of the first two errors, plus $.825$ times the third, is below $.06$. At the outer edge of the active core the prescribed hard circle has the reference unfolded radius $R_1=\rho(1/1024)$ computed from the R937 meridian and height $47/40$. The horizontal discrepancy from this circle after the static asymmetric bend is at most $1.4b^2/2$ and its vertical discrepancy at most $1.4b$, where $b=1/400$. These follow by integrating $|1-\cos\alpha|\le b^2/2$ and $|\sin\alpha|\le b$ along its horizontal coordinate on the support of the bend.

For ideal circles with the offset $\gamma$, maximizing over the free common starting angle gives horizontal separation $.55+|.825-R_1e^{i\gamma}|$. In particular define
$$ P=.55+2\sqrt{.825 R_1}\sin(a/2)-.06-1.4b^2/2,
\qquad Z=47/40-1.4b-(.26+.04+.78/1024). $$
One of the two material paths has actual fixed endpoint chord at least $\sqrt{P^2+Z^2}$ when $P,Z>0$. Any candidate satisfying the full relative Gram upper bound $X^*e\le(1+\eta)M$ must therefore satisfy
$$ 1+\eta\ \ge\ \frac{P^2+Z^2}{H^2(1+a^2/J^2)}. $$
This applies even to an arbitrary interior embedding of the prescribed core. It also applies at phase zero of any family keeping those two prescribed material rims. No reach estimate or optimality of the two trial paths is required.

## Directed data for the original tensor

The material angular radius is the protected mean of the same 96 physical angular speeds, with the original protective polynomial and original $δ=1/64$ density floor. On the bridge put $q=H_t$, $l=\sqrt{1+q^2}$ and $R=.105$, using the raw support $H(t,\theta)$. Before the height-dependent bend, the two tangent columns, in the normal, azimuth and height frame, are
$$ U=(q(1-Rq_t/l^3),q_\theta,1-Rq_t/l^3),\quad
 V=\theta_p(-Rq q_\theta/l^3,H+H_{\theta\theta}+R/l,-Rq_\theta/l^3). $$
The omitted radial change of normal angle is parallel to $V$ and cancels in the area. In the first true collar interpolation the normal-angle registration is constant in $t$, the bend is inactive and the code differentiates both the cutoff and the difference from the straight cylinder. On the return it uses the true offset meridian and the prescribed flattening. The variable bend has horizontal-column change of norm at most $b$ and vertical-column change at most $(75/16)\sqrt{(1.4b^2/2)^2+(1.4b)^2}$, hence its differential differs from the identity by less than $.017$ in operator norm. Where its height cutoff is identically one its Gram eigenvalues are $1,1\pm|\sin\alpha|$. The directed computation includes these distortions in the 96 radial and area samples. The radius on the return is exact because bending a horizontal tangent preserves its length.

All interior Hermite knots and real Fourier jets are the stored input. The analytic hard-end jets are reconstructed from the original meridian. Only the zero angular coefficient of the square is needed. The true original physical area quadrature uses the same positive weights and nodes as the frozen fit. Its directed enclosure and the literal area scalar are both included before solving the monotone calibration equation. The literal calibrated zero-mode polynomial is also enclosed independently on every radial subinterval. Interval endpoints for algebraic operations and the small-angle Taylor series are directed outwards. Subdivision is radial, with all 96 prescribed angles present in each bound. Every reported division uses the actual positive denominator bound. The output records complete radial coverage, both positive integrals and the relative strain lower bound for each swing. A conditional bound becomes an exclusion when the public run has actually produced a strict result for this material.
