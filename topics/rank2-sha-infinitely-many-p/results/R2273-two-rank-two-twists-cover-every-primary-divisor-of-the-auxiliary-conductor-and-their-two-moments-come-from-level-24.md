# R2273 — Two rank-two twists cover every primary divisor of the auxiliary conductor and their two moments come from level 24

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-rank-two-twists-cover-every-primary-divisor-of-the-auxiliary-conductor-and-their-two-moments-come-from-level-24.md)。以下保留全部证明正文。

# Two rank-two twists cover every primary divisor of the auxiliary conductor and their two moments come from level 24

We use the published rank bound of Ota for rational modular symbols. The first result gives a full logarithmic count for the candidate study primes of the single curve $389\mathrm a1$. The second uses two fixed rank-two quadratic twists with full rational two-torsion. On every good auxiliary prime inert in one fixed quadratic field, at every sufficiently large $p\mid q-1$, one of the two twists satisfies Ota's local condition. This covers the entire power $p^{v_p(q-1)}$. Two explicit sums of the modular symbols of one level-$24$ form provide the two arithmetic inputs. Establishing that the resulting integer defects have unbounded prime support would settle the research problem.

The [earlier non-CM single-coefficient note](../notes/2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md) already proves that a quadratic coefficient of the curve $E_*:y^2=x^3+5x^2-12x$ certifies finiteness of the whole usual $\Sha[p^\infty]$. It supplies infinitely many eligible pairs with $p=P^+(q-1)>q^{0.677}$. The [CM integral-symbol result](../notes/2026-12-10-an-integral-rational-modular-symbol-moment-and-the-size-of-its-common-conductor-divisor.md) treats a CM norm-axis moment and the common divisor on suitable split auxiliary primes. The [ramified result for 389](../notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md) recovers an order in a fixed-study-prime anticyclotomic series. The [level-720 Brandt table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) treats a residue-unit order for the CM curve with coefficient 225. Here the quarter-power range and the complementary non-CM pair use ordinary cyclotomic modular symbols. No assertion from the recent proposed quaternion-moment criterion is needed.

## The published local condition and the integral coefficient

For a fixed non-CM curve $E/\mathbf Q$ and prime $q$ of good reduction, let $d_E$ clear the denominators of its real modular symbols in the minimal differential periods. Such a single positive integer exists by the finite generation of relative integral modular homology and rationality of the period-normalized symbols. Choose a primitive root $g$ modulo $q$ and put
$$
 S_E(q)=d_E\sum_{a=1}^{q-1}[a/q]^+_E
                   \binom{\operatorname{ind}_g(a)}2\in\mathbf Z,    \tag{1}
