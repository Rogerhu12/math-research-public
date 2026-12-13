# A positive factorial denominator remains on the actual prime indices of the original cubic test

Let $C(w)=\sum c_dw^d$ be the [original cubic test series](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md) for the usual primary group of $A:y^2=x^3+225$. For fixed $0<\eta<1$ let $L_{M,\eta}$ be the least positive rational integer clearing just the $c_{p-1}$ for split primes $(1-\eta)M\le p\le M$. Then
$$
 \liminf_{M\to\infty}\frac{\log L_{M,\eta}}{M\log M}
                       \ \ge\ (1-\eta)\,\frac5{24}.                    \tag{1}
$$
In particular the full collection of split prime indices up to $M$ has lower constant $5/24$. Its upper constant is $1/2$ by the [denominator theorem for all indices](2026-12-13-the-exact-denominator-growth-of-the-original-prime-index-cubic-series-for-usual-primary-finiteness.md).

## Few consecutive-index exceptions over a finite field

For a prime $\ell>3$ put $H_a=\sum_{i\le a}1/i$ and $h_a=H_a^2-\sum_{i\le a}1/i^2$ in $\mathbf F_\ell$, for $0\le a<\ell$. In any interval of $L$ consecutive indices in this range the number of zeros of $h_a$ is $O(1+L^{3/4})$, absolutely. Suppose there are $Z\ge8$ zeros. Among triples of consecutive zeros a positive proportion have both gaps $r,s\ll L/Z$, by summing the gaps. If $a,a+r,a+r+s$ are such a triple, write $u_t=\sum_{i=1}^t(a+i)^{-1}$, $v_t=\sum_{i=1}^t(a+i)^{-2}$. Subtract $h_a$ from $h_{a+t}$ at $t=r,r+s$ and eliminate $H_a$. This gives
$$
       u_r(u_{r+s}^2-v_{r+s})-u_{r+s}(u_r^2-v_r)=0.
$$
The numerator after clearing the squared linear factors has degree $O(r+s)$, allowing cubed factors instead if necessary. The rational function is nonzero, since its expansion at infinity starts with $rs(r+s)/a^3$ and $r+s<\ell$. Thus each pair $(r,s)$ supports $O(r+s)$ such triples, and summing yields $Z\ll(L/Z)^3$. This proves the assertion.

## A prime at the top of almost every external progression

Fix $\epsilon,\delta>0$ and let
$$
 M^\epsilon<\ell<M^{1/2-\epsilon},\qquad
       \ell\equiv1\bmod3,\quad \ell\not\equiv1\bmod7,\quad e=\ell-1.
$$
Discard the $\delta$-neighborhoods of the finitely many reciprocal integers $1/j$ meeting this exponent range, measured in $\log\ell/\log M$. Take primes $p=7+ke$ in $[(1-\eta)M,M]$. They are automatically split. The residue $7\bmod e$ is reduced. The Bombieri–Vinogradov theorem gives
$$
                \#\{p\}\gg_\eta M/(\phi(e)\log M)                    \tag{2}
$$
outside a set of these $\ell$ with $\sum_{\rm exc}\log\ell/e=o(1)$. Indeed the sum over all moduli up to $M^{1/2-\epsilon}$ of the maximal progression-count errors is $O_A(M/\log^A M)$, using partial summation and subtracting the two endpoints. At each failed modulus the error is $\gg_\eta M/(\phi(e)\log M)$. Sum this inequality and use $\phi(e)\le e$. [E. Bombieri, *On the large sieve*, Mathematika 12 (1965), 201–225](https://doi.org/10.1112/S0025579300005313).

For $k$ in this interval $s=\lfloor\log_\ell k\rfloor\ge1$ is constant, bounded in terms of $\epsilon$. The upper leading digit $A=\lfloor\lfloor(M-7)/e\rfloor/\ell^s\rfloor$ exceeds a fixed positive power of $M$ by the reciprocal-integer exclusions. The number of integers $k$ in the interval with $h_{\lfloor k/\ell^s\rfloor}=0$ is $O(\ell^s(1+A^{3/4}))=O_\eta(M/(e A^{1/4}))$. This is negligible compared with (2). Moreover $k\not\equiv7\bmod\ell$ since $p\ne\ell$ is prime. The exact split-place coefficient formula in the linked denominator theorem gives
$$
                           v_\ell(c_{p-1})=-k-2s
$$
at both places for at least one prime in (2). In particular $L_{M,\eta}$ is divisible by $\ell^k$, with $k\ge((1-\eta)M-7)/e$.

The external congruence conditions select a proportion $5/12$ of all primes by the prime number theorem modulo $21$. The exponent range has length tending to $1/2$ when first $\delta$ and then $\epsilon$ tend to zero. Summing $\log\ell/e$ over its retained intervals proves (1). This is a lower bound for a common denominator. The selected study prime can vary with the external prime, and the valuation used here is always external.
