# R2574 — Integral tame Katz moments bound the corank and the elementary divisors of the entire usual primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-integral-tame-katz-moments-bound-the-corank-and-the-elementary-divisors-of-the-entire-usual-primary-group.md)。以下保留全部证明正文。

# Integral tame Katz moments bound the corank and the elementary divisors of the entire usual primary group

Let $E/\mathbf Q$ have rank two and complex multiplication by $\mathbf Z[i]$, and put $K=\mathbf Q(i)$. One can use either $E:y^2=x^3-17x$ or the congruent-number curve $E_{34}:y^2=x^3-34^2x$. Let $p\ge5$ be a good ordinary prime, write $p=\pi\bar\pi$ in $K$, and assume $p\nmid\#E(\mathbf F_p)$. The latter holds automatically for these two curves at all sufficiently large ordinary primes by rational two-torsion and the Hasse bound. Write
$$
 A=\Sha(E/\mathbf Q)[p^\infty]\simeq
    (\mathbf Q_p/\mathbf Z_p)^r\oplus
    \bigoplus_{i=1}^{h}\mathbf Z/p^{b_i},
       \qquad b_1\ge\cdots\ge b_h>0.                                   \tag{1}
$$
The invariants $r$ and the finite quotient by the maximal divisible subgroup in (1) are canonical even though a splitting need not be.

Choose any finite set of distinct rational primes $q_j\equiv1\bmod4$ of good reduction, $q_j\ne p$, such that $p\nmid \#E(\mathbf F_{q_j})$ and $p^{v_j}\mid(q_j-1)/2$, $v_j\ge1$. Let $L/K$ be the compositum of the subextensions of degrees $p^{v_j}$ in the ring class fields of conductor $q_j$. Put $G=\operatorname{Gal}(L/K)$, $R=\mathbf Z_p[G]$, and let $I$ be its augmentation ideal. Write $\mathcal A$ for the integral imprimitive Katz element at the $\pi$-adic CM character, with both primes over each $q_j$ omitted, in Kataoka's construction; allow the usual unramified extension $W=\widehat{\mathbf Z}_p^{\mathrm{ur}}$ of coefficient rings. The integral ideal it generates is also specified intrinsically in the proof below. Multiplication by an integral group-ring unit preserves the ideal bound.

**Theorem.** With ideals extended to $W[G]$, the genuine finite-layer Katz element satisfies
$$
             \mathcal A\ \in\ I^{2+r}\prod_{i=1}^{h}(p^{b_i},I).                  \tag{2}
$$
For a multi-index $\boldsymbol m=(m_j)$, $m_j\ge0$, put $d=\sum m_j$ and fix a target precision $a\ge1$. Require $v_j\ge a+\lfloor\log_p m_j\rfloor$ at each coordinate with $m_j\ge1$. No condition beyond the construction of $L$ is needed at unused coordinates. For generators $\sigma_j$ of the cyclic factors, form the ordinary binomial moment $M_{\boldsymbol m}$ by substituting $\sigma_j=1+T_j$ and taking the coefficient of $\prod T_j^{m_j}$ modulo $p^a$. If that coefficient has valuation $g<a$, then
$$
             r\le d-2,\qquad
             \sum_{i>d-2-r} b_i\ \le g.                                      \tag{3}
$$
The second inequality bounds all of the finite quotient except for at most $d-2-r$ elementary divisors, counted with multiplicity. Arbitrarily many distinct variables can occur with exponent one at depth just $a$.

In particular any nonzero quadratic moment gives $r=0$ and
$$
                 \log_p\#\Sha(E/\mathbf Q)[p^\infty]\le g.                       \tag{4}
$$
This permits $\mathcal A$ to have vanishing quadratic part at residual precision. At a curve of sign $+1$, any nonzero cubic moment also implies $r=0$ by the known ordinary parity theorem. The quadratic criterion itself uses no parity theorem. A degree-$d$ unit moment gives $2+r+h\le d$, recovering a residual dimension bound in that case.