$$
taking least nonnegative indices. Let $r_p(E)$ be the corank of the usual $p$-infinity Selmer group. Ota's Theorem 5.17 places the Mazur–Tate element of conductor $q$ in the $\min(p,r_p(E))$-th power of the augmentation ideal over $\mathbf Z_p$, provided $p\nmid 6N\#E(\mathbf F_p)\prod_{v\mid N} c_v$, $T_pE$ has full image and $E(\mathbf F_q)[p]$ is cyclic or zero. The theorem applies to the full integral augmentation ideal, including $p^2\mid q-1$. [Ota, American Journal of Mathematics 140 (2018), Theorem 5.17](https://doi.org/10.1353/ajm.2018.0012) · [Theorem and Remark 6.2 in the author's text](https://arxiv.org/pdf/1509.00682)

In particular the auxiliary case $a_q(E)\equiv2\bmod p$ is allowed if Frobenius is nontrivial unipotent on $E[p]$. The condition excludes only full rational $p$-torsion there. Indeed assuming $q\equiv1\bmod p$, the characteristic polynomial at trace two is $(X-1)^2$. Its fixed subspace has dimension one unless the entire matrix is the identity. At the study place itself, for sufficiently large $p$ the condition $p\nmid\#E(\mathbf F_p)$ is equivalent to $a_p(E)\ne1$ by Hasse's bound. Serre's open image theorem leaves finitely many exceptions to full $p$-adic image for each fixed non-CM curve.

For $p^e\parallel q-1$, $p>3$, consider the homomorphism to $(\mathbf Z/p^e)[T]/(T^3)$ sending the element of the Galois group corresponding to $g$ to $1+T$. It is well defined since $\binom{q-1}{1},\binom{q-1}{2}$ vanish modulo $p^e$. Complex conjugation maps to one, so the imaginary symbols cancel and the quadratic coefficient after clearing $d_E$ is (1) modulo $p^e$. If $r_p(E)\ge2$ the constant and linear coefficients vanish as well under the stated hypotheses. This also proves generator-independence of $v_p(S_E(q))$ truncated at $e$ for such a pair, since changing the generator multiplies its first possible quadratic coefficient by a unit. Therefore if $\operatorname{rank}E(\mathbf Q)=2$, the implication is
$$
           p^e\nmid S_E(q)\quad\Longrightarrow\quad
                      \#\Sha(E/\mathbf Q)[p^\infty]<\infty.        \tag{2}
$$
Indeed the nonzero quadratic coefficient rules out $r_p(E)\ge3$ and the usual Kummer sequence bounds it below by two. A cofinitely generated primary group of corank zero is finite. This proof leaves the finite reduced group unrestricted.

## The single curve 389a1 has full admissible mass above a quarter power

Use $E=389\mathrm a1$ or the curve $E_*$ of the earlier note. The former is the fixed non-CM rank-two curve of conductor 389, with model $[0,1,1,-2,0]$; the latter has an explicit two-isogeny descent proof in the earlier note. [Cremona/LMFDB record for 389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/)

Let $0\le\eta\le1/2$. In a sum over good prime conductors $q\le X$ and primes $p\mid q-1$ weight each pair by $\log p$. For $1/4\le\eta\le1/2$ the total weight of pairs with $p>X^\eta$ satisfying the hypotheses of (2) is
$$
                              (1-\eta)X+o(X).                       \tag{3}
$$
In particular the entire half mass $X/2+o(X)$ persists for $p>\sqrt X+1$. For any fixed $1/4\le\alpha<\beta\le1/2$ the weight in $X^\alpha<p\le X^\beta$ with $p\equiv v\bmod m$, for fixed $(v,m)=1$, is $(\beta-\alpha)X/\phi(m)+o(X)$. One can instead specify a fixed Chebotarev set of study primes of density $c$, replacing $1/\phi(m)$ by $c$.

Before the local conditions these formulas follow from the [shifted-prime count](../notes/2026-12-12-large-admissible-study-primes-and-the-exact-average-required-of-the-tame-quaternion-moment.md), using all rational prime $q$ in place of the progression $1\bmod4$. In detail the total log weight is $X+o(X)$ by the prime number theorem, as prime powers of exponent at least two cost $o(X)$. Bombieri–Vinogradov evaluates $\sum_{p\le X^\eta}\log p\,\pi(X;p,1)$ as $\eta X+o(X)$ up to the square-root logarithmic cutoff, and Brun–Titchmarsh handles the transition. On a subinterval below the cutoff the same bound on the sum of absolute errors permits *arbitrary* selection of the study primes. The logarithmic prime number theorem on the selected fixed progression or Chebotarev set gives the stated coefficient. [Bombieri](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708)

To bound the auxiliary loss for $Z<p\le\sqrt X+1$, it suffices to count even the stronger obstruction $p^2\mid\#E(\mathbf F_q)$. Write $q=1+hp$, $a_q=2+bp$. Then $|b|\le(2\sqrt X+2)/p$ and $h\equiv b\bmod p$. For each $p$ the number of possible integers $q$ is
$$
          O\big((1+\sqrt X/p)(1+X/p^2)\big).
$$
The weighted sum over these $p>Z$ is $O(X^{3/2}/Z^2+\sqrt X\log X)$, using the prime number theorem upper bound in dyadic ranges. There is no obstruction for $p>\sqrt X+1$. At the endpoint $\eta=1/4$ take $Z=X^{1/4}\log X$. The interval between $X^{1/4}$ and $Z$ has weight $O(X\log\log X/\log X)$ by Brun–Titchmarsh. This proves that the auxiliary loss is $o(X)$. The elementary argument is consistent with the unconditional quarter-power range in Duke's work on the first invariant factor. His stronger almost-all exponent assertion for general non-CM curves assumes GRH. [Duke](https://doi.org/10.1016/j.crma.2003.10.006)

At the study place there is no loss for $E_*$ outside a finite set since its good reductions have rational two-torsion. For $389\mathrm a1$ use the unconditional fixed-trace estimate
$$
    \#\{p\le Y:a_p(E)=1\}\ll_E Y(\log\log Y)^2/(\log Y)^2
$$
of Thorner–Zaman. In the dyadic interval $X/2^{j+1}<p\le X/2^j$, $p>X^{1/4}$, each such prime has conductor weight at most $O((\log X)2^j/(j+1))$ by Brun–Titchmarsh applied to $1\bmod p$ (use an absolute bound for $j=0,1$). The fixed-trace bound on this interval is $O_E((X/2^j)(\log\log X)^2/(\log X)^2)$ since its logarithmic upper endpoint is comparable to $\log X$. Summing $1/(j+1)$ gives $O_E(X(\log\log X)^3/\log X)=o(X)$. All other study exceptions are finite. [Thorner–Zaman, Theorem 1.4](https://doi.org/10.1093/imrn/rnx031)

Accordingly, on the full set in (3), if the weight further restricted by $p\mid S_E(q)$ has lower limit after division by $X$ strictly below $1-\eta$, (2) proves the research target. A deficit $\epsilon X$ at any such $X$ gives $\gg_\epsilon X^\eta$ different successful study primes: at least $\epsilon X/\log X$ pairs are needed, and a single $p>X^\eta$ occurs for at most $O_\eta(X^{1-\eta}/\log X)$ conductors by Brun–Titchmarsh (or the integer bound when $X/p<3$). Prime powers have total repeated weight $o(X)$ so one may instead use the sharper $p^e$ test. This supplies a quantitative threshold, not the missing deficit estimate.

## Two exact rank-two twists and all powers of every prime on an inert progression

For $d$ squarefree define
$$
 E(d):\quad y^2=x(x-d)(x+3d).
$$
Use $A=E(39)$, $B=E(-14)$. Their common invariant $j=2^4\,13^3/3^2$ is nonintegral, hence both curves are non-CM; all their two-torsion is rational. Their Mordell–Weil ranks over $\mathbf Q$ are both exactly two. In Yoshida's notation they are $E_{-39}$ and $E_{14}$ in the rank-two table, also identified as the $\pi/3$-curve at 39 and the $2\pi/3$-curve at 14. This uses the Mordell–Weil ranks in the paper, independently of any conjectural orders of $\Sha$ in its tables. [Yoshida, Section 5, Table 6](https://www.jstage.jst.go.jp/article/kyushujm/55/2/55_2_387/_article) · [Janfada–Salami–Dujella–Peral, introduction](https://dujella.github.io/pdf/2Pi3.pdf)

The relative twist is the square class $-546$. At every good $q$ inert in $\mathbf Q(\sqrt{-546})$ the two Frobenius actions on residual $p$-torsion are negatives of one another for odd $p\ne q$. Consequently they cannot both be the identity. For $p\mid q-1$, even the stronger failure $p\mid\#E_i(\mathbf F_q)$ cannot hold on both sides when $p>2$, since the two traces are negatives and would both have to equal $2\bmod p$. At the study prime itself rational two-torsion makes both curves non-anomalous for every sufficiently large good $p$ by Hasse. Thus in this progression there is a fixed finite set of study exceptions for the pair, **independent of $q$**, and for every remaining $p\mid q-1$ at least one curve satisfies (2) at the entire conductor precision. In particular no quarter-power cutoff is needed here.

Here is a precise integer retaining all the available directions on either curve. Put $m_q=(q-1)/2$. Let $h_i(q)$ denote the smaller invariant factor of the finite abelian group $E_i(\mathbf F_q)$, allowing it to be one, and define
$$
 U_i(q)=\prod_{\substack{p^e\parallel m_q\\p\mid h_i(q)}}p^e,
 \qquad
 D(q)=\frac{m_q}{\gcd(m_q,U_A(q)S_A(q),U_B(q)S_B(q))}.           \tag{4}
$$
For any $p^e\parallel m_q$ the row for $i$ is suppressed exactly if the curve has full residual $p$-torsion. At least one row remains for every sufficiently large $p$. On an unsuppressed row $U_i(q)$ is a unit modulo $p^e$. It follows that $p\mid D(q)$ outside the fixed exceptions certifies (2) on at least one curve, and that $v_p(D(q))$ is the maximum of $(e-v_p(S_i(q)))_+$ over the unsuppressed rows. The valuation of zero is taken to be infinite. If a test using only the Frobenius trace is preferred, one can replace each $h_i$ by $\gcd(q-1,a_q(E_i)-2)$ in the definition of $U_i$; this can discard a cyclic unipotent row, but still cannot discard both. Neither construction demands simultaneous nonvanishing of the two moments.

If the integers $D(q)$ have infinitely many different prime factors, at least one of the two fixed curves satisfies the original problem. Under the contrary assumption their prime factors are in a fixed finite set $S$. One can then specify an **entire reduced arithmetic progression** of inert $q$ on which (4) equals one. Include the fixed study exceptions and $2,3,7,13$ in $S$. Require $q\equiv-1\bmod p$ at every odd $p\in S$ and $q\equiv3\bmod4$. Among the classes $3,7\bmod8$ choose the one for which $(-546/q)=-1$. This is possible because $-2184=(-8)\cdot273$, where $273$ is an odd fundamental discriminant, and $(-8/q)$ takes opposite values on those two classes. The Chinese remainder theorem gives the progression; it has positive density among primes, apart from finitely many bad conductors. Now $(m_q,\prod_{p\in S}p)=1$. In particular $m_q$ divides **both** protected integers in (4) for all such $q$. The two protections never remove the same odd primary factor. This assertion leaves open a defect for the actual symbol sums.

## Both rows are sums on the level-24 modular curve

The source $E(1)$ is the curve $E_{-1}$ in Yoshida's notation, of conductor 24. Let $f_0$ be its normalized weight-two newform, and let $f_i$ correspond to $E(d_i)$ for $d_A=39$, $d_B=-14$. The primitive quadratic characters $\eta_i$ have conductors $M_A=156$ and $M_B=56$, from fundamental discriminants $156$ and $-56$. For a cusp $x$ write $\lambda_f(x)=2\pi i\int_{i\infty}^x f(z)\,dz$. For $q$ prime to these conductors one has the exact identity
$$
  \sum_{u\bmod M_i}\eta_i(u)\lambda_{f_0}(a/q+u/M_i)
                 =\tau(\eta_i)\lambda_{f_i^{(M_i)}}(a/q),          \tag{5}
$$
where $f_i^{(M_i)}$ removes all Fourier coefficients with index noncoprime to $M_i$. To prove it, sum the convergent expansions first at positive imaginary part and use the quadratic Gauss identity at every Fourier index. The coprime Fourier coefficients are those of the elliptic quadratic twist. Taking the cusp limit proves (5). Depleting at $l\mid M_i$ on the modular form acts by $1-a_l(E_i)V_l+\mathbf1_{l\nmid N_i}l V_l^2$, with $(V_lf)(z)=f(lz)$. Therefore on its integrated symbols it acts by the group-ring factor
$$
              1-\frac{a_l(E_i)}l[l]^{\pm1}
                   +\frac{\mathbf1_{l\nmid N_i}}l[l]^{\pm2}.
$$
The common choice of signs reflects whether the index $a$ or its inverse labels group elements. The constant augmentation $1-a_l(E_i)/l+\mathbf1_{l\nmid N_i}/l$ is nonzero: at good $l$ it is $\#E_i(\mathbf F_l)/l$ and at bad $l$ one has $a_l(E_i)=0,1$ or $-1$. The product is a fixed rational unit outside finitely many primes.

For the positive discriminant in (5) take the real part, and for the negative discriminant take the imaginary part. The quadratic Gauss sum is real of absolute value $\sqrt{156}$, respectively purely imaginary of absolute value $\sqrt{56}$. Dividing by the base real period, respectively by the absolute imaginary period, gives the true positive symbol on the twist up to a fixed nonzero rational multiplier and the displayed depletion factors. Indeed over $\mathbf Q(\sqrt{d_i})$ the twist isomorphism scales rational invariant differentials by a nonzero rational multiple of $\sqrt{d_i}$ or its reciprocal. The real period line of a positive twist corresponds to the real line of the base, and for the negative twist it corresponds to the imaginary line. The use of a least period, an invariant cycle, or a doubled real period only changes a fixed rational factor because the two involution eigenspaces on rational homology have dimension one. The ratio $\sqrt{M_i/|d_i|}$ is rational for both discriminants.

Clear all these fixed period denominators once. For any unsuppressed row and $p^e\parallel m_q$ outside the fixed exceptions, the original element belongs to $I^2$, since its curve has rank two. Modulo $p^e,T^3$, multiplication by the depletion factors therefore acts on the quadratic coefficient by their constant augmentation alone. Thus using the common level-24 source in (1) and (4) preserves all the truncated valuations used in those formulas. In particular the two arithmetic inputs are genuine modular-symbol sums at explicitly specified rational cusps of denominators dividing $156q$ and $56q$, including the required odd-symbol line of the negative twist.

The single-curve asymptotic and the two-curve progression use only published results and the arguments above. They do not give a lower bound for the orders of the actual residues in (4) or an upper bound on the common divisor of (1) with the eligible prime factors of $q-1$.
