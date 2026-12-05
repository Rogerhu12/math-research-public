# The true complete negative primitive from the conservative Codazzi equation

Use the frozen R407 input and material angular coordinate. Write $D=s_t/a$, $\beta=s_t a_s/a$, $K=-n^2$, and use $A_{\rm II}$ for the radial second-form entry. Directly from $B=u/v$ and the Gauss equation,
$$
 A_{\rm II}=Kv+u^2/v,\qquad
 (a^2B)_t=(a s_t\,A_{\rm II})_\theta .                            \tag{1}
$$
Indeed differentiating the quotient with the two R400 material equations gives $B_t=D(2uu_\theta/v+(K-u^2/v^2)v_\theta)-2\beta B$. This also proves the corresponding identity for an arbitrary approximate pair $(\bar u,\bar v)$ with the additional signed term $a^2(R_u-\bar B R_v)/\bar v$ on the right of (1).

Normalize the primitives by $Q_\theta=-a^2B$ and $\bar Q_\theta=-a^2\bar B$ using the **true** connection between raw and material angles. The genuine and dyadic mixed entries are both zero at the starting waist. Their angular differentials have zero integral over a material period $\pi$. In fact $u,R_u$ are odd and $v,R_v$ even, with an even true clock. This parity holds for the residual of each reflected dyadic slab and for every restart difference. Thus both primitives are single-valued up to constants. An arbitrary difference of values at the root can be evaluated over a material interval of length at most $\pi/2$. Integrate the difference of (1) on this interval and in time. The radial-entry term is a difference of two endpoint values, so
$$
 \operatorname{osc}(Q_*-\bar Q_*)\le
 2\int a s_t\|\delta A_{\rm II}\|_\infty dt
 +\frac{\pi}2\int a^2
        \left\|\frac{R_u-\bar B R_v}{\bar v}\right\|_\infty dt
 +\frac{\pi}2\sum_{\rm restarts} a^2\|[\bar B]\|_\infty.          \tag{2}
$$
Every restart includes the actual dyadic discrepancy and the separate cross-runner discrepancy where applicable. Equation (2) is independent of additive choices for either primitive. In particular it controls the oscillation of the genuine full boundary input itself against the reconstructed one.

For the radial term use the exact difference
$$
 A_{\rm II}-\bar A_{\rm II}=
 \frac{u+\bar u}{v}(u-\bar u)+
 \left(K-\frac{\bar u^2}{v\bar v}\right)(v-\bar v).
$$
Let $E$ bound the zeroth R400 transformed error throughout each slab. The early pair gives $|\delta u|\le nE,\ |\delta v|\le E$; the late pair gives $|\delta u|\le E,\ |\delta v|\le E/n$ at interior times. The physical factor $a s_t=a^2D$ removes the possible root singularity. With $x_*^3=c$, $x=x_*\sin^2t$, $G=H^2+V^2$ and the original $Z$,
$$
 \frac{D}{n}=
 \frac{3\sqrt{x_*/c}\,G^{3/2}}{H Z^3
           \sqrt{1+\sin^2t+\sin^4t}}<2 .
$$
Here $Z>.8$, $|V|<.3$ and $x_*/c<1.5$ from the frozen negative band, with $H=.32$. Squaring the corresponding positive numerical upper bound gives $9(1.5)(.32^2+.3^2)^3/[.32^2(.8)^6]<4$. These inequalities include the endpoint limit. One may use the smaller of $2$ and the positive quotient of the slab upper $D$ by its lower $n$ when the latter is nonzero.

The executable uses $a^2\le1.323$, the original fully certified global $E<8.964\,10^{-10}$, and the [weight enclosure](2026-12-05-a95a6ced-negative-jet-physical-weight.md). It subtracts an additional $.002$ from the latter's lower bound to cover both one-sided numerical fields at all jumps. For $v_{\min}$ denoting this common positive lower bound and $h_0\ge|\bar u|$, the residual integrand divided by $a^2$ costs $(r_{u,0}+h_0r_{v,0}/v_{\min})/v_{\min}$. The analogous restart bound is $(j_{u,0}+h_0j_{v,0}/v_{\min})/v_{\min}$, as follows by writing the difference of the two quotients with the left numerator in its second term. Summing all 12288 positive costs in long double and enlarging by $5\cdot10^{-12}$ covers the complete ledger.

For each exact dyadic harmonic trial, the [endpoint quadrature](2026-12-05-a95a6ced-negative-rim-48-comparison.md) separately pays its finite-clock replacement, finite angular differentiation, off-grid extrema and cumulative trapezoid error. Its previous bound also booked $1.323\pi e_B K_0$ for the infinite-field difference alone. That deterministic positive charge can be replaced by (2): subtract a strict lower bound on the booked charge with an additional rounding reserve, then add the independently enclosed full cost in (2). Every remaining endpoint term stays covered. The [complete program](2026-12-05-a95a6ced-negative-rim-codazzi-primitive.py) checks both the accepted negative input digest and the high-trial/cost receipts before making the replacement.
