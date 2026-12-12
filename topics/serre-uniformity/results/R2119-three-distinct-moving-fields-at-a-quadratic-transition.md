# Three distinct macroscopic Cartan fields are necessary at a quadratic transition

Use the assumptions and notation of [the diffuse-sign theorem](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md). **Theorem (proved).** There exist absolute $a,b>0$ such that whenever $P$ is sufficiently large and $H<P^{2+b}$, at least three distinct actual imaginary quadratic quotient fields of class number greater than one individually satisfy $P_K\ge P^a$. No denominator restriction is imposed.

Suppose otherwise, and pass to a sequence with $H\le P^{2+o(1)}$, $P\to\infty$, and the third-largest weight tending to zero. The [class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) excludes positive limiting weights for all nine such fields. The diffuse-sign theorem shows that the maximum weight stays bounded away from zero after passage to a subsequence. Order the fields by weights $w_1\ge w_2\ge w_3\ge\cdots$, allowing zeros. The first field $K_1$ thus has class number greater than one and differs from $M=\mathbf Q(\sqrt{-3})$.

In §1 of the diffuse-sign theorem take the norm pullback of $\chi_{K_1}$ in place of $\chi_{-4}$. This character is nonprincipal over $M$ and its rational conductor away from six is $O(V)$. The interior reciprocal-mass theorem still applies with parameter $\max(P^2,20+C VT)=P^{2+o(1)}$ (fix an absolute $C$ covering the bounded factors). The same pole and coefficient removals apply. Every large chosen prime $q$ now has $\chi_{K_1}(q)=-1$. Keep precisely the same interval selection, small cofactor, forbidden set and positive sieve majorant. The cofactor's prime factors still satisfy the bare nonzero-trace condition; the sign at $K_1$ needs to be specified only at the $k_1\ge1$ distinct large prime factors. At each of these $P_{K_1}$ divides the true integral trace separately.

Put $S_{\rm tail}(n)=\sum_{j\ge3}w_j\chi_{K_j}(n)$ and $d_{\rm tail}(n)=\sum_{j\ge3,\,\chi_{K_j}(n)=-1}w_j$. The same multiplicative charge on the integers in the lower bound now gives
$$
 P^{d_{\rm tail}(n)} P_{K_1}^{k_1}\le \prod_{q\mid n}|a_q|\le 2^{\omega(n)}\sqrt n .
$$
Indeed each negative tail field is charged at one prime where its sign is negative, and $P_{K_1}$ is charged once at every seed prime. The two assignments use disjoint sets of coefficient prime powers and each assigned divisor divides the corresponding $a_q$. Therefore
$$
 S_{\rm tail}(n)=1-w_1-w_2-2d_{\rm tail}(n)
 \ge 1-\frac{\log n}{\log P}+(2k_1-1)w_1-w_2-o(1)
 \ge 1-\frac{\log n}{\log P}-o(1).
$$
This has the same fixed positive lower bound since the entire lower family still has $\log n/\log P<1-c_2$ with fixed $c_2>0$. Its harmonic mass is $\gg\rho\log P$. By nonnegativity of the sieve and its uniform ordinary quadratic-character estimates (4) in the diffuse-sign theorem,
$$
  \rho\log P\ll\mathcal H(S_{\rm tail}^2)
       \ll (\sum_{j\ge3}w_j^2+o(1))\rho\log P\le(w_3+o(1))\rho\log P.
$$
This contradicts $w_3\to0$. A diagonal choice of powers and thresholds gives the asserted uniform alternative.
