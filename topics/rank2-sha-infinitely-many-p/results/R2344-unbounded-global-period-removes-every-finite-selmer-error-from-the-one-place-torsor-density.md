# R2344 — Unbounded global period removes every finite Selmer error from the one-place torsor density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md)。以下保留全部证明正文。

# Unbounded global period removes every finite Selmer error from the one-place torsor density

Use the fixed rank-two curve $E=389\mathrm a1$ or a fixed CM rank-two candidate with root number $+1$. Take a sufficiently large odd prime $p$ as in [R2340](../notes/2026-12-12-the-exact-density-of-one-place-genus-one-torsors-gives-a-sharp-finite-level-test-for-usual-primary-finiteness.md). In particular on $E[p^e]$ the image contains a central scalar nontrivial modulo $p$ and its algebra is the whole matrix algebra. The density computations themselves hold for any fixed $E/\mathbf Q$ with these assumptions and use neither its sign nor its rank. Write $k=\mathbf Q$, $n=p^e$, $R=\mathbf Z/n$, and let $M_e$ be the field of $E[n]$ and the $n$-divisions of a rational Mordell–Weil basis. Write $s$ for the corank of the usual $\Sha(E/k)[p^\infty]$.

For a good $\ell\ne p$ and $c\in\mathbf Z_{\ge0}\cup\{\infty\}$, we ask for a genus-one torsor for $E$ with local period exactly $p^e$ at $\ell$, locally soluble everywhere else, and global period dividing $p^{e+c}$ if $c<\infty$. At $c=\infty$ the global period is unrestricted. In particular no value of a global multiple in $\Sha$ is prescribed. Relative to the primes completely split in $M_e$, define $D_{e,c}$ as the natural density of these primes. Then R2340's cyclic-pair formula holds with its group replaced by
$$
 A_{e,c}=p^c\Sha[p^{e+c}]\quad(c<\infty),\qquad
 A_{e,\infty}=\Sha[p^\infty]_{\mathrm{div}}[p^e]\simeq R^s.          \tag{1}
$$
For two independent realizable local directions in the full two-dimensional local group the relative density is $|A_{e,c}|^{-2}$. Every torsor used may be taken of $p$-power global period and of index equal to that period.

Consequently **one fixed local thickness $p$ suffices**, regardless of the size of the finite nondivisible part. For $e=1$,
$$
                  D_{1,\infty}=(p+1)p^{-s}-p^{1-2s}.                 \tag{2}
$$
If $s=0$, every marked split good prime outside the fixed exclusions permits every local direction, even with a common bound on the global period. If $s\ge2$, the proportion allowing any primitive local direction is at most $p^{-1}+p^{-2}-p^{-3}$. For the specified positive-sign rank-two curves, $p$-parity rules out $s=1$, so strict inequality above this threshold, with **no global-period restriction**, is equivalent to finiteness of the original $p$-primary group. The same $p^2$ auxiliary-field criterion as in R2340 applies at this single local thickness. There is an even smaller threshold on the strata where only one full local direction exists, computed below.

## Localization with a mismatch between the global and local exponents

Let $S_j$ be the ordinary $p^j$-Selmer group. Let
$$
                    S_{e,c}=\operatorname{im}(S_{e+c}\to S_e)
$$
for finite $c$, where the map on the coefficients is multiplication by $p^c:E[p^{e+c}]\to E[p^e]$. In the exact Kummer sequences the Mordell–Weil quotients map surjectively by reduction, and the images in $\Sha$ map by multiplication by $p^c$. Therefore $S_{e,c}$ is exactly the inverse image of $A_{e,c}$ in $S_e$. This is a subgroup statement without a chosen splitting of the Selmer extension. Write the usual primary group as a divisible group plus a finite group $C$. For any $c$ at least the $p$-logarithm of $\exp C$, the image in (1) is precisely the order-$p^e$ part of the divisible subgroup. The resulting stabilized $S_{e,\infty}$ is a free $R$-module of rank $\operatorname{rk} E(k)+s$: its Mordell–Weil subgroup is free and its quotient is $R^s$.

Given $q_\ell\in H^1(k_\ell,E)[p^e]$, the existence of a global torsor of exponent dividing $p^{e+c}$, supported at $\ell$ with value $q_\ell$, is exactly
$$
            \langle \operatorname{loc}_\ell S_{e,c},q_\ell\rangle=0. \tag{3}
$$
Indeed apply the ordinary finite-module Poitou–Tate sequence at the **global** level $p^{e+c}$, with the Kummer condition relaxed at $\ell$, as in R2340. Orthogonality to its dual is precisely (3): the local Tate pairing of $q_\ell$, killed by $p^e$, with a local point modulo $p^{e+c}$ depends only on that point modulo $p^e$. Conversely a globally realized torsor killed by $p^{e+c}$ has a finite-module lift meeting all the Kummer conditions away from $\ell$. At $c=\infty$ any globally realized torsor may first be replaced by its $p$-primary component without changing the prescribed localizations. The $S_{e,c}$ stabilize, so (3) remains both necessary and sufficient with the stabilized group. Global period equal to index follows from the theta obstruction at the object's own global period: local solubility away from $\ell$ leaves at most one nonzero rational Brauer invariant, hence none.

