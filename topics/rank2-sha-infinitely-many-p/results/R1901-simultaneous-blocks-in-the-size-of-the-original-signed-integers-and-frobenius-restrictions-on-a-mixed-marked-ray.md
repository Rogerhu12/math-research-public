# R1901 — Simultaneous blocks in the size of the original signed integers and Frobenius restrictions on a mixed marked ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-blocks-in-the-size-of-the-original-signed-integers-and-frobenius-restrictions-on-a-mixed-marked-ray.md)。以下保留全部证明正文。

# Simultaneous blocks in the size of the original signed integers and Frobenius restrictions on a mixed marked ray

Fix the coefficient-$225$ curve, the old modulus $90$, the marked rational function $G$ and the original trivial tame character. Write $A_n=A_{n,1}$ for the signed rational integer of [the order-by-order determinant](../notes/2026-12-11-a-signed-rational-determinant-on-each-tame-order-and-the-exact-transfer-on-the-original-trivial-order.md) at a fixed sufficiently large sifted split prime $q$. All statements about $A_n$ apply at sufficiently high levels, so all its prime divisors are exterior. Put $m=n-1$.

## A gap between a single split prime and the remaining values

Let $P$ be the largest prime factor of $(q-1)/2$ and write $\delta_q=P/(P-1)$. For the sifted primes considered here $(q-1)/6$ is odd, so $q\equiv3\bmod4$. Besides a unit and a single prime, whose value necessarily satisfies $\ell\equiv\pm1\bmod q^m$, the original integer must satisfy
$$
                 \log |A_n|\ \ge\ \delta_q(m\log q-\log m)-O_q(1).
                                                                    \tag{1}
$$
The real cyclotomic norm proved in [the exterior-prime congruence](../notes/2026-12-11-a-linear-lower-bound-on-the-teichmuller-congruence-of-every-exterior-prime-of-the-actual-marked-determinant.md) gives $\ell^v\equiv\pm1\bmod q^m$ for each exact prime power in $|A_n|$. Two distinct prime factors already give $(q^m-1)^2$. It remains to treat one factor $\ell^v$ with $v>1$. We may suppose $\ell^v\le q^{2m}$, whence $v=O_q(m)$. Give $\ell$ the unique sign for which $x=\pm\ell$ has odd order $d$ modulo $q$. Since $\ell^v\equiv\pm1\bmod q^m$ and the group of odd order modulo $q$ excludes $-1$, we have $d\mid v$ and $x^v\equiv1\bmod q^m$. Of the cyclotomic factors of $x^d-1$ only $\Phi_d(x)$ is divisible by $q$. The odd-prime lifting formula gives
$$
   m-v_q(v)\ \le\ v_q(\Phi_d(x)),\qquad
          |\Phi_d(x)|\le(\ell+1)^{\varphi(d)}.
$$
It follows that $\log\ell\ge (m\log q-\log v)/\varphi(d)-O(1)$. Since $\varphi(d)$ is bounded at fixed $q$, this first implies that $v$ is itself bounded (use $v\log\ell\le2m\log q$). We can thus absorb the factor $v$ multiplying the last error into $O_q(1)$. If $d>1$, $v/\varphi(d)\ge d/\varphi(d)\ge P/(P-1)$. If $d=1$, then $v/\varphi(d)\ge2$. This proves (1), and in fact $\log m$ can be omitted there by the same boundedness of $v$.

## Simultaneous growth on consecutive levels

In every fixed arithmetic progression of starting levels, for all sufficiently large $X$ there are $X^{1-o(1)}$ starting levels $n\in[X,2X]$ for which simultaneously
$$
 |A_{n+a}|=1\quad\hbox{or}\quad
 |A_{n+a}|\gg_q q^{n+a-1}\frac{\log X}{(\log\log X)^2},
 \qquad 0\le a\le\lfloor\log_q\log\log X\rfloor.                    \tag{2}
$$
The implied constant can also depend on the chosen progression. Take a fixed integer $n_0\ge3$ in it. Set $Y=\lfloor\log X/\log\log X\rfloor$, $D=\lfloor\log_q\log\log X\rfloor$ and $K=\lfloor (Y-2)q^{1-n_0-D}\rfloor$. Work with $n\equiv n_0$ modulo the product of the prescribed modulus and $\mathrm {lcm}(1,\ldots,Y)$. The elementary Chebyshev bound on the latter logarithm is $O(Y)$, giving the stated count. For $1\le k\le K$, $0\le a\le D$ and either sign, choose a prime factor $\ell$ of $kq^{n_0+a-1}\pm1$. This integer exceeds one, $\ell\ne q$ and $\ell\le Y$. Since $\ell-1$ divides the indicated least common multiple, $\ell$ also divides $kq^{n+a-1}\pm1$. For the fixed old primes eventual exclusion is already known. For all remaining $\ell\le Y$, the exterior-prime bound $n+a\le (1+\varphi(q-1)/2)v_q(\ell^{q-1}-1)+O_q(1)$ would give $n+a=O_q(\log Y)$; this is impossible. Thus none of these finitely many forms can be the absolute value of $A_{n+a}$. The actual congruence $A_{n+a}\equiv\pm1\bmod q^{n+a-1}$ leaves the unit or (2). In particular on the branch where exterior support persists at every sufficiently high level, the superlinear factor in (2) holds on the complete blocks.

## One mixed character on the original marking