## The arithmetic quotient and the integral ideal

The cyclic factors specified above are independent. The ring class exact sequence for a split $q$ over the class-number-one field $K$ gives a cyclic quotient of order $(q-1)/2$, with the factor two coming from the additional Gaussian units. Its $p$-power subextension is totally ramified at a prime above $q$: the residue-unit factor at that one split place alone surjects onto the ring class quotient. Every other chosen field is unramified there. This gives independence by induction and $G=\prod_j C_{p^{v_j}}$.

Let $Y$ be Kataoka's $S$-imprimitive group for $E[\pi^\infty]$ over $L$ with $S=\{\pi\}$: impose zero localization away from $\pi$ and allow full cohomology at $\pi$. There is a natural injection of the **usual** $\pi$-primary Selmer group of $E/K$ into $Y^G$. At places outside $p$, all infinite-level local point images are zero. At $\bar\pi$, the $\pi$-part of the local point image is also zero: $\pi$ acts as a unit on the formal group, and the finite reduction group tensors to zero in infinite descent. Thus restriction respects these imprimitive conditions. Moreover $E(L)[\pi]=0$. The residual character is nontrivial on inertia at $\pi$ by good ordinary CM reduction; $L$ is unramified there. Global inflation-restriction therefore makes restriction injective.

Complex conjugation exchanges the $\pi$ and $\bar\pi$ direct summands of the full usual Selmer group over $K$. Projection to the $\pi$ summand is an isomorphism on the conjugation-fixed part with inverse $x\mapsto x+cx$. Restriction and corestriction identify this fixed part with the entire usual Selmer group over $\mathbf Q$, as $2$ is a $p$-adic unit. In particular we get an $R$-linear surjection
$$
       Y^\vee\twoheadrightarrow B:=\mathrm{Sel}_{p^\infty}(E/\mathbf Q)^\vee ,
$$
where $G$ acts trivially on $B$. The two rational Mordell–Weil generators contribute two free $\mathbf Z_p$ summands. More precisely, divisible abelian groups are injective, so the infinite Kummer exact sequence gives
$$
               B\simeq(R/I)^{2+r}\oplus
                              \bigoplus_i R/(p^{b_i},I).
$$

