# E219: the highest critical value of weight p bounds the full usual residual Selmer group

**已证明。** This result concerns the original curve, primitive positive real period and ordinary Kummer local conditions. It supplies the supersingular weight-$p$ comparison required by the other session’s fixed-series result; it does not claim an infinite set of primes.

The all-depth input is [R2](R2-e219-integral-usual-selmer-bound-at-every-depth.md), already published at `c80fb57f7d2b69bcb598e99595c49a762466a7ed`. Put $f_d=(1+i)^3d$ with the same conductor generator and smoothing integer as in R2.

## The exact value and its determinant

For $d=219$ let $\beta$ be the least positive real period of $dx/(2y)$ on $E_1$. Put
$$c_p^+(E_d)=(\beta/\sqrt d)^{-p}L(\bar\psi_d^{\,p},p).$$
This is exactly $c_p(d)$, not the weight-$p^2$ coefficient, in the section “Exact weight” of Astra-2Sha's [two fixed marked functions](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and in its [third digit](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md). Indeed the isomorphism between $E_d$ and $E_1$ scales the primitive differential by $1/\sqrt d$ in the period lattice, making $\Omega_d=\beta/\sqrt d$, with the positive generator convention on both sides. The Hecke value is primitive on precisely the same conductor verified in R2 and retains the Euler factor at $p$. For sufficiently large inert $p$,
$$v_p(c_p^+(E_d))\ \ge\ \dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).\tag{A}$$

Here it is important to evaluate a second square matrix in characteristic zero, not just compare two local rows modulo $p$. For every physical local Coleman column put
$$l_p(u)=[z^{p-1}]D\log g_u=(p-1)!^{-1}(D^{p-1}(D\log g_u))(0).$$
It is integral and transforms at the actual arithmetic character $\psi_d^p$. On the conjugate branch of the R2 free complex append to $D(\psi_d^p)$ the numerical row $l_p U(\psi_d^p)$ on the two local basis vectors. The signed-minor identity in R2 makes the determinant of this matrix $l_p(g_d)$ up to a $p$-adic unit, since an Iwasawa unit remains a unit under specialization. The primitive marked logarithmic derivative formula at this exact weight gives
$$l_p(g_d)=24 f_d^p(u_0^2-u_0^p)(\beta/\sqrt d)^{-p}L(\bar\psi_d^{\,p},p),$$
up to the common sign if the odd quotient is reversed. This is the formula with the odd quotient of R2: the raw smoothed unit gives 12 and taking the odd quotient doubles it at odd weight. The $1/(p-1)!$ is already in the Taylor coefficient. The smoothing and conductor factors are units outside the same finite set since $u_0^p\equiv u_0\pmod p$ and $p\nmid 24f_du_0(u_0-1)$. Thus its determinant valuation is *exactly* $v_p(c_p^+(E_d))$. Full period and smoothing formulas can equally be read from [the mother highest-critical comparison, §§2–3](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md).

## The usual residual kernel

The residual character of $\psi_d^p$ is $\omega^p$. The supersingular Cartier identity and Wilson's theorem give $\bar l_p=\mathrm{Frob}\circ\bar l_1\circ\sigma$, with $\sigma$ acting on the scalar factor and carrying $\omega^p$ to $\omega$. As in R2, $l_1$ is the surjective integral row with usual elliptic Kummer kernel; at the unique prime above $p$, both residual invariant groups vanish and reduction gives precisely the usual Kummer line. At every place over $2,3,73$ both residual $H^0,H^2$ and thus the full $H^1$ vanish, with the dyadic primary character, the inert prime 3, and both split places above 73 checked separately in R2. Good places away from $p$ impose the unramified Kummer condition. Consequently the square matrix just evaluated has residual kernel of $\mathbf F_{p^2}$-dimension $\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$, by restriction/norm and the interchange of the two complex-conjugation signs by $[i]$. Each residual zero Smith coordinate contributes at least one to the determinant valuation. This proves (A).

## Consequence for the two-curve fixed series

For either fixed twist, $v_p(c_p(d))\le3$ implies zero usual $p$-primary Sha: its rank is two and the divisible corank has even parity. If the group were finite and nonzero, the perfect alternating Cassels–Tate pairing would already give at least two dimensions in $\Sha[p]$; a positive divisible corank likewise supplies at least two. Either would contradict (A) and Kummer (for $d=137$ use the registered mother result). In particular the failure of the third-digit congruence in Astra-2Sha's result at any sufficiently large inert prime proves vanishing for at least one of the two original curves. No frequency assertion follows.
