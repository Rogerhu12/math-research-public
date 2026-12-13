# R2887 — Private exterior primes of the full native multiples and a height bound uniform in all product exponents

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-private-exterior-primes-of-the-full-native-multiples-and-a-height-bound-uniform-in-all-product-exponents.md)。以下保留全部证明正文。

# Private exterior primes of the full native multiples and a height bound uniform in all product exponents

Use the actual norm-one products $Q_n$ for $E_{225}$ and $G_n=\prod_{d\mid n}Q_{n/d}^{2(\mu*\mu)(d)}$. Put $\beta=(2+\sqrt3)/6$. Let $A=144$ or $48$ be the fixed second-slot norm in [the typical prime-index height theorem](../notes/2026-12-12-the-typical-logarithmic-height-and-simultaneously-primitive-exterior-valuations-of-the-original-angular-product.md). Fix any finite list of distinct strong prime cofactors $m_1,\dots,m_k>2(A+1)$. For every fixed $B>0$, all but $O_{B,\boldsymbol m}(X/\log^B X)$ strong primes $q\in[X,2X]$ satisfy the following simultaneously.

For each $i$ there is a set $\mathcal L_i(q)$ of split exterior primes $l\asymp_{\boldsymbol m}X$. At an oriented place $\mathfrak l$ over each member the **full** valuations satisfy
$$
 v_{\mathfrak l}(G_{m_iq})\ne0,\qquad
 v_{\mathfrak l}(G_{m_jq})=0\quad(j\ne i),\qquad
 \sum_{l\in\mathcal L_i(q)}|v_{\mathfrak l}(G_{m_iq})|\log l
                         \gg_{\boldsymbol m}X(\log X)^{\beta-1}.             \tag{1}
$$
The prime divisors of the nonzero valuation integers used in (1) all belong to one fixed finite set. In addition $\gg_{\boldsymbol m}X/(\log X)^{11/6}$ private columns per row have nonzero valuation of bounded absolute value. In particular for **every** integer vector $(b_1,\ldots,b_k)$, including vectors chosen after $q$ and without an upper bound on their entries,
$$
 h\!\left(\prod_{i=1}^k G_{m_iq}^{b_i}\right)
         \gg_{\boldsymbol m} q(\log q)^{\beta-1}\sum_i|b_i|.                \tag{2}
$$
Here $h$ is the absolute logarithmic height. These are genuine native multiples of the same $q$, so at the marked place all their reductions are powers of $Z_q^{12}$. The estimate prevents a reduction in height below (2) by multiplying these fixed native windows together. The earlier [simultaneous mixed-index triangular minor](../notes/2026-12-12-independent-genuine-mixed-angular-values-on-every-squarefree-subset-even-with-zero-self-readings-at-arbitrary-study-primes.md) only needs to clear the preceding rows at each of its columns.

## All other rows have zero entire valuation

For each $i$ apply the large-prime first-shell construction at $P=m_iq$, looking for $P=A l+n$ with $0<n<P/(2(A+1))$. Then $P/(A+1)<l<P/A$ and $l>q$ for the indicated cofactors. At indices $m_jq$ the only possible contribution to $v_{\mathfrak l}Q_{m_jq}$ is first power for large $X$, since $l^2>\max_jm_jq$. If $l$ divides the second-slot element at $\mathfrak l$, its norm is $hl$ for a positive integer $h\le H$, with $H$ a fixed integer greater than $(A+1)\max_j m_j/\min_jm_j$. The complementary first-slot norm is $m_jq-hl$.

Impose the old inert obstructions for $j=i$, $1\le h<A$, and impose the same kind of obstruction for **every** $j\ne i$, $1\le h\le H$. Choose a different odd inert prime $p$ for each such pair, outside the old data and all $m_jAh$, and prime to $m_i h-A m_j$. The last integer is nonzero for $j\ne i$ since the prime $m_i>A$ does not divide $A m_j$; for $j=i,h<A$ this is also clear. Choose $l$ modulo $p^2$ by
$$
                          h l\equiv m_jq-p\pmod {p^2}.
