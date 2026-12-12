# R2542 — The full native ring-class orbit lattice and every primitive study-power character from a complete unit Heegner derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-native-ring-class-orbit-lattice-and-every-primitive-study-power-character-from-a-complete-unit-heegner-derivative.md)。以下保留全部证明正文。

# The full native ring-class orbit lattice and every primitive study-power character from a complete unit Heegner derivative

Retain $E:y^2=x^3+225$, the usual old level $N$, and $p,m,q,r,F$ with all the local conditions of the [full Heegner reading](../notes/2026-12-12-every-complete-two-prime-heegner-reading-in-one-supersingular-brandt-operator-after-a-weight-two-sturm-bound.md). In particular $p>5$, $q,r$ are inert in both $F$ and the target CM field, and $p^m\mid q+1,r+1$. Let $G=\mathrm{Pic}(\mathcal O_{F,qr})$ act on the actual conductor-$qr$ Heegner point $P=P[qr]$. Write $G=H\times C$ for its $p$-part and prime-to-$p$ part. Let $I,J\subset H$ be the $p$-parts of the two relative inertia groups at $q,r$, of orders $n=p^a$ and $n'=p^b$. They generate their direct product $T=I\times J$, and $H/T=\mathrm{Cl}(\mathcal O_F)_p$. This relative ring-class description uses the unit group $\{\pm1\}$ of the admissible field. There is no assumption that $T$ is a direct factor of $H$. Put $e_C=|C|^{-1}\sum_{c\in C}c$.

If the **complete** two-prime reading is a unit modulo $p$, the orbit of $P_0=e_CP$ in the torsion-free $p$-adic Mordell–Weil lattice gives a **saturated injection**
$$
                \boxed{\ \mathbf Z_p[H]/(N_I,N_J)\ \lhook\joinrel\longrightarrow
                \big(E(F[qr])/E(F[qr])_{\rm tors}\big)\otimes\mathbf Z_p,\quad
                       f\longmapsto fP_0.\ }                                      \tag{1}
$$
Here $N_U=\sum_{u\in U}u$. The rank on the left equals
$$
                           |\mathrm{Cl}(\mathcal O_F)_p|(p^a-1)(p^b-1).             \tag{2}
$$
In particular, **every** $p$-power order character of $\mathrm{Pic}(\mathcal O_{F,qr})$ nontrivial on both $I$ and $J$ has a nonzero characteristic-zero Heegner projection and satisfies $L'(1,E/F,\chi)\ne0$. Its ring conductor is exactly $qr$. The module in (1) includes the entire Hilbert $p$-part, with its actual extension by the two inertia groups. Compare the [regular lattice on a prescribed proper cyclic norm](../notes/2026-12-12-unit-heegner-derivative-norms-on-cyclic-groups-of-unbounded-study-prime-power-order-at-one-fixed-split-ideal-prime.md) and the [bounded auxiliary character result](../notes/2026-12-09-the-usual-selmer-group-on-a-bounded-heegner-character-and-its-ramified-prime-degree-lift.md).

A nonunit complete reading of valuation $v<m$ also controls the characteristic-zero support. At most $v$ inertia-order exponents are missing in total across the two primes, in the precise sense below. The kernel of the action of $H$ on the rational orbit of $P_0$ has order at most $p^v$. The same two assertions hold in the quotient by every subgroup $U\subset H$ with $U\cap T=1$ upon replacing $P_0$ by $N_UP_0$. In particular some nonzero primitive character projection is trivial on each such $U$. All these conclusions apply to the actual fixed-prime witnesses produced by [dyadic propagation](../notes/2026-12-12-dyadic-ideal-classes-of-a-full-heegner-witness-at-every-prime-splitting-a-fixed-finite-extension.md) and its [simultaneous Selmer-row extension](../notes/2026-12-12-full-selmer-evaluation-rows-at-new-ordinary-study-primes-on-the-same-auxiliary-primes-as-complete-heegner-witnesses.md), with valuation bounded by that of the seed.

## The integral module and the complete derivative

Let $M$ denote the target lattice in (1). The original norm relations are
$$
                       N_{I_q^{\rm full}}P=a_qP[r]=0,\qquad
                       N_{I_r^{\rm full}}P=a_rP[q]=0
$$
in $M$, with any harmless cusp torsion already removed. Since the prime-to-$p$ factors of the full inertia groups act trivially on $P_0$ and their orders are $p$-adic units, $N_I P_0=N_JP_0=0$. Thus the orbit map of (1) is defined before making any nonvanishing assumption.

