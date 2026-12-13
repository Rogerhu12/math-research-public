# R3143 — The entire infinite-layer usual Sha at inverse weight has the original excess corank and bounded capitulation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md)。以下保留全部证明正文。

# The entire infinite-layer usual Sha at inverse weight has the original excess corank and bounded capitulation

Use the actual tame CM point character $\Phi$ over $K$, the anticyclotomic $\mathbf Z_p$-extension $K_\infty/K$, $\gamma=1+p$, and $D=\tau-\gamma$ as in [the full finite-layer formula](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md). Write $S_\infty$, $P_\infty$, and $H_\infty$ for the full discrete Selmer group, the global Mordell–Weil group tensored with $\mathbf Q_p/\mathbf Z_p$, and the usual $p$-primary Tate–Shafarevich group over $K_\infty$, on the chosen full-order CM component. Equivalently take the direct limits of the finite-layer Kummer sequences under restriction. Let $r$ be the original $p^\infty$-Selmer corank of $A=E_{225}$ over $\mathbf Q$. Then
$$
   \operatorname{corank}_{\mathbf Z_p}H_\infty[D]=r-2,\qquad
   \varinjlim_n\Sha(\Phi/K_n)[D]\ \simeq\ H_\infty[D].                  \tag{1}
$$
There is a finite $p$-group $C$ depending on the integral tower of points such that the kernel of the natural map
$$
           \Sha(\Phi/K_n)[D]\longrightarrow H_\infty[D]                 \tag{2}
$$
has order $|C[p^{n+1}]|$ at every layer. In particular the growth in the finite-layer formula persists in the usual group after passage to the infinite extension if the original primary has positive corank.

## Exact control of the discrete Selmer group

Write $S_n,P_n,H_n$ for the three discrete terms at level $n$. Both the finite and the full discrete Selmer groups for $\Phi$ have exact restriction control at every $K_n$. The residual representation has no invariants over $K_\infty$, also locally at each prime above $p$: the nontrivial prime-to-$p$ inertia or the nontrivial étale Frobenius survives in the totally ramified tower. Inflation-restriction gives the global isomorphism onto invariants; at the two $p$-places the full and zero conditions are detected after restriction. At every other place the extension is unramified and the unramified finite condition is detected on the same inertia. One may first check finite coefficients and then take direct limits. In particular $S_\infty^{\operatorname{Gal}(K_\infty/K_n)}=S_n$.

Set $m=n+1$. On elements annihilated by $D$, the action of $\tau^{p^n}$ is multiplication by $\gamma^{p^n}$, so
$$
                    S_n[D]=S_\infty[D,p^m].                            \tag{3}
$$
The finite-level exchanged Selmer calculation gives
$$
    |S_\infty[D,p^m]|=
             p^{2b_m-m}|\operatorname{Sel}_{p^m}(A/\mathbf Q)|.         \tag{4}
$$
These finite groups exhaust $S_\infty[D]$. It is cofinitely generated over $\mathbf Z_p$ because its $p$-torsion is finite. Since the $b_m$ stabilize, (4) proves its corank is $r-1$.

## The point contribution at an infinite-order character

Let $\Lambda=\mathbf Z_p[[\tau-1]]$ and $X=P_\infty^\vee$, with contragredient action. The module $X$ is finitely generated over $\Lambda$: the subgroup $P_\infty[p]^\tau$ embeds in $S_\infty[p]^\tau=S_0[p]$, which is finite, and compact Nakayama applies. The natural maps $P_n\to P_\infty$ are injective, by the Kummer injections and exact restriction for $S_n$. Since $H_n$ is finite and $P_n$ has corank $p^n$, the two inclusions
$$
             P_n\ \subset\ P_\infty^{\tau^{p^n}=1}
                      \ \subset\ S_\infty^{\tau^{p^n}=1}=S_n
$$
give exactly $p^n$ for the corank of the middle group. In particular $\operatorname{rank}_\Lambda X=1$. Here one uses the usual structure theorem for finitely generated one-variable Iwasawa modules: the rank contributes its multiple of $p^n$ to the rank of the coinvariants, and the finitely many torsion factors contribute bounded rank.

Let $D^*=\tau^{-1}-\gamma$ on $X$. It is injective. Indeed its action on each $P_n^\vee$ is injective because the rational point representation is regular and $\gamma$ has infinite order. The projections of $X$ to all of these lattices jointly detect its elements, since $P_\infty$ is the union of the $P_n$. In particular at the height-one prime $(D^*)$ the module $X$ is torsion-free of rank one over the localized discrete valuation ring. Thus $X/D^*X$ is finitely generated of $\mathbf Z_p$-rank one. By duality $D$ is surjective on $P_\infty$, and
$$
   \operatorname{corank}_{\mathbf Z_p}P_\infty[D]=1,\qquad
   C=P_\infty[D]/P_\infty[D]_{\rm div}\ \text{is finite}.              \tag{5}
$$
These particular assertions also agree with [Lee, Theorem 2.1.2, on the structure of limit Mordell–Weil groups](https://arxiv.org/abs/1809.10351).

## No loss of unbounded corank through capitulation

Surjectivity of $D$ on $P_\infty$ gives an exact sequence
$$
 0\longrightarrow P_\infty[D]\longrightarrow S_\infty[D]
                           \longrightarrow H_\infty[D]\longrightarrow0 .
$$
This proves the first equality in (1). Every element on the right has a lift on the left of finite $p$-power order in $S_\infty[D]$; (3) puts that lift at some finite layer, proving surjectivity of the direct-limit map. Injectivity follows from the definition of the direct limit of the usual Kummer sequences: any class becoming zero is zero at some later layer, and the restricted classes remain annihilated by $D$.

For (2), its kernel is naturally
$$
                P_\infty[D,p^m]\,/\,P_n[D].
$$
Indeed (3) provides the common Selmer representatives, and $D$ is surjective on $P_n$ by the finite-level determinant argument. The numerator has order $p^m|C[p^m]|$ by (5); the denominator has order $p^m$ by that same determinant. This proves the formula for the capitulation kernel. The finite error is uniform in the layer for each fixed study prime. No bound uniform in the study prime, or exclusion of the infinite-order prime $(D^*)$ from the infinite-layer Sha module, follows from this computation alone.
