# R4635 — Removing exterior primes by integral zero Hecke rows while preserving the original Fermat readings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-removing-exterior-primes-by-integral-zero-hecke-rows-while-preserving-the-original-fermat-readings.md)。以下保留全部证明正文。

# Removing exterior primes by integral zero Hecke rows while preserving the original Fermat readings

Fix $q=19$ or $37$, the complete mixed split and inert shell product $V_q(m)$ of [the interval construction](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md), and its old markings and positive depths. Let $Q$ be its largest actual quaternion norm at $m=1$. It is odd and $1\bmod3$, its shell has coefficient one, and every smaller norm divides $Q$. Include all marked primes and $3q$ in $M$ and restrict auxiliary good indices to $(m,M)=1$. The following assertions concern fixed $Q,M$. For $K=\mathbf Q(\omega)$ call a split rational prime $\ell$ eligible if its old cubic rotation $\kappa_\ell$ is nontrivial and $\ell\nmid 6QM$. Outside the markings all possible denominator primes of these rows are eligible. Finitely many extra primes dividing a freely enlarged $M$ may be kept in the exceptional set.

**Proved.** There is a single set $\mathcal E$ of exterior primes, depending on the fixed markings, with
$$
            \#\{\ell\in\mathcal E:\ell\le X\}
                     \ll_{Q,M,A} X/(\log X)^A \qquad(A>0).             \tag{1}
$$
Every integral product $Z=\prod_m V_q(m)^{c_m}$ can be changed by an explicitly specified integral product of further complete rows $V_q(m_\ell)^{n_\ell}$ to $Z^*$ supported only on $\mathcal E$. Each added row has $a_{m_\ell}(f_0)=0$ as an integer. Thus the original Hecke multiplier $\sum_m c_m a_m(f_0)$ is unchanged, as are the original marked angular readings through their full specified finite precisions. In particular this operation applies to the integral heat products with multiplier $3^{h_Y}$ and keeps their nonzero $11$ witness. The correction uses no local extraction of a root.

If $X$ bounds the largest rational denominator prime of the input, it also bounds every prime in the output. The same correction satisfies the following unnormalized bound, with $h$ denoting absolute logarithmic Weil height:
$$
  h(Z^*)+\sum_\ell |n_\ell|
   \ \le\ (1+h(Z))
     \exp\!\left(o_{Q,M}\!\left(\frac{X\log\log X}{\log X}\right)\right)
            \qquad(X\to\infty).                                        \tag{2}
$$
The count in (1) implies $\sum_{\ell\in\mathcal E}(\log\ell)^a/\ell<\infty$ for every fixed $a\ge0$. The bounds permit large exponents at the surviving primes. They give no decrease of total height compared with the input.

## A highest prime in a row with zero native multiplier

Fix an inert $t>3$ prime to $QM$. For an eligible $\ell$ seek a rational split prime $b$ with nontrivial old cubic rotation such that
$$
             Qm=\ell+12b,\qquad (m,M)=1,\qquad v_t(m)=1.               \tag{3}
$$
Require $b\nmid 6QM$ and $12b<\ell$. Then $m=1\bmod3$, and multiplicativity and $a_t(f_0)=0$ give $a_m(f_0)=0$. The actual valuation of the row $V_q(m)$ at either marked place over $\ell$ is $\pm144$. Indeed its norm-$\ell$ coordinate occurs only in the highest shell. The other coordinate has norm $12b$, with ideal shapes $2\sqrt{-3}\,\mathfrak b$ and $2\sqrt{-3}\,\bar{\mathfrak b}$. All these coordinates are units at the marked good primes. The ratio of the two candidate cubic colors is $\kappa_b$, and their product is $\kappa_\ell^{-1}$, both nontrivial. Exactly one signed color survives. Its interchange and conjugation orbit has four ideal pairs, with $36$ unit representatives each and the same signed valuation. This is the [exact highest-shell calculation](../notes/2026-12-14-prime-hecke-indices-preserving-the-actual-fermat-readings-with-simple-denominator-primes-in-prescribed-cubic-classes.md), which only uses the displayed prime norm conditions on $b,\ell$. The same reference proves that all valuations of every complete raw row are divisible by $144$.

Call $\ell$ removable if at least one such $b$ has the further property that every exterior valuation of $V_q(m)$ at a prime greater than $\ell$ vanishes. Choose the least such $b=b_\ell$. This finite definition tests $12b<\ell$ and the actual complete products. Let $\mathcal E$ consist of the eligible primes which are not removable, together with the finitely many permitted extra places. In proving (1) we bound the least successful $b$ on a large subset as well.