Take distinct sifted split rational primes $q_1,\ldots,q_k$, with chosen $\lambda_i$ above them, fix this list, and use integers $n_i\ge2$. Put $\Lambda=\prod_i\lambda_i^{n_i}$ and $b_\Lambda=\Lambda/\rho(\Lambda)$ in the notation of the signed determinant. Use one true primitive character $\chi=\prod_i\chi_i$ with primitive wild component of order $q_i^{n_i-1}$ and trivial tame component at each $i$. Its Fourier sum $g_\Lambda(\chi)$ is over the primitive $\Lambda$-torsion marking modulo the diagonal $\mu_6$. In product coordinates it is $1/6$ times the full sum with input $G(\sum_i[u_i]P_i)$, each $P_i$ a primitive marking on its own axis. Thus this is a single value on the mixed ray. Changing the marking changes only the character phase.

Fix a good exterior prime $\ell$ away from $6\cdot90\prod q_i$, where the original old poles are distinct simple poles. Define
$$
 L_0=\mathrm {lcm}_i(q_i-1),\quad s_i=v_{q_i}(\ell^{L_0}-1),\quad
 r_i=\varphi(q_i-1)/2,\quad
 I=\{i:n_i>2s_i+1\}.
$$
If this Fourier sum vanishes at a place above $\ell$, then, for every $i\in I$,
$$
 q_i^{(n_i-s_i)/r_i}
       \ll_{\bf q} \prod_{j\in I}q_j^{s_j}\prod_{j\notin I}q_j^{n_j}.
                                                                    \tag{3}
$$
The constant is uniform in the characteristic, the levels and the primitive characters for the fixed prime list. Consequently, with $Q=\prod_i q_i^{n_i}$,
$$
       Q^{1/[2(1+\sum_i r_i)]}
               \ll_{\bf q}\prod_iq_i^{s_i}\ \mid\ \ell^{L_0}-1.      \tag{4}
$$
The divisibility in (4) concerns integers. If all $i$ belong to $I$ the exponent improves to $1/(1+\sum_i r_i)$. At a fixed good exterior prime these conclusions give simultaneous nonvanishing for all the mixed primitive characters as soon as the largest level is sufficiently high, including when the other levels are fixed.

Indeed Frobenius to the $L_0$th power fixes the ground CM action and acts on each marked primary axis by a unit. Acting on a character sum translates the marking and raises the character values to the corresponding power, hence preserves the condition of being zero. The closed group generated by $\ell^{L_0}$ on the wild characters contains the entire product $\prod_i(1+q_i^{s_i}\mathbf Z_{q_i})$: its logarithms generate each factor, and the orders of their finite quotients are powers of distinct primes. Thus one can vary just the wild character of any active index while fixing the others. Fourier inversion on the active quotients gives the partial translation sums of the single-prime proof at every active index. Their translations range over $E[\lambda_j^{s_j}]$, with nonzero additive character weights, on every originally prescribed coset $[\lambda_j^{n_j-s_j}]P=P_{s_j}$. Each inactive index can be left as its original sum over all units. Only $q_j$-power orders are inverted.

Fix one active index $i$ and fix admissible markings in the other active indices. View the resulting sum as a rational function on $E^{r_i}$ using the actual linear forms $L_\alpha$ for the $i$th tame roots as in the single-prime proof. Its pole and zero degrees are at most the product on the right of (3) times a fixed constant. For the nonvanishing of its polar divisor one may take the $i$th tame representatives modulo $\mu_6$ and keep the other components in full. This follows by rotating all the tame coordinates simultaneously, as both $G$ and the present characters are invariant under that operation. For one fixed $i$th representative the translations from the other indices are distinct. At an active $j\ne i$, two values $\alpha(P_j+T)$ can coincide only if the two tame scalars agree modulo $q_j$, and hence agree, by passing to the quotient modulo the subgroup of order $q_j^{s_j}$. Then the two translations agree. At an inactive index its primitive unit multiples of the marking are all distinct. The differences from different indices lie in distinct primary groups, also disjoint from the fixed $90$-torsion. This separates the poles within a single $i$th linear form. Distinct $i$th tame forms modulo the six rotations project jointly onto $E^2$, so their polar fibres also have no common component. The nonzero divisor of zeros contains a coset of the whole marked axis subgroup $\Gamma^{(i)}_{n_i-s_i}$. The balanced isogeny degree estimate for that very subgroup gives (3). Multiplying the resulting inequalities to powers $r_i$, and using $n_j\le2s_j+1$ for inactive $j$, proves (4).

Finally put $M=\prod_iq_i^{n_i-1}$. Repeating the old lattice decomposition and the local inverse Gauss-product calculation with $\Lambda$ shows
$$
        g_\Lambda(\chi)g_\Lambda(\chi^{-1})/b_\Lambda
                         \in\mathbf Q(\mu_M)^+ .
$$
At each study place the product of the two normalized finite Gauss factors is $\chi_i(-1)=1$. The unramified factors of all other character components cancel in inverse pairs. The remaining original uniformizer factors are exactly the product of the one-place factors with their respective conductor exponents. Over $K(\mu_M)$ the reciprocal markings cancel, and inversion on $\mu_M$ fixes the product. Since $3\nmid M$, the real descent is identical to that for one study place. For the rational norm of this real element every positive exterior valuation $v$ therefore satisfies $\ell^v\equiv\pm1\bmod M$, with the **same sign** at all the study primes. In particular $\ell^v\ge M-1$, while (4) independently grows the prime itself. No equality between this mixed norm and a product of single-axis signed integers was used. Equations (1)–(4) give growth and splitting restrictions on genuine nonunit values; the eventual unit alternative for the single original ray and the required infinite set of study primes remain open.
