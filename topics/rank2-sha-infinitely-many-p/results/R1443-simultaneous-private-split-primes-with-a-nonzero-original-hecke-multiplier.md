# R1443 — 非零原Hecke因子的同时外层素除子

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-simultaneous-prime-values-with-a-nonzero-hecke-multiplier-in-the-principal-hamilton-product.md)。以下保留全部证明正文。

# Simultaneous prime values with a nonzero Hecke multiplier in the principal Hamilton product

Fix the original Hamilton form, the character $\Omega$ for $E_{225},E_{400}$, and the integer coordinate $w$ of the preceding [private-prime proof](../notes/2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md). We use its normalized half product $V_N=\prod_{\mathcal P(N)}(x/y)^{w(x+by)}$, with all 24 generators per primitive right ideal. Let $a_q$ be the Hecke eigenvalue of $E_{300}$ at the good prime $q$. There exist fixed integers $D_*\ne0$ and $C=4^a$ such that the following holds.

Choose a nonempty finite set of sufficiently large inert study primes, positive integers $m_p$, and any integer $L\ge1$. Write $P=\prod p^{m_p}$. There are infinitely many $N=P^2q$ for which $q$ is a good split prime and $a_q$ is a unit at every study prime. Simultaneously, there are $2L$ further, pairwise distinct split rational primes $r_j,\ell_j$, all distinct from $q$, with
$$
 \ell_j=3P^2q-2Cr_j,\qquad \frac32N<\ell_j<3N,\qquad
         v_{\mathfrak l_j}V_N=18D_*                                  \tag{1}