Over the full linear field the simultaneous evaluation on $S_{e,c}$ is $\operatorname{Hom}_R(S_{e,c},E[n])$, including at finite $c$ and for mixed invariants. This follows directly by R2340's matrix-unit and perfect-pairing proof, applied to the subgroup $S_{e,c}$. After imposing the marked splitting condition, the resulting group is $\operatorname{Hom}_R(A_{e,c},E[n])$. Its two rows are independent uniform elements of $A_{e,c}^\vee$ under conditional Chebotarev. The proof of R2340 applies verbatim to (3), giving
$$
 D_{e,c}
  =\frac{1+(1+p^{-1})\sum_{j=1}^e p^j
             \big(|A_{e,c}[p^j]|-|A_{e,c}[p^{j-1}]|\big)}
          {|A_{e,c}|^2}.                                              \tag{4}
$$
It also gives the claimed two-direction density. At $c=\infty$ the formula at $e=1$ counts cyclic subgroups in $\mathbf F_p^s$ and gives (2), including $s=0$.

In the latter case (3) at the stabilized level has only the Mordell–Weil conditions left, which vanish at **every** marked split good prime. One may use global period at most $p^{e+c}$ for one $c$ depending only on the finite primary group. When $s\ge2$, any auxiliary field $L/M_1$ for which all good rational marked split primes with a degree-one prime in $L$ satisfy this unrestricted single-place property must have $[L:M_1]\ge p^2$. The part of the translation group projecting onto two independent divisible slots is the full $M_2(\mathbf F_p)$, and the image of $G_L$ consists of singular matrices by (3), hence has dimension at most two. This gives the assertion even when $L$ is nonnormal. For these curves, producing such fields of degree $<p^2$ for infinitely many $p$ would therefore suffice without bounding any of the global periods.

## Frobenius with one or two fixed directions

Consider now any conjugacy class of $\sigma$ in the image on $V=E[p^e]$. Among good rational primes with this Frobenius conjugacy class, impose only that the Mordell–Weil generators are locally $n$-divisible, without requiring full linear or marked splitting. If the class is fixed using an orientation in a subgroup, the same computation applies to corresponding prime ideals provided the translation kernel over the full linear field is as above. Set
$$
                       C_\sigma=V/(\sigma-1)V.
$$
This is the unramified cohomology group at such a prime by Frobenius evaluation, and its character group is the singular Weil–Châtelet quotient. We use unrestricted global period for the formulas that follow.

Since $S_{e,\infty}$ is free, choose its basis extending the Mordell–Weil basis. Choose global cocycle representatives on the basis; they define the affine representation with translations $\operatorname{Hom}(S_{e,\infty},V)$. It has the entire translation group above the identity of the linear field, by the preceding argument, so every linear Frobenius coset is a complete affine-space coset. Evaluation on each basis element modulo $(\sigma-1)V$ is uniform in $C_\sigma$, independently for the different basis elements. The choice of lift or coboundary changes none of this distribution. The event that all marked evaluations vanish has positive conditional probability; conditioning on it leaves the evaluations of the other $s$ generators independent and uniform in $C_\sigma$. Counts involving existence of a local direction are conjugacy-invariant, so give actual relative prime densities.

If $C_\sigma$ has no element of order $n$, no full-period local direction exists. Otherwise write $C_\sigma\simeq R\oplus\mathbf Z/p^a$, $0\le a\le e$. If $a=e$ use (4) with $A_{e,\infty}=R^s$. If $a<e$, the conditional density of a primitive one-place torsor is exactly
$$
     p^{-es}\,
       \frac{1+\sum_{j=1}^a p^j\big(p^{sj}-p^{s(j-1)}\big)}{p^{sa}}. \tag{5}
$$
Indeed a character of $C_\sigma$ of exact order $p^e$ has a unit coefficient on the long factor. After multiplication by a unit it is the first coordinate plus one of the $p^a$ homomorphisms from the short factor into the long cyclic group. Condition on the short coordinates of the $s$ independent samples, a vector $v\in(\mathbf Z/p^a)^s$. The number of long-coordinate vectors permitting orthogonality to some primitive character is exactly $\operatorname{ord}(v)$, since the images obtained as the homomorphism varies form a cyclic group of that order. The long-coordinate space has size $p^{es}$. Averaging and counting short vectors by their exact orders gives (5).

In particular $a=0$ gives the especially simple prediction
$$
  \Pr(\text{a torsor with one primitive exceptional place}
           \mid \sigma,\ \text{local marked divisibility})=p^{-es}.   \tag{6}
$$
Here the whole local group is cyclic, so realizing one generator realizes all its multiples. If a particular primitive character has been specified equivariantly using the linear Frobenius data rather than the Selmer evaluations, its realization probability is $p^{-es}$ on **every** one of these strata: each of the $s$ independent uniform evaluations has probability $1/n$ of lying in its kernel. For positive-sign rank-two curves a lower bound strictly above $p^{-2}$ in (6) at $e=1$ suffices for primary finiteness at that $p$. The group-theoretic hypotheses hold for the fixed CM candidates as explained in R2340.

All probability statements here refer to relative densities of actual primes at each fixed level. Existence with arbitrarily large global period is part of the event, and is not a given root or a prescribed Cassels pairing. The strict lower bound for infinitely many $p$ remains to be established.