Write $\sigma,\tau$ for the projections of the physical cyclic generators to $I,J$ and use $D_n(\sigma)=\sum_{j=0}^{n-1}j\sigma^j$. After applying $e_C$, the derivative with $q+1=w n$ projects exactly to $wD_n(\sigma)$ on $P_0$: collecting residues $j\bmod n$ gives the extra constant $n w(w-1)N_I/2$, which acts by zero. The analogous statement holds at $r$. For any one system of lifts of $H/T$ define
$$
                       z=\sum_{\gamma\in H/T}\widetilde\gamma
                                             D_n(\sigma)D_{n'}(\tau).
$$
Modulo $p^m$ the resulting $zP_0$ is independent of the lifts, since $(\sigma-1)D_n=n-N_I$ and $(\tau-1)D_{n'}=n'-N_J$. Both cyclic orders are divisible by $p^m$. The physical complete derivative of $P$ is fixed modulo $p^mM$ by the full $G$: inside each relative kernel this follows from the same identity and zero norm, and an old class permutes the chosen Hilbert lifts up to these kernels. It therefore agrees modulo $p^mM$ with its $e_C$ projection. In the complete sum each $H/T$ coset now occurs $|\mathrm{Cl}(\mathcal O_F)_{p'}|$ times with identical contribution. Consequently the true complete derivative agrees with $zP_0$ times the unit $w((r+1)/n')|\mathrm{Cl}(\mathcal O_F)_{p'}|$. The fixed local divided logarithm kills torsion and induces an additive $\mathbf Z_p$-linear map on $M$ to the Witt integers and then modulo $p^m$. Thus $zP_0$ is nonzero in $M/pM$ in the unit case, and a reading of valuation $v<m$ rules out $zP_0\in p^{v+1}M$.

## A one-dimensional socle without splitting the inertia extension

Set $A=\mathbf Z_p[H]/(N_I,N_J)$. The group ring of $H$ is free over that of $T$ using any coset lifts. Over $T$, the two norm relations are the individual monic geometric-series relations in $\sigma,\tau$, and the cyclic order relations then follow from them. This proves freeness of $A$ as a $\mathbf Z_p$-module and (2). Write $k=\mathbf F_p$, $x=\sigma-1$ and $y=\tau-1$. Over $k$, the base algebra after the two norm relations is
$$
                                 B=k[x,y]/(x^{n-1},y^{n'-1}).
$$
Its largest surviving monomial $x^{n-2}y^{n'-2}$ spans its socle, the annihilator of its maximal ideal. Coefficient extraction at that monomial is a perfect Frobenius functional on $B$.

The algebra $\bar A=A/pA$ is free over $B$ on $H/T$. The coefficient of the identity coset gives a perfect $\bar A$-multiplication pairing valued in $B$: a basis coset pairs with its inverse coset, the corresponding entry a group unit in $B$, and the other entries are zero. Composing with the preceding Frobenius functional therefore gives a nondegenerate pairing over $k$. Also $\bar A$ is a quotient of the group algebra of an abelian $p$-group, hence is local with residue field $k$. Its socle has dimension one, since in a finite local Frobenius algebra the annihilator of the maximal ideal is its orthogonal complement under the perfect multiplication pairing.

An explicit generator is
$$
                            \sum_{\gamma\in H/T}\widetilde\gamma
                                             x^{n-2}y^{n'-2}.                     \tag{3}
$$
Its individual basis coefficients are nonzero, and it is fixed by $H$: multiplying a lift by an element of $H$ permutes the lifts up to elements of $T$, which fix the displayed base monomial. In $\bar A$, $D_n(\sigma)=-x^{n-2}$ and $D_{n'}(\tau)=-y^{n'-2}$. For example in the original cyclic group algebra $xD_n=-x^{n-1}$, so $D_n+x^{n-2}$ lies on the norm line killed in the quotient. Thus (3) is exactly the reduction of $z$.

Every nonzero ideal of the finite local algebra $\bar A$ meets its socle, by taking the last nonzero product with powers of the nilpotent maximal ideal. The kernel of $\bar A\to M/pM$, $f\mapsto fP_0$, is an ideal. A unit complete reading detects (3), so the kernel is zero. The integral map between free $\mathbf Z_p$-modules now has full column rank and every nonzero Smith factor is a unit. This proves (1), including saturation in the whole lattice $M$.

After extension to characteristic zero, the left side of (1) is the direct sum of all characters of $H$ nontrivial on each of $I,J$, each once. Extending such a character trivially over $C$, its usual characteristic-zero idempotent applied to the actual $P$ equals its application to $P_0$. Nonvanishing is independent of the embedding of the roots of unity after base change from the rational orbit representation. A character nontrivial on both relative inertias has exact ring conductor $qr$. All the old level primes split and the ring conductor is coprime to the level and the field discriminant. The ring-class Gross–Zagier formula thus identifies nonvanishing of the projected Heegner point with nonvanishing of the central derivative, using the positive Hermitian Néron–Tate height on its nonzero character projection. See [Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Theorem 1.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf).

## Inertia-order exponents and the common character kernel at nonunit depth

Let $W=\mathbf Q_p[H]P_0$. Let $S_I\subset\{1,\ldots,a\}$ consist of the $j$ for which some character in the support of $W$ has exact order $p^j$ on $I$. Define $S_J\subset\{1,\ldots,b\}$ likewise. There is no trivial inertia component by the exact norm identities. We claim
$$
                          (a-|S_I|)+(b-|S_J|)\le v.                               \tag{4}
$$
For the first axis put $f(X)=\prod_{j\in S_I}\Phi_{p^j}(X)$. This polynomial kills $\sigma$ on $W$, in the sense that $f(\sigma)W=0$. We have $f(1)=p^{|S_I|}$, and $g(X)=(f(X)-f(1))/(X-1)$ is integral. Hence $(\sigma-1)g(\sigma)=-p^{|S_I|}$ on $W$. On the same space $(\sigma-1)D_n=n$ and $\sigma-1$ is invertible. Consequently
$$
                      D_n(\sigma)=-p^{a-|S_I|}g(\sigma)\quad\text{on }W.
$$
The analogous identity for $J$ gives the product divisibility by $p^{a-|S_I|+b-|S_J|}$ already in the integral lattice generated by $P_0$. Applying the remaining Hilbert sum and its Witt reading proves (4).

Let $K$ be the common kernel of all characters in $W$, and set $K_T=K\cap T$. Then
$$
                                       |K|\le p^v.                                \tag{5}
$$
Every element of $K$ fixes $P_0$ in the torsion-free lattice. Modulo $p^m$ choose the Hilbert lifts for $H/T$ using representatives of $H/(TK)$ multiplied by representatives of $K/K_T$. This yields a factor $|K/K_T|$ in $zP_0$. In computing $D_nD_{n'}P_0$, group the weights on $T$ by $K_T$ cosets. Their sums are all divisible modulo $p^m$ by $|K_T|$, interpreted as zero if its valuation is at least $m$. Indeed on $T$ the two exponent coordinates reduce to homomorphisms to $\mathbf Z/p^m$, since both cyclic orders are divisible by $p^m$. On a $K_T$ coset their product is a polynomial of total degree at most two in the integer parameters for a cyclic decomposition of $K_T$, taken modulo $p^m$. For a cyclic parameter ranging from zero to $p^j-1$, each of its zeroth, first and second power sums is divisible by $p^j$, since the denominators $2,6$ are units. Summing each monomial over the whole box proves the assertion. Acting on $P_0$, every element of a single coset gives the same vector. Together the two factors make $zP_0$ divisible by $p^{\min(m,\log_p|K|)}$ modulo $p^m$. Its given reading proves (5).

Finally let $U\subset H$ satisfy $U\cap T=1$. Choose Hilbert lifts first through $H/(TU)$ and then through $U$. The complete $zP_0$ is the same modulo $p^m$ as the shorter Hilbert sum of the two derivatives of $N_UP_0$ in the quotient group $H/U$. Its embedded inertia groups still have exactly the original orders and independent product. Thus (4) and (5) apply to the rational orbit of this norm in $H/U$ with the same bound $v$. In particular it is nonzero, so some character of exact ring conductor $qr$ trivial on $U$ occurs in the original orbit. This conclusion needs no global splitting of $H$. If both individual exponents are $a=b=m$, (4) requires at least $2m-v$ of the $2m$ individual inertia levels altogether; it makes no assertion that every pair of retained levels occurs jointly in the nonunit case.

These are conclusions about actual points and actual character derivatives of a fixed old two-prime conductor. A complete unit reading at infinitely many different study primes has not been obtained here.