$$
for specified $\mathfrak l_j=(\lambda_j)$ over $\ell_j$. For each study prime the multiplier in the original full-depth formula is the nonzero integer
$$
 c(N/p^{2m_p})=a_q
     \prod_{p'\ne p}(-1)^{m_{p'}}(p'+1)(p')^{m_{p'}-1}.             \tag{2}
$$
Thus for one study prime alone the multiplier is a unit at that prime. For a list the factors $p'+1$ can give further divisibility. For every prescribed integer $T\ge1$ one may in addition prescribe each $\log_p(\lambda_j/\bar\lambda_j)$ modulo $p^T\mathcal O_{K,p}$ arbitrarily in the trace-zero subgroup of $p\mathcal O_{K,p}$. The prescribed choices can be different for every $(p,j)$. Unit ambiguities in $\lambda_j$ have zero logarithm.

In particular the split denominator $D(V_N)$ exceeds every fixed power of $N$ along a sequence of samples with the active multiplier in (2), even for each fixed choice of study primes and depths. This leaves open the behavior on $N=p^{2m}$, and any possible cancellation in the complete physical logarithm.

## The old tuples and the even component

Keep the compact group and sector of the private-prime proof, in coordinates $X=\delta x,\ Y=\delta y$ with $3N=NX+2NY$ and the single lattice relation $Y\equiv\epsilon X\bmod\delta$. There is one old tuple at which
$$
                   w(X,Y)+w(X,\bar Y)=D_*\ne0.
$$
Here $X$ is a unit at $2,3,5$, $Y$ a unit at $3,5$, and $a=v_2(Y)$ is finite. These conditions and the displayed sum are preserved by a fixed finite choice of old congruences. Write $Y'=Y/2^a$, a unit at each old place, and $C=4^a$. We will use one copy of the $X,Y'$ ray classes for each of the $L$ independent linear forms. Their allowed study components can differ.

An extra condition is needed at $3$ to give the auxiliary multiplier nonzero eigenvalue. The norm-genus identity for the original vector is $\epsilon_K(\operatorname{nrd}(-))f=f$. Indeed multiplication by this character preserves its CM system and old toric lines, hence is scalar by multiplicity one. A nonzero even-depth value at an inert good prime fixes the scalar to $+1$. Such a value follows from the original even-conductor primitive nonvanishing, with trivial outside component, as proved in [the actual Hamilton comparison](../notes/2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md). For our old compact tuple the norm at $2,5$ is a unit and those components of $\epsilon_K$ are unramified. At $3$ its restriction to rational units is the quadratic character modulo $3$. Since either the initial tuple or the tuple with $\bar Y$ has nonzero weight, and their reduced norms coincide, the old norm $n_3=(NX_3+2CNY'_3)/3$ is a unit congruent to $1$ modulo $3$.

At each old place $s$ choose $Z_s\in\mathcal O_{K,s}^{\times}$ such that
$$
              NZ_s=(NX_s+2CNY'_s)/(3P^2).
                                                                     \tag{3}
$$
The right side is a unit since $P$ is prime to the old level. At $2,5$ the unramified norm is surjective on units. At $3$ it is a unit congruent to $1$ modulo $3$, hence the square of a rational $3$-adic unit. This proves (3) without prescribing an unsupported ray at the ramified place. Fix the old ray of $Z$ deeply enough for the finite part of the CM character of $E_{300}$ to be constant there. More explicitly with the algebraic Hecke character, for principal prime ideals $(z)$ away from the conductor one has $\varphi_{300}((z))=\varepsilon_{300}(z)z$ with a fixed finite character on the old residue classes (or use the conjugate convention, which gives the same rational trace). Write $u=\varepsilon_{300}(Z_{\mathrm{old}})\in\mu_6$.

For each $p\mid P$ choose a unit $Z_p$ such that $\operatorname{Tr}_{K_p/\mathbf Q_p}(uZ_p)$ is a unit. One can take $Z_p=u^{-1}$. For each $j$ choose any unit $Y'_{j,p}$ and then choose $X_{j,p}$ with
$$
               NX_{j,p}=3P^2 NZ_p-2CNY'_{j,p}.                      \tag{4}
$$
This target is a unit in the unramified quadratic extension's norm group. After any initial solution one can multiply it by a norm-one principal unit $b$. This changes $\log_p(X_{j,p}/\bar X_{j,p})$ by $2\log_p b$. The logarithm identifies the norm-one principal units with the trace-zero part of $p\mathcal O_{K,p}$ at these odd primes. This gives exactly the claimed angular prescriptions, independently without changing (4).

## The rational prime constellations

For the $2L+1$ variables of prime type, namely $q$, the $r_j$, and the $\ell_j$, take the $K$-ray fields of symmetric integral moduli supported at $2,3,5$ and the study primes, deep enough that a prime generator in the designated ray has all the properties just imposed. We choose their ideal classes for the local unit targets $Z$, $Y'_j$, and $X_j$, respectively. For clarity a unit residue prescription modulo a fixed ideal is realized first by a global integral element prime to that modulus; its principal ideal defines the class. The chosen finite moduli are stable under rational conjugation, so each ray field is Galois over $\mathbf Q$. The relevant rational Frobenius condition is the conjugacy class of the ray Artin element inside this full Galois group. It lies above the identity on $K$. A rational prime with this condition splits in $K$, and one of its two prime ideals has exactly the designated ray class. Since $h_K=1$, that ideal then has a generator satisfying the original residue prescription. We choose this prime ideal and such a generator. We do not identify a nonabelian rational Frobenius conjugacy class with an arithmetic progression.

Apply Frei and Tinkova, *Linear constellations in primes with arithmetic restrictions*, Corollary 1.6, to the $L+1$ variables $Q,R_1,\ldots,R_L$ and the $2L+1$ rational linear forms
$$
                 Q,\quad R_j,\quad 3P^2Q-2CR_j \quad(1\le j\le L).
                                                                     \tag{5}
$$
Each pair of their linear parts is independent. Use an open convex cone with $Q>0$ and each ratio $R_j/Q$ in a small positive interval below $3P^2/(4C)$. The intervals may be mutually disjoint, bounded away from zero, and taken sufficiently short that all $2L+1$ forms are pairwise unequal there. Indeed the excluded equalities give only finitely many proper hyperplanes in this nonempty open region. Thus all forms are positive and comparable to $Q$ on the cone, and the strict upper bound on the ratios gives the inequalities in (1). The theorem is unconditional for Chebotarev conditions. Its auxiliary hypotheses involving primitive roots in a separate theorem are not involved. [Corollary 1.6 and section 10.3](https://arxiv.org/pdf/2408.17441).

Here are the two finite-place checks. First the product of the forms has no fixed prime divisor. At $2,3$ and each $p\mid P$, take $Q=R_j=1$ modulo that prime. At $2$ the last forms are odd and at $3$ or $p\mid P$ they reduce to $-2C$, a unit there. For every other prime $v\ge5$, choose $Q=1$ and each $R_j$ nonzero avoiding the single value making its last form zero. The $R_j$ are allowed to coincide in a residue field.

Second, once the full ray fields and their conjugacy classes are fixed, take a positive $d$ divisible by the conductors of all their maximal abelian subextensions over $\mathbf Q$ and by all the prescribed rational moduli. Its prime factors may be taken among the old and study primes. Corollary 1.6(4) needs one common residue tuple for (5) inducing the right action on each of these maximal abelian subextensions. At each $s\mid d$ set
$$
             Q_s=NZ_s,\quad R_{j,s}=NY'_{j,s},
             \quad 3P^2 Q_s-2C R_{j,s}=NX_{j,s}.                    \tag{6}
$$
At the old places all copies use (3); at the study places these are the actual choices (4). The equality is exact locally, so it retains every digit required by $d$, including at $3$. These values are units. For each slot separately, increase the original $K$-ray modulus to include $d\mathcal O_K$ and take a degree-one prime ideal generated by an element in these same local residue classes up to this greater precision. Such a prime exists by the ray class theorem. Its rational norm has precisely the residue in (6) and its rational Frobenius belongs to the originally designated class in the original field. Since the cyclotomic action $\zeta_d\mapsto\zeta_d^{\,\mathrm{Norm}}$ restricts to its action on the original maximal abelian subextension, the claimed rational residue is compatible. This one-variable witness does not change which fields are being used in Corollary 1.6 and does not require their nonabelian characters to be cyclotomic. The Chinese remainder theorem joins the local $Q_s,R_{j,s}$; (6) proves compatibility simultaneously for all of (5).

Corollary 1.6 now gives infinitely many tuples of pairwise distinct rational primes in the cone, with the desired Frobenius classes. Their $Q=q$ values are unbounded since the cone bounds all $R_j$ in terms of $Q$. Discard the finitely many small or ramified values. For $r_j$ and $\ell_j$ take the selected generators $\rho_j,\lambda_j$. At each index the two available groups of elements of norm $C r_j$ are precisely the unit multiples of $2^a\rho_j$ and $2^a\bar\rho_j$. The $\mathfrak l_j$-divisible coordinate groups at norm $N=P^2q$ are thus the same two groups of size $18$ as in the private-prime proof, with old sum $D_*$. The inequality $\ell_j>3N/2$ removes any other multiple of this prime norm, including in the second coordinate. The generators counted are primitive at all primes dividing $N$. This proves (1). The prime over $q$ has a generator $z$ with the chosen residue, so
$$
                     a_q=\operatorname{Tr}_{K/\mathbf Q}(u z)
$$
is a unit at each $p\mid P$. All the inert factors in the complementary scalar are the explicit nonzero even-sphere eigenvalues, proving (2). Since the primes in (1) are distinct, the exact split denominator satisfies
$$
               D(V_N)\ \ge\ \prod_{j=1}^L \ell_j^{18|D_*|}
                      > (3N/2)^{18|D_*|L}.
                                                                     \tag{7}
$$
For any specified exponent one first chooses $L$ large enough and then applies the theorem. No uniformity in the number of forms or the field discriminants is needed. In particular the conclusion is about a sequence of active mixed samples; it is not an estimate from below on every sample.

## The residual physical sum

In the factorization of $V_N$ write
$$
            V_N = V_N^{\rm rem}
                    \prod_{j=1}^{L}(\lambda_j/\bar\lambda_j)^{18D_*}.
$$
The remaining factor belongs to $K^1$ and is a unit at the primes above each of these $L$ split primes. At every study prime the true full-depth formula gives
$$
 \delta\log_p V_N^{\rm rem}\equiv
     -12(-p)^{m_p}c(N/p^{2m_p}) A_p
     -18D_*\delta\sum_j\log_p(\lambda_j/\bar\lambda_j)
           \pmod {p^{2m_p}\mathcal O_{K,p}} .                         \tag{8}
$$
Thus even arbitrary angular data on finitely many large private primes leave a complementary sum in the same completion. For example at one study prime, taking $T=2m_p$ and specifying a sum with valuation one forces the residual factor to have nonzero logarithm of valuation one for $m_p\ge2$ and $p\nmid18D_*$, using the integrality of $A_p$. This is a constraint on where the compensating terms occur. The congruence still permits $A_p=0$, however large $L$ is.