For a fixed finite set of nonzero positive shifts $D$, one can impose in addition to (3) that $12b-d$ is never a nonnegative Eisenstein norm for $d\in D$. Choose distinct auxiliary inert primes $s_d\nmid 6QMtd$ and prescribe
$$
                12b\equiv d+s_d\pmod{s_d^2}.
$$
Then $v_{s_d}(12b-d)=1$. A positive norm has even valuation at $s_d$, and the congruence excludes zero as well. To impose (3), for each $r>3$ dividing $QM$ choose a unit class $u_r\bmod r$ for $m$ with $Qu_r-\ell\ne0\bmod r$ whenever $r\nmid Q$. When $r\mid Q$ the latter inequality is automatic for $\ell\nmid QM$. Choose $u$ with these local conditions and $u\equiv t\bmod t^2$. At primes $r>3$ prescribe $12b\equiv Qu-\ell$ modulo $Q\operatorname{rad}(QM)_{>3}t^2$, where the radical subscript keeps only the primes greater than three. For $\ell$ outside the finitely many primes in this modulus the prescribed $b$ is a unit. It ensures all required constraints on $m$. At two, $Q,m$ are odd and $12b$ is even. At three, $\ell,Q=1\bmod3$. Take $b=1\bmod3$. The cubic extension of $K$ cut out by the old rotation is $S_3$ over $\mathbf Q$ with maximal abelian subfield $K$. Chebotarev in its compositum with the cyclotomic field of the prescribed congruences therefore supplies a prime $b$, split in $K$ with nontrivial cubic rotation, in every indicated residue class. Avoid the finitely many excluded primes. If a candidate $\ell$ equals a prime in a fixed stage's moduli we can throughout count it as a finite exception at that stage.

For fixed $D$ only finitely many classes of $\ell$ enter this prescription. Choose one $b$ for each. On taking $\ell$ sufficiently large all choices satisfy $12b<\ell$. Every possible denominator prime larger than $\ell$ in its row must then be $\ell+d$ with $0<d\le12b$. Such a larger prime occurs only in the top shell, in a coordinate of norm exactly $\ell+d$. The other coordinate would have norm $12b-d$. Thus none of the shifts in $D$ can be a larger denominator prime, including when $\ell+d$ is an actual prime.

Start with the empty shift list and the finite table of choices just constructed. If a chosen row has a higher exterior prime, add one of its actual positive shifts to the list and repeat with the new table. At every fixed finite depth there are finitely many lists and finitely many possible $b$, by induction. Let $D_k'$ bound the numbers $12b$ appearing in the first $k$ tests. For all sufficiently large $\ell$, failure to produce a row ending at $\ell$ in the first $k$ tests requires $k$ distinct positive shifts $d_1,\ldots,d_k\le D_k'$ with $\ell,\ell+d_1,\ldots,\ell+d_k$ all prime. For each of the finitely many tuples the Selberg upper-bound sieve gives $O_{Q,M,k}(X/\log^{k+1}X)$ candidates through $X$; inadmissible tuples give only finitely many. This is the classical prime-tuple upper bound, for instance Friedlander and Iwaniec, *Opera de Cribro* (2010), Theorem 7.16. Each fixed $k$ gives this estimate both for nonremovable primes and for removable primes with $12b_\ell>D_k'$. This proves (1) for the same set $\mathcal E$ for every fixed $A$; no growing sieve dimension or uniform Chebotarev constant is used.

## Integral triangular elimination and its cost

Fix one place above each eligible rational prime. For the current input $Z_{\mathrm{cur}}$ and the largest remaining removable prime $\ell$ with nonzero valuation $v_\ell$, set
$$
 n_\ell=-\frac{v_\ell(Z_{\mathrm{cur}})}{v_\ell(V_q(m_\ell))},
 \qquad Z_{\mathrm{new}}=Z_{\mathrm{cur}}V_q(m_\ell)^{n_\ell}.           \tag{4}
$$
The denominator is $\pm144$ and the numerator is a multiple of $144$. The pair of opposite valuations is eliminated, and every larger valuation stays unchanged. This terminates at or before the last prime $\le X$ and never introduces a larger prime. Changing the choice of place does not change $n_\ell$.