$$
The specified class for $l$ is a unit. Whenever $m_jq-hl>0$ it now has an inert prime divisor to exact exponent one, so is not a norm. Equality to zero is excluded by the same congruence. Most importantly the target complementary norm $n=m_iq-Al$ is a unit at every one of these new primes, since multiplying it by $h$ gives $(m_i h-A m_j)q\bmod p$. At the target $j=i$, $h>A$ is excluded by size.

Thus every other row has zero entire valuation, while at the target the only possible second-slot norm is $Al$. With the prescribed old generator class $y\bmod720$ the exact target valuation of $Q_{m_iq}$ is therefore the same fixed function $T_y(n)$ of the typical height theorem. Passing from $Q_{m_jq}$ to $G_{m_jq}$ simply doubles all these valuations: every proper-divisor index of $m_jq$ is at most $\max(m_j,q)<l$, and $Q_n$ is supported at rational primes of norm at most $n$. There are no further terms on the marked physical directions.

## Counting the complete private columns

We detail why the almost-all bound and its logarithmic exponent persist after adding the obstructions and replacing a prime index by $P=m_iq$. Divide $q$ into its finitely many fixed residue slices as in the typical theorem, now including all the $p^2$ above and, if desired, $m_i$. At the old primes $P\equiv1\bmod720$ since both factors are strong. Prescribe $l$ by the same old norm of $y$ and the new unit classes just given. The resulting target $n$ is prime to the new $p$ and has a lift to an old unit argument of prescribed norm at all of them, by norm surjectivity on units in an unramified quadratic extension. At $m_i$ choose a unit residue for $l$, giving a unit for $n$ and a local norm there as well. Thus the norm slice for $T_y(n)$ retains its nonzero even projection. The old angular character is unchanged because the extra conditions on its first-slot variable are on its norm alone.

For clarity, the nonnegative model in the typical theorem bounds
$$
          \sum_{n+Al=P} f(n)G^\#(l)
                      \gg X(\log X)^{\beta-1}
$$
for the logarithmically weighted sum with $f(n)=|T_y(n)|$ on its fixed finite-prime-supported values. Its other two choices $f$ give respectively the exponents $5/12$ and $1/6$ in place of $\beta$. Here the unweighted number of primes is obtained after division by $\log X$. To apply that proof at $P=m_iq$, use $X'=m_iX$ as the scale and write $n=br$ with the small squarefree split part $b\le (X')^{1/3}$ and a prime $r\asymp X'/b$ in one of finitely many ray classes. The finite class expansion and character orthogonality still give a nonzero $T_y(br)$ of size comparable to the same product of old angular absolute values. The added norm slices only change the fixed ray field used for the classes. Exclude the fixed prime $m_i$ from $b$. Removing any fixed set of primes leaves the three logarithmic harmonic exponents unchanged.

The lower sieve on $l=(P-br)/A$ still excludes at most one residue of $r$ at each remaining small prime. If that prime divides $b$ it cannot divide $P$, since $q>b$ for large $X$ and $(b,m_i)=1$. If it divides $m_i$ it is already in the fixed modulus, with $l$ a unit. Thus all the local lower bounds and the prime-to-discriminant distribution estimates in the typical theorem apply with these enlarged fixed moduli. The range $0<n<X'/(2(A+1))$ gives the size constraints used above. Finally its Parseval estimate using [Kane's Chebotarev prime approximation, Theorem 4](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) bounds the number of **all integers** $P\in[X',2X']$ failing the model estimate by $O_{B,\boldsymbol m}(X'/\log^B X')$. Sampling at $P=m_iq$ gives the asserted exceptional count for $q$. Union over the finite choices of $i$, slices and the three functions proves (1) and the claimed private-column counts. The fixed finite set for the nonzero valuations is obtained by taking the union of those of the finitely many resulting ray-character expansions and including two.

The sets for different rows are necessarily disjoint because of their nonzero and zero valuations. At each of their marks the valuation of the displayed product in (2) is exactly $b_i v_{\mathfrak l}(G_{m_iq})$. The norm-one height includes half the absolute valuation times $\log l$ at each such rational prime, independently of orientation. Summing (1) proves (2). In particular the fixed cofactor package has no nontrivial multiplicative relation at these $q$. An argument relying on small nonzero native lifts for positive-density $q$ would need more than this finitely generated package, or a height bound compatible with the lower bound (2).
