# Strictly superquadratic growth of the two octahedral radicals at every noncube

Let $E/\mathbf Q$ be non-CM with $J=j(E)$ **not a rational cube**. Choose any set of primes $p>37$ with nonsurjective residual image and at each such prime any attained nonsplit-normalizer level $p^{h_p}$, including the maximal depth if desired. Write
$$
 P=\prod_p p^{h_p},\qquad
 V=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}} q,\qquad
 T=\prod_{\substack{q\ge5\\3\nmid v_q(J)}}q .
$$

**Theorem (proved).** For absolute $c,C>0$,
$$
                            VT\ \ge\ C P^{2+c}.                      \tag{1}
$$
This is unconditional and allows arbitrary denominators. In particular a pole of order $3\bmod 6$ has **no cost** on the left, even if the product of such poles is arbitrarily large compared with the displayed radicals. This removes the extra factor in [the binary-discriminant comparison, (2)](R2119-one-gaussian-test-and-the-odd-triple-width-radical.md). No sign field, class number, rank, or single-prime restriction is imposed. The constants may be ineffective.

## 1. What an extremal sequence would require

If (1) failed, take $P\to\infty$ with $VT\le P^{2+o(1)}$. By [the octahedral lower bound](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md) we have $VT=P^{2+o(1)}$. We use three consequences established for this very sequence, with no restriction on its poles.

* By [the fifth-power theorem](R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel.md), after passage to a subsequence
$$
                t=\lim\log_P T>1/5,\qquad
                      \lim\log_P V=2-t<9/5.                         \tag{2}
$$
This is the step using the convolution root of the three-cycle prime measure and the jump in the four-cycle measure.
* By [the bounded-rank theorem](R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md) pass to a fixed finite number of fields with fixed sign relations and converging weights $\log_P P_K$, where $P_K$ is the whole product at $K$. Keep the fields of positive limiting weight. Their product of levels is $P^{1-o(1)}$. Their joint Galois group $G$ has rank at least five by [the successive minima theorem](R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition.md).
* For every $q\nmid6VTP$ away from poles with $q\le P^{6/35}$, a nonzero degree-one good-model trace forces the identity sign pattern on these fields. This is part 3 of the bounded-rank theorem since $P^{6/35}\le T^{6/7}$ by (2). Its short-prime input is the lower bound for the negative product at **each** nonidentity element in [the forced Eisenstein sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md).

## 2. Even characters must all have large conductor

Let $c_\infty$ be complex conjugation, negative on every retained field since each is imaginary. Call a character of $G$ even if it is trivial on $c_\infty$. Take any nonidentity even character $\lambda$. If $\lambda(q)=-1$ at a prime away from the deletion, the individual signs include both a positive and a negative one: the only two constant patterns are $1$ and $c_\infty$.

Fix $0<v<w<6/35$. On $P^v<q<P^w$ these mixed patterns have reciprocal mass $o(1)$ by [the split trace-zero sparsity theorem](R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md).
Indeed the negative sign forces trace zero by §1, and at each positive field we may use an attained prime power tending to infinity, with $|D_K|p^{2h_p}\le 24VP^2$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). This uses only a bounded union. Primes dividing $6VTP$ cost $O(P^{-v}\log P)$ and poles are impossible here since $P\mid q^2-1$ at every pole.

Consequently [the negligible-mass Vinogradov bound](R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) for the primitive character of conductor $D_\lambda$ gives
$$
              \liminf \log_P D_\lambda\ge\frac{24\sqrt e}{35}>1.    \tag{3}
$$
The polynomial conductor hypothesis follows from the same ramification inclusion, $D_\lambda\mid24V$.

## 3. The conductor budget

There are $2^s$ even characters with $s=\dim G-1\ge4$. At each $q\ge5$ the inertia restriction either vanishes on this character space or is nonzero on exactly $2^{s-1}$ characters, since the local quadratic inertia quotient has order two. Thus
$$
       \prod_{\lambda\ {\rm even},\,\lambda\ne1}D_\lambda
                \le 24^{2^s-1} V^{2^{s-1}} .
$$
The average limiting upper budget for the exponents in (3) is at most
$$
                \frac{2^{s-1}}{2^s-1}(2-t)
                       \ \le\ \frac8{15}\cdot\frac95
                       \ =\ \frac{24}{25}.
$$
This contradicts (3) and proves (1). In particular the radical obstruction now applies without distinguishing the binary field or assigning any size to the omitted pole widths. The radicals themselves can still grow with the curve, so (1) alone is not a uniform bound on $p$.
