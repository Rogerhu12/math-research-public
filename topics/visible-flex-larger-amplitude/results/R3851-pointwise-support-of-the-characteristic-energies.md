# R3851. Exact pointwise support of the characteristic energies

At one saddle label use an orthonormal principal frame with $\mathrm{II}=B=\operatorname{diag}(p,-q)$, $p,q>0$. Allow $-kg\le M\le kg$ for the leading second form, $k>\max(p,q)$. Write
$$
 \xi_i=(\sqrt p,\pm\sqrt q)/\sqrt{p+q},\qquad
 d\phi_i=s_i\xi_i,\quad \ell_i=h/s_i,\quad z_i=s_i^2r_i^2,
 \quad d_i=\sqrt{z_i}/\ell_i
$$
for the two asymptotic coordinates of R2494, with $s_i>0$. Thus the added metric is $\sum z_i\xi_i^2$ apart from the free multiple of $B$. Put
$$
 a=\frac{2k(k^2-pq)}{(k^2-p^2)(k^2-q^2)},\qquad L=\frac{\pi}{\sqrt3}.
$$
Every such two-wave cell satisfies **$a(d_1+d_2)\le L$**, strictly for two nonzero energies. Indeed $2b=(p+q)/(s_1s_2)$. Divide R2494's diagonal allocations by $h$ and let $U,V$ be the positive semidefinite slacks against $A_+/h,A_-/h$, respectively. Slow shears cancel. Each diagonal of $U+V$ is $L-ad_i$ since $\xi_i^T[(kI+B)^{-1}+(kI-B)^{-1}]\xi_i=a$. Cauchy gives
$$
 \sqrt{(L-ad_1)(L-ad_2)}
 \ge |U_{12}|+|V_{12}|
 =\sqrt{d_1d_2}\sum_\pm
 \left|\xi_1^T(kI\pm B)^{-1}\xi_2\mp\frac1{p+q}\right|
 =a\sqrt{d_1d_2}\frac{k^2+pq}{k(p+q)}.
$$
The final ratio exceeds one by $(k-p)(k-q)/(k(p+q))$. Squaring yields the claim.

Include R2390's physical single waves. On either axis a mean-zero slope has RMS $d_i/s_i^2$. Its fast derivative and its negative are bounded above by the respective reciprocals of $s_i^2\xi_i^T(kI\pm B)^{-1}\xi_i$ by the rank-one test. R2425's sharp slope inequality therefore gives exactly $ad_i\le L$ in closure. Center the increasing and decreasing ramps about zero and $\pi$, respectively, mollify periodically and scale down slightly. The odd slopes have even periodic primitives as required.

Consequently at fixed $\ell_i$ the closed convex hull in energy is **the triangle**
$$
 z_i\ge0,\qquad \sum_i z_i/\ell_i^2\le(L/a)^2 .
$$
Against any load $S$ the largest reduction of its pairing by the positive addition equals $(L/a)^2\max(0,-\ell_1^2S[\xi_1],-\ell_2^2S[\xi_2])$. This uses just one branch. It is a pointwise leading bound. Common profiles, windings, tapers and finite errors still need separate tests.
