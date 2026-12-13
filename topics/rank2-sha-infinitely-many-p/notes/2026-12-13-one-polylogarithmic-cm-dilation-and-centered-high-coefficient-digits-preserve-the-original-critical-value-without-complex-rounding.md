# One polylogarithmic CM dilation and centered high-coefficient digits preserve the original critical value without complex rounding

Use $E:y^2=x^3+225$, $v=w^6=x^{-3}$, $F(v)=z(w)/w$, $g(v)=(1+225v)^{-1/2}$, $G$ and $L_p=\partial^{p-1}G(O)/(p-1)!$ from the [original fixed critical-value test](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). At $p=6m+1=\varpi\bar\varpi$ put
$$
 M=2^{\lceil\log_2((\log p)^{1/6})\rceil},\qquad
 r=\lfloor p/(\log p)^2\rfloor,\qquad R_M(v)=G([M]Z),
 \qquad b_j=[v^j]g(v)F(v)^{-p}.
$$
There are constants $K,C,c>0$ independent of $p$, with the following construction. Take $J=\lceil Kp/\log p\rceil$, retaining the exact rational $b_j$ for $0\le j\le J$. For $J<j<m$ take the centered ordinary integer representative $\widetilde b_j$ of $b_j\bmod p^r$, of modulus at most $p^r/2$. Write $\widetilde b_j=b_j$ in the retained range and form
$$
         S_p=M^{1-p}\sum_{j=0}^{m-1}\widetilde b_j[v^{m-j}]R_M(v).
$$
Then $S_p\equiv L_p\bmod p^r$ at both study places and, in both complex embeddings,
$$
                        S_p/L_p=1+O(\exp(-c p/\log p)).               \tag{1}
$$
All higher digits use centered representatives irrespective of the complex sizes or signs of the true $b_j$. The input is a single actual dilation of the original function.

There is an explicit positive rational integer $H_p$ prime to $p$ with $\log H_p=O(p)$ for which $I_p=H_p M^{p-1}S_p$ is integral. Put $N_p=|N_{K/\mathbf Q}(I_p+\varpi^r)|$. Then
$$
   \min(r,v_pN_p)=\min(r,v_\varpi L_p),\qquad
            \log N_p=(1/3+o(1))p\log\log p .                         \tag{2}
$$
This eliminates the factorial order in the [short-slope norm construction](2026-12-13-short-cm-slopes-halve-the-global-norm-cost-while-preserving-the-unshifted-complex-value-and-a-growing-number-of-original-marked-digits.md).

## Exact local input and the low-index denominator

Changing the local variable from $z$ to $w$ in the residue gives
$$
    M^{p-1}L_p=[v^m]R_M(v)g(v)F(v)^{-p}.
$$
The omitted $j=m$ term is zero because $R_M(0)=0$. All coefficients $b_j$ for $j<m$ are $p$-integral: the sole potential nonunit prime denominator of $F$ up to $m$ is at $m$, and its constant is one. This proves the local congruence.

At every prime $\ell$ outside a fixed finite set, the coefficients of $F(v)$ have valuations at least $-6j/(\ell-1)$ at $v^j$ by their denominator $6j+1$. Inverting and raising to an arbitrary positive integer power preserves that additive slope. Primes greater than $6J+1$ do not enter through degree $J$. At fixed primes use a fixed additive slope by the same argument, including the factor $g$. The least common denominator of all $b_j$ for $j\le J$ therefore has logarithm $O(J\log J)=O(p)$ by the harmonic prime sum. This bound is uniform in the exponent $-p$.

The coefficients of $R_M(v)$ through degree $m$ have denominator dividing $D^{6m+1}$ for a fixed positive rational integer $D$, uniformly in the integer $M$. Indeed the original integral Weierstrass formal group in $t=-x/y$ gives integral series $[M]t$ for every $M$. The fixed rational germ $G(t)$ and the fixed substitution $t(w)=w(1+225w^6)^{-1/2}$ have fixed exponential denominator bounds. Composition with the integral zero-constant formal map preserves such a bound. Take $H_p$ to be $D^{6m+1}$ times the low-index denominator above. Enlarge the lower threshold on $p$ so that $p$ is prime to this integer.

## The two coefficient bounds

In a complex embedding write $\rho$ for the common modulus of the six nearest primitive old poles in the flat coordinate. Their residues add at every $p\equiv1\bmod6$, so $|L_p|\asymp_E\rho^{-p}$ by the [six-pole calculation](2026-12-13-a-dyadic-cm-correspondence-preserves-the-unshifted-critical-value-in-every-complex-embedding-and-its-marked-digits-in-a-single-positive-norm.md). The same assertion holds after conjugation. On the circle
$$
              |w|=(\rho/M)(1-C_0/M^6-1/p)
$$
one has $|M z(w)|\le\rho(1-c_0/p)$ for an adequate fixed $C_0$, by $z(w)=w(1+O(w^6))$. Since $G$ has only simple poles on the boundary of the flat disk, its modulus inside this smaller disk is $O_E(p)$. Cauchy's estimate, using $6m=p-1$, now yields
$$
  \frac{|[v^{m-j}]R_M(v)|}{M^{p-1}|L_p|}
          \le C p\exp(Cp/M^6)(\rho/M)^{6j} \quad(0\le j\le m).
$$
Another fixed small disk gives $|b_j|\le (C p/j)^j$ for $1\le j\le m$. To see this use the radius $j/(C_1p)$ for $v$, on which $|g|\ll1$ and $|F^{-p}|\le\exp(O(p|v|))$.

Thus the contribution of the exact omitted tail relative to $L_p$ is bounded by
$$
          C p\,e^{Cp/M^6}\sum_{j>J}(C' p/(jM^6))^j.
$$
A sufficiently large fixed $K$ makes this $O(e^{-c p/\log p})$, since $M^6\ge\log p$. The replacement tail has the same bound: one may bound it by $Cp\,e^{Cp/M^6}p^r\sum_{j>J}(\rho/M)^{6j}$, where $r\log p\le p/\log p$ and $\log M\to\infty$. This proves (1).

Finally $I_p$ vanishes modulo $\bar\varpi$ by the rank-two local bound for $L_p$. Adding $\varpi^r$ makes the conjugate place a unit while preserving the marked truncation after multiplication by the study unit $H_pM^{p-1}$. Its archimedean size is negligible relative to $I_p$ because $r\log p=O(p/\log p)$, $H_p\ge1$ and $\log M\to\infty$. Taking the norm in (1), using $\log|L_p|=O(p)$ and $2\log M=(1/3)\log\log p+O(1)$, proves (2). The norm reading does not give an upper bound of three on its marked valuation for infinitely many $p$.
