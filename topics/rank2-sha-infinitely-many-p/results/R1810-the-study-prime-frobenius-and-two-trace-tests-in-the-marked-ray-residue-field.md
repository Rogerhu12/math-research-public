# R1810 — The study-prime Frobenius and two trace tests in the marked ray residue field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md)。以下保留全部证明正文。

# The study-prime Frobenius and two trace tests in the marked ray residue field

Continue with the population of [large order-$p$ one-sided orbits](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md). Thus $K=\mathbf Q(\sqrt{-3})$, $q=\lambda\bar\lambda$ splits, $p=P^+(q-1)>q^b$ with $2/3<b<0.6759$, and we retain the original marked orbit of $E_{225}$. There is a positive lower proportion of auxiliary primes and a set of study primes of positive lower logarithmic density, each with at least $p^\epsilon$ distinct witnesses for some fixed $\epsilon>0$, for which the original degree-$p$ ray extension has a place of full residue degree at the study prime itself. At this place the trace of the original marked value over the prime-to-$p$ kernel generates the entire unramified local ring. The residue span of its Frobenius conjugates has dimension $p-s$, where $s$ is the first nonzero reduced moment and $s<(3/8)(p-1)$. Two particular traces in that field give the original quadratic and cubic tests.

## The rational Frobenius and the local field

Take either prime over $q$. Write $G=\operatorname{Gal}(K(\lambda)/K)=(\mathcal O_K/\lambda)^\times/\mu_6$, and $D$ for its degree-$p$ subextension over $K$. Let $H=\operatorname{Gal}(K(\lambda)/D)$ and write $q=1+pk$. For large primes in this population, $k$ is a positive multiple of $6$ and $p\nmid k$. The Frobenius of the rational ideal $(p)$ in $D/K$ is the class of $p$ in the multiplicative order-$p$ quotient. If it were trivial, we would have $p^k\equiv1\bmod q$. But $p\equiv-k^{-1}\bmod q$. Hence $q$ would divide $k^k-1$. For $X<q\le2X$ we have $6\le k\ll X^{1-b}$. Counting prime divisors of $\prod_{6\le k\ll X^{1-b}}(k^k-1)$ by its logarithm shows there are only $O_b(X^{2(1-b)})$ such primes $q$. The argument holds for both $\lambda$ and $\bar\lambda$. Discarding this power-saving exceptional set preserves the auxiliary population. The study-prime logarithmic-density and multiplicity argument applies after this discard, since it only used a lower bound $\gg x/\log x$ for the number of witnesses.

For an inert $p$ the unique place $v$ over $p$ therefore has nontrivial Frobenius in $D/K$. For a split $p$ the two Frobenius elements have nontrivial product, so at least one place $v$ has this property for each of $\lambda,\bar\lambda$. Complex conjugation interchanges the two ray extensions and the two places, so either chosen place of $K$ can be treated by allowing the two choices over $q$. Every nontrivial element of the quotient is a generator. The local extension at the selected $v$ is unramified of degree $p$, with residue extension $k'/k_v$ of degree $p$. Write $\tau$ for its arithmetic Frobenius. No assertion that both places are inert in the very same ray extension is used.

## The actual orbit in the residue field

Use the original both-Euler marked values $b_g=\sigma_g b_1\in K(\lambda)$ of [the fixed-field trace construction](../notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md) and put
$$
                  z=\operatorname{Tr}_{K(\lambda)/D}b_1.
$$
The $b_g$ are integral at the study place. The coefficients of their group-ring pushforward to $C_p$ are exactly the conjugates of $z$. The omitted opposite Euler is a unit of the local group ring, and the large-orbit result applies to this pushforward. In the reduction write $\bar z\in k'$ and consider the group polynomial
$$
                 B(X)=\sum_{i=0}^{p-1}\tau^i(\bar z)X^i
                            \ \in k'[X]/(X^p-1).
