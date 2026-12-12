# R2532 — Global lifting of locally admissible anti-invariant Brauer classes with one invisible inert compensating prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-global-lifting-of-locally-admissible-anti-invariant-brauer-classes-with-one-invisible-inert-compensating-prime.md)。以下保留全部证明正文。

# Global lifting of locally admissible anti-invariant Brauer classes with one invisible inert compensating prime

Fix either original Gaussian curve $E=G_{137}$ or $G_{219}$, a nontorsion $P\in E(\mathbf Q)$, and $K=\mathbf Q(i)$. The anti-invariant point $[i]P$ defines the extension $G_P$ of $E$ by the norm-one torus $T$ of $K/\mathbf Q$. Write
$$
          \partial_P:H^1(\mathbf Q,E)\longrightarrow H^2(\mathbf Q,T)
               =\ker\big(\operatorname{Br}(K)\longrightarrow\operatorname{Br}(\mathbf Q)\big)
$$
for its boundary. At a split place its two Brauer invariants are the opposite evaluations of the original local torsor at $[i]P$, as proved in [R2520](../notes/2026-12-12-one-fixed-rational-point-and-positive-single-place-torsor-certificates-for-the-third-moment-at-every-prime.md).

Let $p$ be any sufficiently large study prime, $n=p^e$, and let $\beta$ be a $p$-primary class in this norm kernel. Suppose that at each rational place in its finite support its local boundary value can be realized by a local $E$-torsor killed by $n$. **Then $\beta$ is the boundary of an actual rational torsor killed by $n$ that has a point everywhere outside the original support and just one extra good rational prime $s$ inert in $K$.** The added prime can avoid any fixed finite list. One can prescribe the entire chosen local Weil–Châtelet values at the original places, and can require exact local order $n$ at $s$, hence also exact global period $n$. At $s$ the Brauer boundary automatically vanishes. The extra place concerns the torsor itself.

It follows that for these $p$ the global boundary image with unrestricted torsor support is exactly the set of locally admissible norm-kernel classes. Indeed any global lift is locally admissible. Conversely, take a common $p$-power annihilating chosen local lifts at the finitely many nonzero places and use the theorem. At a nonsplit place the local norm kernel in the Brauer groups is zero: the corestriction preserves local Hasse invariants. All nonzero components therefore occur at split rational places. The same construction handles prescribed finite sets of study primes with one common compensating prime, not one new prime for each primary component.

## Realizing the finite Poitou–Tate obstruction at a single new place

The underlying lifting statement applies to any prescribed finite set $U$ of rational places with local values $y_v\in H^1(\mathbf Q_v,E)[n]$, whether or not a Brauer class is specified. Put $S=\operatorname{Sel}_{n}(E/\mathbf Q)$, $R=\mathbf Z/n$, and use $R$ also to label the order-$n$ subgroup of $\mathbf Q/\mathbf Z$ via $1\mapsto1/n$. The sum of the local Tate pairings with the evaluations of $S$ defines an $R$-linear function
$$
                   f:S\longrightarrow R,\qquad
                   z\longmapsto \sum_{v\in U}\langle y_v,z_v\rangle_v .
$$
At level $n$, finite Poitou–Tate with local Kummer conditions at every other place gives the following exact criterion. Specified additional local values are realized together with the $y_v$ by a global class in $H^1(\mathbf Q,E)[n]$ trivial elsewhere if and only if their pairing functions on $S$ sum to $-f$. A finite-module global lift maps to the claimed torsor; conversely a global $n$-torsion torsor admits a finite-module lift with the requisite local Kummer classes at the trivial places. See the finite-level argument of [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md).

Choose the linear Frobenius class of complex conjugation on $E[n]$, in a joint field containing $K$ and, if desired, the two fixed real twist fields. This makes $s$ inert in $K$. On the two-dimensional rational torsion, conjugation has one $+1$ and one $-1$ line over $R$ since $p$ is odd. Consequently the unramified point cokernel at such a good prime is $R$, and its dual local singular group of exponent dividing $n$ is also $R$.

