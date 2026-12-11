# At an inert exceptional prime the power test is directly on the original supersingular invariant

Use the hypotheses and notation of [the simultaneous contact theorem](R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists.md) with $t\ge1$, now assuming $p\equiv-1\bmod 3$. Write $P_h=[p^h]P$, $s_h=x(P_h)^3\in\mathbf Q$ on $C_1:y^2=x^3+1$ so $s_t=-J/1728$. With $\theta^2=-3$, put
$$
      m=(p^2-1)/6,\qquad
      u_h=(s_h+28)/(4\theta^3),\qquad
      w=2^i\theta^j,\qquad
      b_{ij}=iQ_p(2)+(j-3)Q_p(3)/2
$$
where the Fermat quotient is $(a^{p-1}-1)/p\bmod p$. Take $i,j$ to be the denominator exponents of $u_t$ at $(2),(\theta)$ in $\mathbf Z[\omega]$. In particular they are read directly from the **original rational invariant**, with $0\le i\le8,\ 0\le j\le9$.

Define $\Psi_p(S)$ by $\Psi_p(x^3)=\psi_p(x)$ for the ordinary division polynomial with leading coefficient $p$. The following is a polynomial in $\mathbf F_p[S]$ of degree $m$ with zero constant term:
$$
                W_p(S)=\frac{\Psi_p(S)/\Psi_p(0)-1}{p}\pmod p .     \tag{1}
$$

**Theorem.** The original invariant satisfies the simultaneous tests
$$
             J\bmod p\text{ supersingular},\qquad
                       6W_p(-J/1728)+b_{ij}=0 \ \text{in }\mathbf F_p. \tag{2}
$$
In particular the second condition requires no other input from a putative division point. More precisely for every $0\le h<t$ the number
$$
                V(s_h)=\left(\frac w{4\theta^3}\right)^m\Psi_p(s_h)
$$
is a rational $p$-th power, with all numerator and denominator primes true poles of $J$, and is $\pm1$ modulo $p^2$. This statement is conditional on rational divisibility of the original mark, without a height threshold depending on that mark.

## Proof

By bijectivity of cubing the trace on $C_1$ at $p$ is zero. Thus the $p$-multiplication on the special curve is minus squared Frobenius. In particular the whole kernel is formal. In the formal multiplication series all coefficients below degree $p^2$ vanish modulo $p$, the degree-$p^2$ coefficient is a unit and the linear coefficient is $p$. Each nonzero kernel point has depth $1/(p^2-1)$ in the normalization $v(p)=1$. None of the $P_h$ is formal at $p$, as this would make $P_t$ formal and give a pole there. Since $s_h\in\mathbf Q$, the multiplication formula shows
$$
                         s_h\equiv s_t\bmod p
$$
at every step. Supersingularity for the original invariant follows from potential good reduction and the inertia test as in [the split orbit calculation, §2](R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain.md).

The roots of $\Psi_p$ correspond to nonzero kernel orbits under the sixth roots of unity and all have valuation $-1/m$. Thus the constant term is a $p$-unit, while all other coefficients are divisible by $p$, proving the polynomial assertion. Also $V(s_h)$ is a $p$-unit. The exponent $m$ is even, so $V(S)$ is rational over $\mathbf Q$.

We give the valuation details to distinguish the inert case from the prime-ideal factors in [the split power equation](R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step.md). Write $U=(x^3+28)/(4\theta^3)$, so
$$
                V(s_h)=w^m p\prod_T(u_h-U(T))
$$
with one representative from each orbit. At two and three the good models of §1 there show that a formal point has $v(U)$ equal to minus six times its depth and that the fibers on finite residue points are the automorphism orbits. Since the residue degree of $P_h$ is bounded, at both primes formality is independent of $h$ and a nonformal $P_h$ cannot reduce to a nonzero kernel point of order $p$. In the formal case the depth is the same as on $P_t$. The entire contribution at these two primes is thus removed by exactly $w^m$, with the indicated bounds on $i,j$ as $v_2(J),v_3(J)\ge0$. The same computation with $Q_0=(0,1)$ of order three gives
$$
        \theta^{3m}(4\theta^3)^{-m}\Psi_p(0)\in\{\pm1\},\qquad
                       V(0)=\pm(w/\theta^3)^m .                    \tag{3}
$$
Indeed $U(Q_0)=7/\theta^3$ is nonintegral only at three, and elsewhere the nonzero kernel cannot meet $Q_0$ after reduction away from $p$. At $p$ use the unit constant term. The displayed rational unit therefore has the indicated sign.

For a prime $q\nmid6p$ the contribution when $P_h$ is formal is $m v_q(J)$, a multiple of $p$. If $P_h$ reduces to a nonzero kernel point, one factor vanishes to depth $-v_q(J)/6$ since the coordinate is étale there and multiplication by $p^{t-h}$ preserves this translated depth. No other factor vanishes by injective reduction on the geometric kernel. This is again a multiple of $p$ by the actual Tate condition and integrality of the rational valuation. The remaining primes contribute zero. Thus $V(s_h)$ is a rational $p$-th power supported on true poles. Its rational root is $\pm1\bmod p$ since each such prime is $\pm1\bmod p$. Consequently $V(s_h)\equiv\pm1\bmod p^2$.

By (3) and (1), taking the Fermat quotient of $V(s_h)$ gives
$$
                 0=m b_{ij}-W_p(s_h)\bmod p .
$$
Here $\theta^{(j-3)m}=(-3)^{(j-3)m/2}$ and $Q_p(-3)=Q_p(3)$. Since $m\equiv-1/6\bmod p$ and $s_h\equiv-J/1728\bmod p$, this proves (2).