$$
Its order at $X=1$ is the same $s$ as for the original marked orbit in (2) of the large-orbit result. Choosing Frobenius for the generator simply fixes the logarithmic coordinate. The initial zero coefficients include the augmentation and the linear moment by the existing rank-two congruences. For $0\le i<p$, the reduced binomial moment is
$$
       V_i=\sum_{j=0}^{p-1}\binom ji\tau^j(\bar z)
           =(-1)^i\tau^i(\tau-1)^{p-1-i}\bar z.                     \tag{1}
$$
Indeed $\sum_j X^j=(X-1)^{p-1}$ in characteristic $p$; taking its $i$th divided derivative and multiplying by $X^i$ gives the operator displayed in (1).

Consequently $(\tau-1)^{p-s}\bar z=0$ and $(\tau-1)^{p-1-s}\bar z\ne0$. The vectors $\bar z,(\tau-1)\bar z,\ldots,(\tau-1)^{p-1-s}\bar z$ are linearly independent over $k_v$: apply the top remaining power of $\tau-1$ to a relation at its first nonzero coefficient. They span the same space as the Frobenius conjugates and give their exact rank $p-s$. This is greater than $5p/8$. In particular $\bar z\notin k_v$, so $k_v(\bar z)=k'$ by primality of the degree. The powers $1,\bar z,\ldots,\bar z^{p-1}$ form a residue-field basis. Their lifts form an integral basis by Nakayama's lemma and equality of the free ranks. Thus $z$ itself generates the ring of integers in the unramified extension $D_w/K_v$. The rank of the additive span of its conjugates and the full rank of its ordinary power basis are different assertions.

## An Artin–Schreier coordinate from the rank-zero curve

Let $d_{R,1}$ be the one-sided marked value of $E_{5625}$, let $c_R=L(\bar\psi_R,1)/\Omega_R$, and set $u_R=\bar\epsilon_R(\lambda)$. At the present places $\lambda-u_R$ and $c_R$ are units. Therefore the actual residue
$$
       y=\overline{\frac{\operatorname{Tr}_{K(\lambda)/D}d_{R,1}}
                          {c_R(1-u_R/\lambda)}}\in k'
$$
has $\operatorname{Tr}_{k'/k_v}y=1$, by the trace formula and transitivity. Define
$$
              a=-\sum_{j=0}^{p-1}j\,\tau^j y,\qquad \tau a=a+1 .
$$
The last equality follows by reindexing and the trace-one identity. Hence $a^p-a\in k_v$ and $1,a,\ldots,a^{p-1}$ are a basis. Write $\bar z=\sum_{j=0}^{p-1}u_j a^j$. On this polynomial basis $\tau-1$ is the ordinary forward difference, lowering every positive degree $j<p$ by one with nonzero leading multiplier $j$. Thus
$$
             \deg_a\bar z=p-1-s,\qquad
             V_s=-\,u_{p-1-s}/s!\in k_v^\times .                    \tag{2}
$$
For the last sign apply (1) to the leading term and use $(-1)^s(p-1-s)!\equiv-1/s!\bmod p$.

In particular $u_{p-1}=u_{p-2}=0$. The first two tests in this fixed choice of local Frobenius coordinate are
$$
          V_2=\frac{1}{2}\operatorname{Tr}_{k'/k_v}(a^2\bar z),
       \qquad
          V_3=\frac{1}{6}\operatorname{Tr}_{k'/k_v}(a^3\bar z)
                              \quad\text{if }V_2=0.                  \tag{3}
$$
Indeed $\operatorname{Tr}(a^j)=0$ for $j<p-1$ and $\operatorname{Tr}(a^{p-1})=-1$, by summing $(a+i)^j$ over $\mathbf F_p$. For the first test the degree of $a^2\bar z$ is at most $p-1$; for the second the same holds after the quadratic test vanishes. Any other trace-one source producing a solution of $\tau a=a+1$ changes $a$ by a scalar in $k_v$, leaving these tests unchanged when the preceding moments vanish. Toric primitivity and the large span thus apply at the study prime itself to the original marked value. The missing assertion is that one of the two specified power traces in (3) is nonzero for infinitely many study primes.