Over the joint linear field the translation image of the marked full $S$ is all $\operatorname{Hom}_R(S,E[n])$. Indeed the independent central scalar $-1$ makes restriction of the marked cohomology injective. The rational coefficient representation generates the full matrix algebra, first over the residue field by absolute irreducibility and then over $R$ by Nakayama. Matrix units and finite $R$-duality give the full two-coordinate evaluation dual, including when $S$ has cyclic summands of smaller order. This is the integral calculation in [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md). In the coset of the prescribed linear Frobenius, the evaluation on the unramified cokernel varies therefore through all of $\operatorname{Hom}_R(S,R)$. The cokernel is a direct summand quotient of $E[n]$, so projection induces the claimed surjection also for a nonfree marked module. Frobenius evaluation in this quotient is a function of the cohomology class, independent of the cocycle representative.

Choose its function to be $-f$ relative to a basis of the cyclic cokernel. Let $y_s$ be the primitive dual generator. This cancels $f$ exactly, proving the lifting statement by Chebotarev and finite duality. In fact the relative density of sufficient $s$ in the specified linear conjugacy class, if *some primitive* $y_s$ can be chosen, is
$$
                       \frac{\varphi(\operatorname{ord} f)}{|S|},
$$
with numerator one if $f=0$. The evaluating function has to be a unit multiple of $f$, there are exactly that many choices in $S^\vee$, and $|S^\vee|=|S|$. Conjugation changes the choice of a basis of the cyclic target by a unit and preserves the condition. Nothing requires knowledge of $\delta_p$ for existence of the new prime.

For a finite set of distinct study primes, the translation factors separate by their different characteristics, even if some other linear field degrees have $p$-parts, because independent central scalars are available on the joint field. Complex conjugation specifies one actual simultaneous linear coset. Thus one rational $s$ can cancel every primary function, and the independent global primary lifts may be added. The two fixed original twists can also use the same $s$ for their respective torsors by the separate twist-character projectors in [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md).

## Exact cost for a list of prescribed patterns

Suppose one wants separate global $n$-torsors for several prescribed local patterns while they all use the same additional good inert primes of this linear type. Let their functions be $f_1,\ldots,f_k$ and put $M=\langle f_1,\ldots,f_k\rangle_R\subseteq S^\vee$. Allow the value at any additional prime to vary with the pattern and to be zero. The minimum number of such primes is precisely $d_R(M)=\dim_{\mathbf F_p}M/pM$. Each prime supplies one cyclic module of functions, given by multiples of its evaluation row. A submodule of an $R$-module generated by $t$ elements needs at most $t$ generators, by the elementary divisor theorem over $\mathbf Z_p$. Thus $t\ge d_R(M)$ is necessary. Conversely choose that many generators of $M$ as evaluation rows at distinct new primes; write each $-f_j$ as their linear combination and use the corresponding local singular values. The same proof over several study primes and the two original curves needs the maximum of the separate minima. This minimum is for prescribed full local torsor values; permitting different original values realizing the same Brauer invariants can change their generated module.

## What the invisible place buys in the order-p test

For one split $\ell$ in the fixed $F_0$ family of R2520, the prescribed anti-invariant Brauer class with invariants $1/p,-1/p$ admits a global period-$p$ torsor lift supported on $\{\ell,s\}$ for some inert $s$ exactly when $[i]P$ has nonzero image modulo $p$ in $E(\mathbf F_\ell)$. This is local Tate duality for the order-$p$ singular subgroup followed by the theorem. Over each CM slot of residue size $Q$, Frobenius is one with probability $1/(Q-1)$ and then the fixed nontorsion point has nonzero residual projection with probability $1-1/Q$. Being locally admissible in that slot thus has probability $1/Q$. The slot events are independent at a split study prime by the CM linear and rational Kummer images. The actual relative densities of period-$p$ lifts with an invisible extra place are therefore
$$
            2/p-1/p^2\quad(p\equiv1\bmod4),\qquad
            1/p^2\quad(p\equiv3\bmod4).
$$
Here the extra torsor support may move with $\ell$; its boundary value is always zero. In contrast the affirmative threshold in [R2524](../notes/2026-12-12-one-order-p-antivariant-brauer-lift-density-detects-the-whole-usual-primary-on-a-fixed-family-of-primes.md) requires the *torsor* to have no extra support and a proportion exceeding $p^{-4}$ at infinitely many study primes. The present unconditional lifting theorem isolates the need to eliminate one actual inert compensator without altering the prescribed Brauer values.