For completeness, normalize every integral valuation column by $144$ and choose its sign to have pivot $1$. For decreasing primes $\ell>u$, write $b_{\ell u}$ for the resulting off-diagonal entries. The unit triangular recursion (4) expands the output valuations and elimination exponents as sums over strictly decreasing chains of primes; an entry of the inverse triangular matrix is a signed sum of products of the entries along these chains. A chain with a final surviving place has the same expansion by adding its final off-diagonal step. Through $X$ there are at most $2^{\pi(X)}$ decreasing chains. Initial normalized entries have magnitude $O(1+h(Z))$ since $2h(Z)=\sum_\ell |v_\ell(Z)|\log\ell$.

Here is a bound for each chain product. Always $Qm_\ell<2\ell$. Counting pairs of Eisenstein integers in disks of radius $\sqrt{2\ell}$ gives $|b_{\ell u}|\ll_{Q,M} X^3$ for $\ell\le X$; this also bounds each individual correction row before triangular elimination. The finitely many shell coefficients are fixed, and each local valuation of one argument is $O(\log X)$. There are $O(\log X)$ steps with $u\le3\ell/4$. Also, except at $O_{Q,M}(X/\log^3X)$ upper nodes, $12b_\ell\le D_2'$ by the two-test bound above. These two sorts of steps together contribute $O_{Q,M}(\log^2 X+X/\log^2X)$ to the logarithm of the chain product, with zero products omitted.

At every other step with $\ell$ large, $u>3\ell/4$ and $Qm_\ell=\ell+12b_\ell<2u$. Only the top shell can contribute, the norm of one coordinate is exactly $u$, and the other has norm $\ell-u+12b_\ell$. The two prime ideals above $u$, their unit representatives, and the elementary bound of $6d(v)$ for the number of Eisenstein integers of norm $v>0$ give
$$
       |b_{\ell u}|\ll_{Q,M} d(\ell-u+12b_\ell)
          \ll_{Q,M,\epsilon}(\ell-u+D_2')^\epsilon .
$$
The finitely many small upper nodes can be absorbed in the constant. For a chain with $j$ such steps, the sum of their positive gaps is at most $X$. Its remaining logarithmic cost is at most
$$
   j\log C_{Q,M,\epsilon}
       +\epsilon j\log(D_2'+X/j),\qquad j\le\pi(X)\ll X/\log X .
$$
The second term is $O(\epsilon X\log\log X/\log X)$ for fixed markings and sufficiently large $X$, with an absolute implied constant. The first term and the logarithm of the number of chains are $O_{Q,M,\epsilon}(X/\log X)$. Summing over endpoints and inserting their $\log\ell$ height weights costs a further $O(\log X)$ in the exponent. Letting the fixed $\epsilon$ decrease proves (2) for the least-removable-prime choices in (4). Only the two-test exceptional estimate is needed here, independently of how large a fixed $A$ is used in (1).

## The local precision of the transformed integral product

Every index used in (4) is prime to $M$ and has true integral good Hecke multiplier zero. Applying the marked endpoint formulas to each added row gives trivial tame part, logarithm zero modulo $r^{k_r}$ at an inert marked prime of even depth $k_r$, and zero modulo $r^{k_r-3}$ at a split marked prime. At the distinguished inert prime $11$ of depth $2j$ the added logarithm is zero modulo $11^{2j}$. These statements hold independently of the exponents in (4). If a fixed list of correction indices is reused at other depths of the same marked primes, their native Hecke multipliers are still exactly zero; the highest-prime support assertion is for the original fixed shell filters. Thus for the R4627 heat input the multiplier remains $3^{h_Y}$ and, with $j=C+k$ in the interval construction, $v_{11}(Z^*-1)=j+C<2j$. If the respective original derivatives vanish at the selected sets $S_i,S_s$, the unnormalized height obeys
$$
 h(Z^*)\ \ge\
 k\sum_{r\in S_i}\log r+\sum_{r\in S_s}(k_r-3)\log r+
 (j+C)\log11-\log2 .
$$
This uses the nonzero integer attached to the new value $Z^*$ by $Z^*=ca/\overline{ca}$ and coprime ideals $(a),(\bar a)$, as in the interval construction. All its denominator weight is now on the exceptional set (1). In the heat family one may use $X\le QY\log Y$ and $h(Z)\ll_{Q,M}Y^2$ in (2). For fixed markings the correction can grow faster than this input height. The lower bound and (2) therefore leave the original infinite-prime nonvanishing problem open.