[Kataoka, Theorem 1.4, Definitions 2.14, 2.16 and 6.5](https://arxiv.org/pdf/2008.02967) identifies $\operatorname{Fitt}_R(Y^\vee)$ with the twisted projection of his equivariant Katz ideal times its shifted permutation-module correction. Here that correction is the unit ideal on the projected branch. To check this, $L$ and $K(E[\pi^\infty])$ are disjoint: the former ramifies only over the chosen $q_j$, the latter only over $p$ and the bad primes of $E$, and the abelian intersection is unramified everywhere over the class-number-one field $K$. Take $\Sigma$ to consist of the primes over $p$, the conductor primes of the CM character, and the primes over all $q_j$. For each $v\in\Sigma\setminus S$ the decomposition group contains an element on which the prime-to-$p$ part of the CM character is nontrivial. At a $q_j$ this follows from $p\nmid\#E(\mathbf F_{q_j})$, using the two Frobenius factors. At $\bar\pi$ it follows from nonanomalous reduction. At a bad conductor place the finite inertia character is nontrivial and has order dividing $4$. Taking the prime-to-$p$ part of each such element preserves membership in the closed decomposition group and kills its image in $G$. The resulting nontrivial character idempotent annihilates both the corresponding induced permutation module and the trivial module. Consequently it annihilates the kernel of their summed augmentation, the module defining the shifted factor. Its shifted Fitting ideal on this branch is the unit ideal.

Thus over $W$ the twisted and projected element of Definition 2.14 generates the actual Fitting ideal; this is the meaning and normalization of $\mathcal A$ here. Involution on $G$ is harmless for (2) since it fixes $I$. This step concerns arbitrary finite abelian layers permitted by the published theorem. Finally, initial Fitting ideals increase under quotients and multiply under direct sums. Applying these two properties to the displayed surjection and the explicit cyclic presentation of $B$ proves (2). No nondegeneracy assertion for an arithmetic height or for a specialized Selmer-complex determinant is needed.

## Evaluating at finite precision

For $m_j>0$ and $1\le n\le m_j$, the depth condition ensures $n<p^{v_j}$ and
$$
    v_p\binom{p^{v_j}}n=v_j-v_p(n)\ge a .
$$
Indeed $\binom{p^{v_j}-1}{n-1}$ is a unit by the base-$p$ digits of $p^{v_j}-1$. Thus substitution gives a well-defined ring map
$$
  W[G]\longrightarrow
       (W/p^a)[T_j:j]/(T_j^{m_j+1}:j),
       \qquad \sigma_j\longmapsto1+T_j .
$$
Unused variables map to zero in the sense that $\sigma_j$ maps to $1$. The image of $I$ lies in the ideal of positive-degree terms. A contribution from (2) to total degree $d$ must use at least $2+r$ powers of this ideal initially. It can take the positive-degree term in at most $d-2-r$ of the remaining factors. Every other factor supplies $p^{b_i}$. Dropping the largest elementary divisors minimizes the forced valuation, which gives (3). Equivalently, if $d<2+r$ the entire degree vanishes, and otherwise every coefficient has valuation at least $\min(a,\sum_{i>d-2-r}b_i)$. This reasoning works for any representatives of a given element of the analytic ideal; the integral coefficient test itself always refers to a specified representative. For the parity corollary the usual corank is $2+r$, whose parity at an ordinary prime is the root-number parity. [Nekovář, Theorem A](https://arxiv.org/abs/math/0101271)

## A fixed integer polynomial in the Hamilton-quaternion model

This application is conditional on the following exact analytic inputs for $E_{34}$ from the December 2026 preprint of Manvir Jaswal: the Hermitian-square formula of Theorem 7.2(i) with its CM period normalization; the integrality and zero trace of the normalized theta coefficients in Lemmas 7.5–6; the two exact Fourier and permutation transformations of Corollary 7.8; and the quaternion autocorrelation of Lemma A.6. We use the identification of the imprimitive complex interpolation values with the split Katz element up to the integral unit in the interpolation calculation of Proposition 3.1(i). The entire Selmer implication will come from (2). [R2266](R2266-large-admissible-study-primes-and-the-exact-average-required-of-the-tame-quaternion-moment.md) treats the preprint's status and the residual one-integer criterion. The integral Katz theorem above requires none of these additional analytic inputs. [Author's full preprint, §§2, 3.1, 7, 8 and Appendix A](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf)

Take one auxiliary prime $q$ satisfying the theorem. Write $v=v_p(q-1)$ and take the full $p^v$ quotient $G$ of $\mathbf F_q^\times/\{\pm1\}$. For any fixed primitive root $g$ of $\mathbf F_q^\times$, use its discrete logarithm $\operatorname{ind}$ in $[0,q-2]$ and its image as the generator of $G$. For $h\in\mathbf F_q^\times$ set $w_h=s(J_h)w_{17}(J_h\bmod\mathfrak m)\in\mathbf Z$ as in the preprint's §8.1. Here $J_h$ is the indicated normal-form integral Hamilton quaternion of norm $q$ with kernel $(1,h)$ modulo the chosen Gaussian prime above $q$, $\mathfrak m=(1+4i)$, and $s,w_{17}$ are the fixed sign and level-$17$ weights there. Define the ordinary integer polynomial and its quadratic moment by
$$
   Q_q(X)=\sum_{h\in\mathbf F_q^\times}w_h X^{\operatorname{ind}h},\qquad
   S_q=\sum_h(\operatorname{ind}h)^2 w_h.
$$
These integers do not require a choice of study prime. We show the following conditional consequences.

* If $v_p(S_q)=g_0<v$, then the entire usual $A$ is finite and $\log_p\#A\le g_0$. In particular a single nonunit integer reading may certify finiteness.
* At every nontrivial character $\chi$ of $G$, normalize valuation by $v_{\chi}(\chi(g)-1)=1$. Then
$$
                v_\chi\!\left(Q_q(\chi(g))\right)\ \ge\
                           2+\dim_{\mathbf F_p}A[p].                           \tag{5}
$$
* Suppose $g_0=v_p([T^d]Q_q(1+T))$ is finite. If $v>(d+1)g_0+d$, then (3) holds with $g=g_0$. A more precise family of bounds, valid for every integer $s\ge1$, is
$$
 \min_{j\ge0}\{v_p([T^j]Q_q(1+T))+sj\}
       \ \ge\ \min\left(v,\ (2+r)s+\sum_i\min(b_i,s)\right).                  \tag{6}
$$
Thus this application constrains the whole quaternion polynomial. It does not require a nonzero residue of its second coefficient in order to test its higher coefficients.

### The group-ring identities

Use an integral coefficient extension containing the normalized theta coefficients and $\mu_q$, localized at a place above $p$. For $k\in\mathbf F_q^\times$ write $[k]$ for its group element in $G$. Set $B=\sum_{k\ne0}b_k[k]$, with the $b_k$ of the preprint at its original root choice. Let $\iota$ act by inversion in $G$ with coefficients fixed, and use a bar for algebraic complex conjugation before the chosen $p$-adic embedding. The actual normalized theta sum is $B$, since $b_{-k}=b_k$ and each coefficient indexed by $\{\pm k\}$ is $2b_k$. We have $\operatorname{aug}(B)=0$. The order-$p^v$ interpolation formula is supplied by the stated Theorem 7.2(i) for **all** characters of $\mathbf F_q^\times/\{\pm1\}$: apply it character by character on $G$, and use Fourier inversion over characteristic zero. This gives the complex-interpolation group element $B\bar B^\iota/(q s_{34})$. Here $s_{34}=2\sqrt {17}$ is a unit at the primes in use. Interpolating the Katz element introduces only the CM-period unit and the two Euler factors at $p$. Those factors form a group-ring unit because their augmentation is a unit by nonanomalous reduction. This is the same comparison in Proposition 3.1(i), whose character-by-character argument is independent of the exponent of $G$.

Let $N'=\sum_{h\ne0}[h]=((q-1)/p^v)\sum_{\gamma\in G}\gamma$ and $\mathfrak g=\sum_{\ell\ne0}\zeta_q^\ell[\ell]$. Its augmentation is $-1$, so $\mathfrak g$ is a unit in the local group ring. Multiply the additive Fourier identity of Corollary 7.8(ii) by $[\ell]$ and sum over $\ell\ne0$. The terms for $k=0$ give $b_0N'$. For $k\ne0$ the replacement $\ell'=k\ell$ gives $\mathfrak g B^\iota$. On the right the coefficients at the other root choice are, by Corollary 7.8(i) at the prime $17$, a fixed scalar unit times the complex conjugates $\bar b_k$, with a common multiplicative reindexing. Consequently
$$
             \bar B=u[\eta](\mathfrak g B^\iota+b_0N')
$$
for a scalar unit $u$ and a group element $[\eta]$. Multiplication of its inverted identity by $B$ kills $N'$ since $BN'=0$. It follows from the Hermitian-square identity that
$$
                 \mathcal A=U B^2,\qquad U\text{ a group-ring unit}.             \tag{7}
$$
The use of complex conjugation of coefficients and group inversion as distinct operations is essential.

Next take the autocorrelation in Lemma A.6, which gives
$$
                \sum_{k\in\mathbf F_q} b_{hk}b_k
                   =c\, w_h,\qquad c=2\alpha_{\mathfrak m}\alpha_\lambda ,
$$
where $\lambda$ is the chosen prime above $q$ and $c$ is a $p$-unit. In the group ring the terms with $k\ne0$ are the coefficients of $BB^\iota$ (summed on fibers to $G$), whereas each term with $k=0$ gives $b_0^2$. Therefore
$$
         c\,Q_q(\sigma)=BB^\iota+b_0^2N',\qquad \sigma=[g].                      \tag{8}
$$
The norm term in (8) is necessary. At a nontrivial character it vanishes. At every such character both $\mathcal A(\chi)$ and $\mathcal A(\chi^{-1})$ have valuation at least $2+r+h$ by (2), since the image of $I$ is generated by $\chi(g)-1$ and $v_\chi(p^{b_i})\ge1$. Multiplying (7) and its inverse-index identity, then using (8), proves (5).

At degree two, map $G$ to $1+T$ over $(W'/p^v)[T]/(T^3)$ in the chosen integral coefficient extension $W'$. The image of $N'$ is zero, because the coefficients of $1,T,T^2$ in the geometric norm sum are $\binom{p^v}{j}$ for $j=1,2,3$ and $p\ge5$. Write the linear coefficient of $B$ as $b$. Its inverse-index transform has linear coefficient $-b$. Equations (7)–(8) say that the constant and first coefficients vanish and their quadratic coefficients are respectively a unit times $b^2$ and $-b^2/c$. Since $S_q=2[T^2]Q_q(1+T)+[T]Q_q(1+T)$, its order of divisibility, capped at $v$, equals that of the quadratic Katz moment. This proves the first consequence using (4).

### Bounds for all slopes

View the group ring as the quotient of the integral power-series ring in $T$ by $F_v=(1+T)^{p^v}-1$. For $s\ge1$ use the Gauss valuation $w_s(\sum_j a_jT^j)=\min_j(v_p(a_j)+sj)$. It is multiplicative, and unchanged by $T\mapsto (1+T)^{-1}-1$ because this is its own inverse and starts with a unit times $T$. Units of the integral local group ring lift to power-series units, of $w_s$-value zero. Directly from the binomial coefficients,
$$
              w_s(F_v)=v+s,\qquad w_s(F_v/T)=v .
$$
Indeed the linear term of $F_v$ gives $v+s$, whereas for every $j$ the competing value $v-v_p(j)+s j$ is at least that large.

Write $\delta(s)=(2+r)s+\sum_i\min(b_i,s)$. By (7) and (2), a lift of $B^2$ is in $T^{2+r}\prod_i(p^{b_i},T)+(F_v)$ and therefore $2w_s(B)\ge\min(\delta(s),v+s)$. Choose the power-series lift of $B^\iota$ by actual substitution in the chosen lift of $B$. Equation (8) for the integer polynomial now has only multiples of $F_v$ and of $F_v/T$ as additional terms. They contribute valuation at least $v$ (the scalar coefficients are integral). This proves (6).

If $v>g_0+d(g_0+1)$, (6) implies $\delta(s)\le g_0+ds$ for every integer $1\le s\le g_0+1$. Taking $s=g_0+1$ first gives $r\le d-2$. Put $k=d-2-r$. If $\sum_{i>k} b_i>g_0$, take $s=\min(b_{k+1},g_0+1)$. The first $k$ summands in $\sum_i\min(b_i,s)$ equal $s$. The remaining ones sum to more than $g_0$: if $s=b_{k+1}$ none of those remaining are truncated, and if $s=g_0+1$ their first term already exceeds $g_0$. This contradicts $\delta(s)\le g_0+ds$, proving the higher-moment assertion.

The proved integral bounds (2)–(4) supply tests for nonzero positive-precision coefficients of the actual Katz element, and the conditional comparison supplies a single integer polynomial with such tests at all permitted split prime divisors of $q-1$. Neither supplies their nonvanishing for infinitely many distinct study primes.
