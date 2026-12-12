# R2567 — Uncalibrated division at two distinct fixed supersingular primes recovers the original success set almost surely

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-uncalibrated-division-at-two-distinct-fixed-supersingular-primes-recovers-the-original-success-set-almost-surely.md)。以下保留全部证明正文。

# Uncalibrated division at two distinct fixed supersingular primes recovers the original success set almost surely

Let $A:y^2=x^3+225$ and use the actual points $P_q=BD_qW_{A,q}$ over $M_q=FH_{90q}$ in [the residue-degree criterion](../notes/2026-12-12-residue-degree-normalization-on-one-fixed-supersingular-fiber-detects-exactly-infinitely-many-finite-usual-primaries.md). Keep the fixed rational points $P_1,P_2$ and the signed factor $c(p)$, and put $\mathcal P=\{p\notin S:c(p)\ne0\}$. Thus $\mathcal P$ consists precisely of those study primes outside the fixed finite set for which the full usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite.

Fix any two distinct good rational primes $t,u>3$ inert in $K=\mathbf Q(\sqrt{-3})$. At a fixed place of $F$ over each let $m_t=(-t)^{f_t}$, $m_u=(-u)^{f_u}$ be the integer Frobenius scalars. Add both residue characteristics and the divisors of $(m_t-1)(m_u-1)$ to $S$, along with the usual old exceptions. Put $n_q=(q+1)_{S'}$ and exclude the two exterior primes from the sources. Fix reference prolongations and their Frobenius lifts $g_t,g_u$. Write $H=G_{F^{\rm ab}}$ and choose $h$ with normalized Haar measure on $H$. Use the $t$ prolongation as fixed and the $u$ prolongation transported by $h$, with Frobenius $h^{-1}g_uh$.

Let $R_q^{(t)}, R_q^{(u,h)}$ be their respective canonical $n_q$-divisions of $P_q$, each the unique division fixed by the indicated Frobenius. Both exist by prime-to-residue good reduction, splitting of $M_q$ at the exterior places, and invertibility of the scalar minus one. Their difference
$$
                        Y_q(h)=R_q^{(t)}-R_q^{(u,h)}\ \in A[n_q]       \tag{1}
$$
is a global torsion point. In particular, order comparisons can be made before choosing any common reduction. Reduce all these differences in the $t$ fiber for the residue-degree normalization, writing $f_t(y)$ for the relative degree of a reduced point over the old residue field. Then for Haar-almost every single $h$,
$$
 \begin{split}
 \langle Y_q(h):q\rangle&=\bigoplus_{p\in\mathcal P}A[p^\infty],\\
 \left\langle [f_t(y)]y:\ y=a\,\operatorname{red}_tY_q(h),\
                                   a\in\mathbf Z,\ q\right\rangle
                  &=\bigoplus_{p\in\mathcal P}\widetilde A[p^{a_p}],
       \qquad a_p=v_p(m_t^{\operatorname{ord}_p(m_t)}-1).
 \end{split}                                                         \tag{2}
$$
Thus the normalized set from these two distinct exterior primes is infinite exactly when the original success set is infinite, simultaneously at every remaining prime for almost every prolongation. The next statements distinguish this support assertion from an exact order comparison at finite source levels.

## All possible comparison matrices and their generic behavior

For $p\notin S$, compare the compatible $p$-power canonical divisions of each $P_\nu$ at $t$ and $u$. The differences form the two columns of a $\mathbf Z_p$-linear map $C_p:\mathbf Z_p^2\to T_pA$. Replacing $g_u$ by $h^{-1}g_u h$ translates the matrix by
$$
                          \big(\kappa_{P_1,p}(h),\kappa_{P_2,p}(h)\big).
$$
Indeed $h$ fixes $P_\nu$ and all CM torsion and takes a canonical division for the new lift to the old one. The same statement applies to every $P_q$ as $M_q\subset F^{\rm ab}$. By simultaneous integral Kummer surjectivity for the two fixed rational points in the [fixed fiber theorem](../notes/2026-12-12-residue-degree-normalization-on-one-fixed-supersingular-fiber-detects-exactly-infinitely-many-finite-usual-primaries.md), the resulting matrices, denoted $C_p(h)$, range over the entire product of matrix spaces. Haar measure gives independent uniform $\mathbf Z_p$ matrices in integral Tate bases. The reference choices only translate this product law.

At $p^s\mid n_q$, additivity, CM linearity, and vanishing of the difference on $p^s$-multiples at that level give
$$
 [n_q/p^s]Y_q(h)=[B\xi]\,c(p)\,
          C_p(h)\binom{-L_{q,s}(P_2)}{L_{q,s}(P_1)}\pmod{p^s}.       \tag{3}
$$
More explicitly a $p^s$-multiple of a point of $A(M_q)$ has that point as its canonical $p^s$-division at both exterior places. Formula (3) follows by the [signed point congruence](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). The same congruence allows every row on the two rational points, up to a unit, at arbitrarily high depths, on actual inert rational sources $q$.

Consequently the $p$-component generated in (1) is zero for $p\notin\mathcal P$. At $p\in\mathcal P$ it is the image of the map on $(\mathbf Q_p/\mathbf Z_p)^2$ given by $[B\xi]C_p(h)$. Indeed the finite loss $v_p(c(p))$ can be absorbed at any desired larger depth. Rows giving each of the two coordinate directions may be selected separately, and prime-primary multiples of the single-source points stay in the group. The rank of this divisible image is the $\mathbf Q_p$-rank of $C_p(h)$; one sees this also from Smith form. The zero-rank case and the full-rank case can each be prescribed on any desired set of primes by a possibly measure-zero choice of $h$.

The determinant-zero set has Haar measure zero at each $p$: almost surely a first column is nonzero and its $\mathbf Q_p$-span has additive measure zero for the independent second column. Countable intersection gives full $\mathbf Q_p$-rank simultaneously at every $p$. Moreover, at each such $p$ every fixed pair of independent order-$p^a$ points can be obtained, up to unit multiples, from single sources at sufficiently large depth by taking preimages under this matrix on the divisible groups and using prescription of the corresponding rows. The fixed fiber calculation for $[f_t(y)]y$ therefore applies at $t$ just as in (2). Injectivity of prime-to-$t$ specialization identifies its torsion coordinates.

Write $d_q$ for the exact source denominator read by the calibrated comparison, equivalently $[M_q(R_q^{(t)}):M_q]^{1/2}$ by the fixed fiber theorem. For $b\ge1$ take $b$ independent choices $h_1,\ldots,h_b$ at the same exterior $u$. Then
$$
 \Pr\!\left(\mathop{\rm lcm}_{1\le i\le b}\operatorname{ord}Y_q(h_i)
                         =d_q\ \text{for every source }q\right)
   =\prod_{p\in\mathcal P}(1-p^{-2b})(1-p^{1-2b}).                   \tag{4}
$$
At a successful $p$ the joint stacked $2b$-by-$2$ matrix must be injective modulo $p$. This condition preserves the minimum coordinate valuation of every row, and so is sufficient at every depth. If it fails, prescribe a primitive kernel row modulo $p$ at depth $s>v_p(c(p))$. The chosen source has $p^s\mid n_q$. At depth $v_p(n_q)$ its row is still primitive and agrees modulo $p$ up to a unit with that kernel row, by compatibility of the full generator rows. Every comparison then loses at least one power of $p$ relative to $d_q$. Full column rank of a uniform matrix over $\mathbf F_p$ has probability $(1-p^{-2b})(1-p^{1-2b})$. Independence and continuity of measure prove (4). For $b=1$ the product is positive exactly when $\sum_{p\in\mathcal P}1/p$ converges. For $b=2$ it is positive for every possible success set, and the two uncalibrated comparisons give exact orders outside finitely many $p$ almost surely by summability of the local failure probabilities.

## An exact density for the actual differing divisions

The factor $p^{-j}/(1-p^{-3})$ for a CM ordinary Heegner source, before shifting by its signed depth, already occurs in [the three-point density theorem](../notes/2026-12-09-joint-prime-divisor-densities-for-the-three-fixed-points-in-the-heegner-orbit-formula.md). We give the specialization for these self-CM sources of coefficient $225$, including inert study primes, and compare with the independently varying, uncalibrated exterior prolongation. Use relative natural densities among the inert source progression $q\equiv-1\bmod120$ outside the fixed exceptions. For $j\ge1$ and $v=v_p(c(p))$,
$$
 \begin{split}
 \Pr_q(p^j\mid d_q)&=\frac{p^{-j-v}}{1-p^{-3}},\\
 \mathbf E_h\!\left[\Pr_q(p^j\mid\operatorname{ord}Y_q(h))\right]
                &=p^{-j-v}\frac{1-p^{-2}}{(1-p^{-3})^2}.              \tag{5}
 \end{split}
$$
Take $p^{-\infty}=0$. For each of these two laws events for distinct primes in any finite list have joint density equal to the product, using the product expectation in the second case.

Here are the distribution details. For $k\ge1$ the probability of $p^k\mid q+1$ is $1/\varphi(p^k)$, independently across the chosen primes. Conditional on the joint torsion and old field data with $e=v_p(q+1)>0$ fixed, the two finite positive-line Kummer evaluations of $P_1,P_2$ and the companion evaluation of $Q_B=(-9,36)$ on $B:y^2=x^3+2025$ have independent uniform coordinates modulo $p^e$. For this assertion one may first fix the data in a common normal coefficient field through depth $e+1$ and with the old cubic isomorphism specified. The three residual translations there are full. Equivalently work first over the maximal abelian extension of a fixed field containing the CM and old twists: over that fixed field the transported companion point lies in a different cubic eigenspace from the two independent rational points, so the three are CM-independent. Restriction to the maximal abelian extension preserves this residual independence by the CM scalar on each line. Translation surjectivity, lift by Nakayama, and independence across primes follow by the same argument as for the two columns, or directly by the joint $A,B$ Kummer computation in the signed point formula. This gives the full independent translations already over the finite coefficient kernel under consideration. A rational Frobenius lift acts on the two original torsion modules modulo $p^e$ by involutions with two free eigenlines: its characteristic polynomial is $X^2+q$ on both inert reductions. Multiplying the lift by arbitrary translations changes the values on its square by $1+\operatorname{Fr}_q$, giving uniform values on the positive lines. Conditional counting therefore applies to each permissible torsion and old-field fiber. The local transports send the relevant lines to perfectly paired lines. Thus the two entries of the row are a uniform pair of scalars multiplied by the independent uniform companion scalar, up to units irrelevant to orders. These finite-level computations and Chebotarev yield the asserted independent local laws. The generator-dependent common unit in the signed rows does not affect any order.

Put $x=p^{-1}$. Let $A_0$ be the valuation of the companion scalar and $B_0$ the minimum valuation of the other two scalars, viewed before truncation. Their independent tails are $p^{-i}$ and $p^{-2i}$. For a positive order event truncated valuations may be replaced by these geometric variables: it requires $e\ge j+v+A_0+B_0$, so no truncation at $e$ can create the event. Integrating the divisibility law for $q+1$ gives
$$
 \Pr_q(p^j\mid d_q)=\frac{p^{-j-v}}{1-x}
                 \frac{1-x}{1-x^2}\frac{1-x^2}{1-x^3}.
$$
For the second law condition on the primitive input row after removing $p^{B_0}$. A Haar-uniform $2$-by-$2$ matrix takes that primitive vector to a uniform vector of $\mathbf Z_p^2$ by surjectivity of evaluation, independently of the input. Its minimum valuation has the same distribution as $B_0$, giving the extra factor $(1-x^2)/(1-x^3)$. The formulas are obtained first with finite cutoffs in $e$; the discarded upper densities are bounded by $\sum_p1/\varphi(p^k)$ over the finite selection at a common cutoff $k$. This proves (5), including the claimed averaging and joint limits.

The comparisons (1) recover the full original prime support on a probability-one set without configuring the exterior maps from any values of the original derivative. Establishing that this support is infinite still requires a lower bound for the normalized set of actual points.
