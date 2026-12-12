# R2733 — The full prime conductor rank bound and an untrimmed integral tensor at every good prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-prime-conductor-rank-bound-and-an-untrimmed-integral-tensor-at-every-good-prime.md)。以下保留全部证明正文。

# The full prime conductor rank bound and an untrimmed integral tensor at every good prime

Let $E/\mathbf Q$ be non-CM and $p$ any sufficiently large good prime such that $p\nmid\#E(\mathbf F_p)$. Allow supersingular $p$. Write
$$
       c=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}
                          (E/\mathbf Q).
$$
For **every** good prime $q\equiv1\bmod p$ let $\Theta_q$ be the real-period Mazur–Tate element of conductor $q$ and $I$ the augmentation ideal over $\mathbf Z_p$. Then
$$
                              \Theta_q\in I^c .                    \tag{1}
$$
There is no condition on $E(\mathbf F_q)[p]$ and no cutoff of the exponent at $p$. One can use the full cyclotomic group, its even quotient or its $p$-group quotient. Compare [Ota, Theorem 5.17](https://arxiv.org/pdf/1509.00682) for the cyclic local condition and the exponent $\min(p,c)$, including squarefree levels in that theorem. Here we consider a single conductor prime. **Prior result.** The stronger general order theorem in [Bullach–Honnor, (1.2), (1.4)(a)](https://dominikbullach.github.io/MazurTate.pdf) also implies (1), including at anomalous good primes for the real quotient. The argument below is an independent proof via the local two-parameter calculation of R2729. The last section uses a fixed curve and one complete integer tensor with no conductor-dependent exclusions.

## Global divisibility in all three local cases

Take the $p$-Sylow quotient $G$ of $(\mathbf Z/q)^\times$ and $R=\mathbf Z_p[G]$. Let $A=R/(N_G)$ with $N_G=\sum_{g\in G}g$. Take the compact global complex allowing ramification at $p,q$, the fixed bad primes and infinity, full at $p,q$, with inverse regular twist of $T_pE$. Write $D:R^{d+1}\to R^d$ for its differential in free bases. We use the real-period Kato Euler system at the corresponding abelian field, denoting its class by $z$. For the integral system, norm relations and primitive character formula see [Ota, Theorem 5.9](https://arxiv.org/pdf/1509.00682) and [Kim, §2.3.1](https://arxiv.org/pdf/2203.12159). We exclude the fixed primes of bad image, component numbers, period normalizations, denominators of modular symbols and residual invariants at the old bad primes. Nonanomaly at $p$ gives $E(\mathbf Q_p)[p]=0$. For the new silent factors of the moving arguments, Euler norm factors reduce to units, since their mod-$p$ values are $2-a_r$ up to unit. One may corestrict from the full cyclotomic fields to the indicated $p$-quotients. The composition with further projection is just corestriction, preserving the norm relations. At a primitive character of the quotient the conjugate sum is exactly the full sum after inflation.

We claim
$$
                       z=u V(D)\qquad\text{over }A                 \tag{2}
$$
for an integral $u$, where $V(D)$ is the signed cofactor column. At full residual splitting this is [R2729](../notes/2026-12-12-a-nonisotropic-local-line-and-integral-global-cofactors-at-a-completely-split-residual-conductor.md). At residual acyclicity use the integral-divisibility part of [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md). That argument only needs the full division image, acyclicity of the old bad complexes, absence of residual local invariants at $p$, and the norm relations. In particular neither its final unit test nor its ordinary Kolyvagin-system input is needed.

We give the remaining case, where $g=\operatorname{Fr}_q$ on $V=E[p]$ is a nonidentity unipotent. We use the moving diagrams and notation $L,U,W$ of R2729. Thus $U$ is strict at $p$ and full at $q$, and $W$ is full at $p$ and strict at $q$, as subspaces of the global relaxed group $L$. Now $\dim V^{g=1}=1$. If the old relaxed space has dimension $m+1$ and localization at $q$ of rank $b$, then
$$
                   \dim W=m+1-b=\dim U .
$$
Indeed the old unramified local line has dimension one, and relaxing its dual adds $1-b$ dimensions to the old strict-at-$p$ space of dimension $m$. For the complex strict at $q$ and relaxed at $p$, the first residual cohomology is an extension of $W$ by $H^0(\mathbf Q_q,V)$ and the second is dual to $U$.

Take an auxiliary direction split at $p,q$ and the bad places pairing $W$ perfectly with $U$ in the first differential of this strict complex. Such a direction exists by the cochain prescription of R2729: use an identity block on $W\cap U$, then pair the complementary bases by an identity matrix. All test cups are locally trivial because of opposite strict conditions. The local degree-zero column has zero first differential by splitness. Include also the old rectangular spanning family and the extra direction with nonzero Frobenius parameter at $q$, as in R2729. Form the same limit over $A[[Y_i]]$. Modulo the fixed augmentation and $p$, let $F$ be the parameter for moving Frobenius at $q$. The old singular quotient has differential up to units $g(1+F)^{-1}-1$ on the inertia degree-one term, since $q=1$ in the residue field. Its determinant is a unit times $F^2$. Thus outside $F=0$ the old coprime-minor argument applies. On $F=0$ the strict complex is surjective in terminal degree at the generic point: its square minor on $W$ already has a nonzero initial form on the chosen split axis. This includes the empty minor.

At a horizontal height-one prime on any nontrivial character component, the full and strict localizations of the global complex at $q$ are quasi-isomorphic, by inversion of the nonzero tame inertia difference. A common horizontal divisor of the full maximal minors must therefore divide the strict minors as well. Its reduction modulo the character uniformizer is a nonzero nonunit, all of whose irreducible factors must equal $F$ up to associates by the old comparison. This contradicts the strict minor on $F=0$. The vertical prime is excluded by old generic surjectivity. The complete-intersection denominator argument of R2729 now proves (2) in this case too.

## The rank and the norm kernel

Append the singular localization row at $p$ over $R$ and call the resulting determinant $\Delta$. This row is free of rank one in the target, exactly as in R2721: unramified completions of $p$-power degree at $p$ have reduction of order prime to $p$, and the formal logarithm and local duality give the singular lattice $p^{-1}\mathcal O_{F,p}$. This argument also applies at the supersingular primes under consideration. At augmentation the kernel contains the compact usual Selmer group over $\mathbf Q$ of rank $c$. Indeed only the finite condition at $p$ was appended and the group is allowed additional ramification at $q$. By a constant integral change of bases the augmented square matrix has at least $c$ zero columns, since its kernel is saturated. Consequently
$$
                              \Delta\in I_R^c.                     \tag{3}
$$
This statement is over $R$ itself, with $I_R$ its augmentation ideal.

Every nonidentity character of $G$ has conductor $q$. The primitive calculation of R2721 with normal basis generator $\operatorname{Tr}_{\mathbf Q(\mu_q)/F}\zeta_q$ gives
$$
       \Theta_q=\frac{q}{p-a_p\sigma_p^{-1}+\sigma_p^{-2}}\,
                        \operatorname{loc}_{/f}(z)\qquad\text{in }A,
$$
where the singular coordinate uses $p\exp^*$, and $F$ here denotes the field of $G$. This equality uses the primitive formula only: the factors from the two Gauss sums multiply to $q$, and $A$ is torsion-free and embeds in the product of its nonidentity character fields. The denominator is a unit. Inversion of the group convention preserves the assertion. By (2) and (3) we obtain $\Theta_q\in I_R^c+(N_G)$.

If $c>0$, the augmentation of $\Theta_q$ is zero. For instance the same cofactor divisibility over the **old** ring $\mathbf Z_p$ without the $q$ direction follows from the rectangular argument of R2721. Its appended determinant is zero by rank, so the localization of the base Kato class is zero. The conductor-one reciprocity law gives $L(E,1)=0$ and Hecke distribution gives the claimed augmentation. Alternatively this vanishing is the rank-zero implication of the Gross–Zagier–Kolyvagin theorem. Now $(N_G)=\mathbf Z_pN_G$ intersects $I_R$ trivially, which proves (1) over $R$. For $c=0$ there is nothing to show. On adjoining the prime-to-$p$ factor of the cyclotomic group the complement of its trivial idempotent lies in every positive augmentation power. This proves the full assertion.

## A single curve, without discarded primary factors depending on the conductor

Take
$$
                       E_*: y^2=x^3+5x^2-12x.
$$
Its non-CM property and rank two follow from the [explicit two-isogeny descent](../notes/2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md). Its rational two-torsion makes every sufficiently large good prime nonanomalous: the reduction order is even and strictly between zero and $2p$. Choose one fixed integer $D$ clearing the real modular-symbol denominators. For every good odd $q$ form
$$
 C_q=\mathbf F_q^\times/\{\pm1\},\qquad
     T_q=\sum_{a=1}^{q-1} D[a/q]^+_{E_*}\,(a\otimes a)\in C_q^{\otimes 2}.
$$
There exists a fixed finite set $S_0$ such that for every such $q$ and every $p\notin S_0$,
$$
       p\mid\operatorname{ord} T_q
                  \quad\Longrightarrow\quad
                   |\Sha(E_*/\mathbf Q)[p^\infty]|<\infty .         \tag{4}
$$
In fact $p$ on the left divides $q-1$. Put $m=p^{v_p(q-1)}$. If the whole usual primary were infinite then $c\ge3$ by Kummer and cofiniteness. In the ring $(\mathbf Z/m)[X]/X^3$ send a generator of the cyclic $p$-quotient to $1+X$. The map is defined since $m$ is odd. By (1) the entire element vanishes there. The linear coefficient plus twice the quadratic coefficient is the index-square sum, which after multiplication by $D$ is exactly the index tensor of $T_q$ on its full $p$-part. This contradicts the left side. In particular no factor of $\#E_*(\mathbf F_q)$ has been removed, even when $E_*[p]$ is completely split at $q$.

Suppose there are only finitely many successful study primes for $E_*$. Adjoin them and $2,3$ to $S_0$ to get $S$. Then **every** $\operatorname{ord} T_q$ is supported on $S$. Thus for
$$
             M=4\prod_{\ell\in S,\ \ell>2}\ell
$$
one has $T_q=0$ at every good prime $q\equiv-1\bmod M$, since $|C_q|=(q-1)/2$ is then coprime to $M$. More generally the orders are tight in every fixed reduced progression, by bounding the finitely many $v_\ell(q-1)$ via the prime number theorem for fixed progressions, then taking a union bound. On all good primes one also has
$$
        \sum_{q\le X}\log\operatorname{ord}T_q=O_S(X/\log X).
$$
Indeed for $\ell^j\le\sqrt X$ use Brun–Titchmarsh on $q\equiv1\bmod\ell^j$ and sum the convergent geometric bound for $1/\varphi(\ell^j)$. The remaining $O_S(\log X)$ prime powers each contribute at most $O_S(\sqrt X+1)$ by counting integers. The same estimate holds on a progression by positivity.

Consequently it would suffice to find a nonzero **unmodified** tensor on $q\equiv-1\bmod M$ for every positive multiple $M$ of four, or to prove unbounded mean log order. The universal rank bound removes the local cyclicity and reduction-group conditions from this problem. It does not yet prove either lower bound on the actual symbols.
