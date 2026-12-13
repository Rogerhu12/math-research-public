# All residue classes in the original cubic series and a quarter-factorial denominator on prime indices in short intervals

Keep $C(w)=\sum c_dw^d$, $F,P,g$ and $D=w\,d/dw+1$ from the [denominator theorem](2026-12-13-the-exact-denominator-growth-of-the-original-prime-index-cubic-series-for-usual-primary-finiteness.md) for the [original CM primary-finiteness test](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). At either place above every sufficiently large split external $\ell$ there is a uniform leading coefficient for every residue $r\equiv0\bmod6$ with $6\le r<e=\ell-1$. It is a nonzero polynomial of degree exactly $r/6-1$ in the low digit of the index, multiplied by a function of its high digit.

In particular, for any fixed $B>0$ set $I_M=[M-M/(\log M)^B,M]$. The least positive rational integer $L_M$ clearing all $c_{p-1}$ for split primes $p\in I_M$ satisfies
$$
                \liminf_{M\to\infty}\frac{\log L_M}{M\log M}
                             \ \ge\ \frac14.                          \tag{1}
$$

## The mixed leading residue for every offset

Set $d=r+ke$, $s=\lfloor\log_\ell k\rfloor\ge1$, $a=\lfloor k/\ell^s\rfloor$. With $c=\ell F_e$, $h_a=(\sum_{i\le a}1/i)^2-\sum_{i\le a}1/i^2$, define
$$
                         A_r(k)=[V^r]P(V)g(V)F(V)^{-k-1}.
$$
The local integer $\ell^{k+2s}c_d$ reduces to
$$
                  \frac12(-c)^k(r+1-k)^2h_a A_r(k)\pmod\ell .        \tag{2}
$$
Here $V$ is the $w$-coordinate. The coefficients defining $A_r$ are integral for every $r<e$. The reduction is a polynomial in $k$ of degree $r/6-1$. Its top coefficient is
$$
              P_6(-F_6)^{r/6-1}/(r/6-1)! ,
$$
an $\ell$-unit simultaneously for all these $r$ outside a fixed finite set. The constant $F_6=-225/14$ and $P_6\ne0$ by the original sixth derivative.

To prove (2), take $\tau^e=\ell$ and $w=\tau U$. Modulo $\tau^e$ one has
$$
 F(\tau U)=F_{<e}(\tau U)+cU^e,\qquad
 P(\tau U)=P_{<e}(\tau U),\qquad g(\tau U)=g_{<e}(\tau U).
$$
Here the subscript denotes truncation. For $d>e$ divisible-denominator terms have $d-e v_\ell(d+1)\ge e$; for $v_\ell(d+1)=1$ the next candidate is $2\ell-1$, and for valuation at least two use $d\ge\ell^{v_\ell(d+1)}-1$. At $d=e$ the original Cartier zero makes $P_e$ integral. All computations below take place through $U$-degree $d$. The normalized log $\ell^s\log F(\tau U)$ is integral there and agrees modulo $\tau^e$ with $\ell^s\log(1+cU^e)$ because the log of their unscaled ratio lies in $\tau\mathcal O[[U]]$. The lower log powers in $\ell^{2s}C(\tau U)$ vanish modulo $\tau^e$.

Put $X=cU^e$ and regard $V=\tau U$ as a separate bookkeeping variable. The coefficient of $V^r$ in the normalized product is obtained from
$$
 \frac{P(V)g(V)}{F(V)+X}
    =\sum_{i\ge0}P(V)g(V)(1-F(V))^i(1+X)^{-i-1}.
$$
For $r<e$ only $i\le r/6-1<\ell$ occur. In the reduced normalized log square each contributing index is a multiple of $\ell^s$ since each of the two log factors has this property. At such an index $j\le k$, the binomial $\binom{k-j+i}{i}$ in the remaining coefficient equals $\binom{k+i}{i}$ modulo $\ell$. Its sign in the convolution is the same as in the coefficient for $i=0$. The latter gives $(-c)^kh_a$ when converting $X$ to $U^e$. Summing the additional factors $\binom{k+i}{i}(1-F)^i$ gives $F^{-k-1}$. The Euler operator contributes $(r+ke+1)^2$. Only $V^r$ can give frequency $r$ modulo $e$ among $0\le\deg_V<e$. Thus the coefficient of $U^d$ in $\ell^{2s}C(\tau U)$ equals $\tau^r$ times the right side of (2) modulo $\tau^e$. On division by $\tau^r$ its left side is $\ell^{k+2s}c_d$ in the unextended local field, which gives (2). Expansion at $V=0$ gives the displayed top coefficient.

## Prime indices with fixed admissible offsets

Choose finitely many distinct fixed primes $b\equiv1\bmod6$. For each split $\ell$ such that some $b$ is coprime to $e$, fix one such $b$ and take $r=b-1$. Use $M^\epsilon<\ell<M^{1/2-\epsilon}$, deleting arbitrarily small fixed neighborhoods of reciprocal integers on the logarithmic exponent axis. As in the [single-offset prime-index estimate](2026-12-13-a-positive-factorial-denominator-remains-on-the-actual-prime-indices-of-the-original-cubic-test.md), Bombieri–Vinogradov gives $\gg M/(\phi(e)(\log M)^{B+1})$ primes $p=b+ke\in I_M$ outside external moduli whose aggregate $\sum\log\ell/e=o(1)$. Its arbitrary log saving absorbs the shorter interval. For each retained $\ell$ the large leading digit has size $A\gg M^{c_\epsilon}$ with an exponent also depending on the discarded neighborhoods. The zero count for $h_a$ in the linked note excludes $O(\ell^s A^{3/4})$ integers in the full leading-digit range. The bounded-degree polynomial $A_r(k)$ excludes $O_b(1+M/(e\ell))$ integers. Both bounds are negligible compared with the prime count, and $r+1-k$ is automatically a unit at a prime $p\ne\ell$. Thus some study prime contributes $v_\ell(c_{p-1})=-k-2s$ with $k=(1-o(1))M/e$.

The density of split $\ell$ with no usable $b$ is $(1/2)\prod_b(b-1)^{-1}$ by the prime number theorem in the fixed combined progression. Sum over all the other split primes, let the exponent deletions tend to zero, and finally let the finite set of offsets grow. The available proportion tends to $1/2$, multiplied by an exponent interval of length tending to $1/2$. This proves (1).
