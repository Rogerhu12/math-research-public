# R3118 — Minimal tame ramification with prescribed Hilbert classes in the point-stable cyclic growth theorem

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-old-finite-tate-shafarevich-elementary-divisor-gains-one-exponent-per-layer-in-a-single-tame-cyclic-tower.md)。以下保留全部证明正文。

# Minimal tame ramification with prescribed Hilbert classes in the point-stable cyclic growth theorem

This note refines [the earlier point-stable cyclic growth theorem, R2666](../notes/2026-12-12-exact-growth-of-every-finite-primary-factor-in-point-stable-cyclic-fields-and-simultaneous-divisibility-over-one-northcott-field.md). R2666 already established the increase by one in each reduced exponent, the preservation of the entire divisible subgroup, and vanishing on the faithful norm factors. [R2674](../notes/2026-12-12-exact-central-valuations-at-every-depth-and-the-full-trace-kernel-in-a-deeply-ramified-cyclic-block.md) already established triviality of the full cyclic action in its ordinary nonanomalous construction. The refinement here is the simultaneous realization with the smallest number of ramification primes, using two-dimensional finite localizations where possible, while imposing the same nonidentity Hilbert class at every such prime and retaining a faithful family of zero components there. A direct comparison with the compact Selmer group verifies the whole cyclic action for these fields at every full-image good prime. We include the growth argument to prove all conditions for the same physical fields.

Let $E/\mathbf Q$ have good reduction at an odd prime $p\ge5$ and full $p$-adic image. This includes every sufficiently large good prime of $E=389{\rm a}1$. Write $S(k)=\operatorname{Sel}_{p^\infty}(E/k)$ with the usual local Kummer conditions. Put
$$
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q),\qquad
 d=\operatorname{corank}_{\mathbf Z_p}S(\mathbf Q),\qquad r=s-d .
$$
Write $D(k)$ for the maximal divisible subgroup of $\Sha(E/k)[p^\infty]$ and $F(k)=\Sha(E/k)[p^\infty]/D(k)$. This last group is finite without assuming the finiteness of the full primary group. Its elementary divisors over $\mathbf Q$ are $p^{b_1},\ldots,p^{b_r}$, all $b_i>0$. Indeed $E(\mathbf Q)[p]=0$, the Kummer sequence identifies residual Selmer with $S(\mathbf Q)[p]$, and the Mordell–Weil tensor is divisible. We take $s>0$.

For every $a\ge1$ there are infinitely many cyclic extensions $L/\mathbf Q$ of degree $p^a$ with the following properties. Every prime of bad reduction and $p$ splits completely. Exactly $\lceil s/2\rceil$ good primes ramify, all totally. For the degree $p^j$ subfield $L_j$, $0\le j\le a$,
$$
  S(L_j)=S(L_j)^{\operatorname{Gal}(L_j/\mathbf Q)},\qquad
  S(L_j)/\operatorname{res}S(\mathbf Q)\simeq
                         (\mathbf Z/p^j)^r,                         \tag{1}
$$
and
$$
  F(L_j)\simeq\bigoplus_{i=1}^r\mathbf Z/p^{b_i+j},
  \qquad
  \operatorname{res} F(\mathbf Q)=p^j F(L_j).                       \tag{2}
$$
Restriction identifies the divisible subgroups of usual Selmer and also $D(\mathbf Q)$ with $D(L_j)$. The Mordell–Weil rank is constant. Every faithful relative abelian twist at every nontrivial sublayer has zero entire usual $p$-primary Selmer over $\mathbf Q$. In particular, if the original reduced group is zero, the entire usual Selmer group and entire usual primary $\Sha$ are preserved by restriction, even if an original divisible $\Sha$ is present. The fields here may depend on the terminal depth $a$.

For $E=389{\rm a}1$ and $K=\mathbf Q(\sqrt{-p})$ in [the ramified-prime theorem](../notes/2026-12-13-vanishing-of-the-usual-selmer-components-at-the-ramified-discriminant-prime-on-every-descended-pro-p-layer.md), write $H$ for the Hilbert class field and $C=\operatorname{Gal}(H/K)$. Every ramified prime can at the same time split in $K$ with the same prescribed ideal class $g\ne1$ at one orientation. For every unramified unit character $\kappa$ with $\kappa(g)\ne1$ one has
$$
  e_\kappa S(HL_j)=e_\kappa\Sha(E/HL_j)[p^\infty]=0.               \tag{3}
$$
On [the relative density-one family](../notes/2026-12-13-the-ramified-prime-unit-characters-generate-the-whole-hilbert-class-field-and-distinguish-every-bounded-family-of-classes.md) the preserved characters generate the full dual of $C$. This version works at the anomalous and supersingular primes as well: the constructed $L_j$ split completely at $p$, while the base assertion for $H$ uses only the ramification index two at $p$.

## Choosing one set of primes at the terminal precision

Set $V=E[p]$, $n=p^a$ and $\Sigma=\{p\}\cup\{\ell:\ell\text{ bad for }E\}$. There are $\lfloor s/2\rfloor$ prime places with Frobenius $I$ on $E[n]$, and, when $s$ is odd, one further place with Frobenius conjugate modulo $n$ to $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. We choose them so that the finite localization is an isomorphism
$$
  \operatorname{Sel}_p(E/\mathbf Q)\longrightarrow
       \bigoplus_{\ell\in T} H^1_{\rm ur}(\mathbf Q_\ell,V).
                                                                    \tag{4}
$$
Each member of $\Sigma$ will also be an $n$th power in the multiplicative residue field at each $\ell\in T$.

Here are the field disjointness details. Over $\mathbf Q(V)$ the joint evaluation extension of a basis of residual Selmer has group $V^s$. Restriction is injective by the central scalar $-I$, and a proper submodule of $V^s$ would be annihilated by a nonzero equivariant combination of its coordinate projections, contradicting independence. Take the auxiliary compositum of $\mathbf Q(E[n])$ and
$$
       R=\mathbf Q(\mu_n,t^{1/n}:t\in\Sigma).
$$
Their intersection is $\mathbf Q(\mu_n)$: $R$ is solvable and $\operatorname{SL}_2(\mathbf Z/n)$ is perfect for $p\ge5$. If the class prescription is used, adjoin $H$. The intersection of $H$ with the preceding compositum equals $K$. Indeed any common quotient is solvable of order prime to $p$, since $H/\mathbf Q$ is generalized dihedral of order $2h$ with $h$ odd and $p\nmid h$. The radical part over $\mathbf Q(\mu_n)$ has $p$-power order and the remaining solvable quotient is cyclotomic. The only nontrivial abelian subfield of $H$ over $\mathbf Q$ is $K$, and $K\subset\mathbf Q(\mu_p)$.

In this auxiliary compositum the element $-I$ on division points and the identity on $R$ and $H$ is central. Over $\mathbf Q(V)$ any intersection with the evaluation extension would thus carry both trivial conjugation by this lift and scalar $-1$ on the translation quotient. The intersection over $\mathbf Q(V)$ is trivial. For each place prescribe the indicated matrix on $E[n]$, the identity on $R$, and $g$ on $H$ when applicable. They are compatible since their determinant is one and $g$ fixes $K$. The $V^s$ translations now give arbitrary columns of all $s$ cocycles in the Frobenius quotient $V/(\operatorname{Fr}_\ell-1)V$. Choose coordinate projections which together give the identity in (4); conjugacy changes only bases of the target slots. Chebotarev realizes each choice infinitely often.

All $\ell\in T$ satisfy $\ell\equiv1\bmod n$. Take a primitive cyclic character of order $n$ at each $\ell$ and multiply them as independent Dirichlet characters of squarefree conductor. The fixed field of the kernel is the asserted $L$: the image of each inertia group is the whole cyclic group, and the $n$th-power condition makes $\Sigma$ split completely. At each $\ell$ the finite group $E(\mathbf F_\ell)/p^j$ is free of rank two or one over $\mathbf Z/p^j$ for $j\le a$, as follows from the chosen Smith form modulo $p^a$. The rank summed over $T$ is $s$.

## A single totally ramified step

We give the descent argument over a number field $k$ so that it can be used at each physical layer. Suppose $k'/k$ has degree $p$, is cyclic and totally ramified at a set $T_k$ of good primes away from $p$, is unramified elsewhere, and splits completely at the primes above $p$ and the bad primes. Assume $E(k')[p]=0$ and that the finite localization of the whole $\operatorname{Sel}_p(E/k)$ onto the sum of finite local conditions at $T_k$ is an isomorphism. Write its dimension as $s_k$ and the ordinary $p^\infty$ corank as $d_k$.

The residual group relaxed at $T_k$ equals the original residual Selmer group. By Poitou–Tate, the image of the relaxed group in the sum of singular quotients is orthogonal to the entire sum of finite lines and planes hit by the dual usual Selmer group. This uses the Weil pairing and self-duality of the local Kummer conditions. Now change all conditions at $T_k$ to those of the faithful degree-$p$ relative twist $B=\ker(\operatorname{Nm}:\operatorname{Res}_{k'/k}E\to E)$. They have zero intersection with the unramified residual condition at each totally ramified prime of good reduction. At split places the conditions are the original ones, and at good unramified places both are unramified. By [Mazur–Rubin, *Diophantine stability*, Proposition 7.8 and Lemma 8.4](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/DIOPHANTINE-STABILITY.pdf), the resulting group is the actual $(1-\zeta_p)$-Selmer group of $B$. It is zero by injectivity of the same finite localization. Consequently the full $p^\infty$-Selmer group of $B$ is zero. This follows from the Kummer sequence for the successive powers of the prime over $p$, or from vanishing of both the rational-point rank and the $\lambda$-torsion in $\Sha(B/k)$ for $\lambda=1-\zeta_p$.

For a generator $\sigma$ of the cyclic group the exact sequence of abelian varieties
$$
  0\longrightarrow E\longrightarrow\operatorname{Res}_{k'/k}E
        \xrightarrow{\sigma-1}B\longrightarrow0
$$
has diagonal kernel; surjectivity may be checked on the $p$ factors geometrically. The image of usual Selmer under this last map belongs to usual Selmer of $B$, hence is zero. Composing with $B\hookrightarrow\operatorname{Res}E$ proves that $\sigma-1$ kills **all** $S(k')$. The exactness up to isogeny over $k$ and vanishing of the rank of $B(k)$ also give equality of the Mordell–Weil ranks. Restriction is injective on global $H^1$ for both $V$ and $E[p^\infty]$ by the torsion hypothesis and identifies global cohomology with the invariants upstairs.

At residual level every invariant usual class upstairs descends into the group relaxed only at $T_k$, hence into $\operatorname{Sel}_p(E/k)$. Away from $T_k$ this follows from complete splitting at the specified places and the common inertia at unramified good places. Conversely restriction preserves the usual conditions. Therefore
$$
                S(k')[p]=\operatorname{res}S(k)[p].                 \tag{5}
$$

For $p^\infty$ coefficients the finite local condition at a good prime $v\nmid p$ is zero. Unramified $H^1$ there is zero too, since $\operatorname{Fr}_v-1$ is an isogeny on the divisible unramified coefficient module. Tame inertia identifies the local group with $(E[p^\infty](-1))^{\operatorname{Fr}_v}$. At a totally ramified $p^j$-extension its local restriction kernel is the $p^j$-torsion in this group: inertia restriction multiplies the tame parameter by $p^j$ up to a unit and the residue field is unchanged. Local Tate duality identifies this kernel with the dual of $E(\mathbf F_v)/p^j$. These statements include the degree $p$ case now being used.

Set $\mathscr T(k)=\varprojlim_m\operatorname{Sel}_{p^m}(E/k)$ with multiplication-by-$p$ transitions. Since $E(k)[p]=0$, this is $T_p S(k)$, free of rank $d_k$. Reduction modulo $p$ embeds it into $\operatorname{Sel}_p(E/k)$. The localization of this reduction into the $s_k$ finite slots is injective by hypothesis. Poitou–Tate for the relaxed discrete conditions and their compact orthogonal conditions now identifies the cokernel of $\operatorname{res}:S(k)\to S(k')$ with the annihilator of this $d_k$-dimensional image in the dual of the finite slots. Indeed the allowed singular discrepancies downstairs are exactly the just-computed local restriction kernels, and the global obstruction is dual to localization of $\mathscr T(k)$. Thus the cokernel is $(\mathbf Z/p)^{s_k-d_k}$.

Restriction identifies divisible subgroups, since it is injective with finite cokernel. On their finite quotients (5) gives the same generator number $r_k=s_k-d_k$ on both sides. If $F_0\subset F_1$ are these quotients, $F_1/F_0$ is elementary abelian of rank $r_k$. Hence $pF_1=F_0$ by comparing orders with $F_1/pF_1$. Each invariant exponent of $F_0$ increases by one. The Selmer and $\Sha$ reduced quotients are canonically the same. The Mordell–Weil tensors are identified by restriction: a new $p$-division of a point rational over $k$ would be fixed by Galois because $E(k')[p]=0$, and the ranks agree. Dividing the Selmer divisible groups by these tensors identifies the two divisible $\Sha$ groups.

## Induction along the specified cyclic tower and the full Galois action

Every $E(L_j)[p]$ is zero: otherwise the finite $p$-group acting on the new fixed-vector subspace would give an old nonzero $p$-torsion point. In the step $L_j/L_{j-1}$, each original $\ell\in T$ has a unique prime throughout, is totally ramified, and has unchanged residue field. The residual unramified localizations of classes restricted from $\mathbf Q$ are therefore unchanged. By (5) and the absence of global $p$-torsion, the entire residual Selmer over the preceding layer consists exactly of those restrictions. Thus (4) holds again at $L_{j-1}$, with the same $s$ slots. The degree-$p$ argument applies anew at every step, giving (2), the unchanged divisible group and the successive index $p^r$. The relative norm kernel for $L_j/L_{j-1}$ restricts from $L_{j-1}$ to $\mathbf Q$ by Weil restriction to the faithful norm factor for $L_j/\mathbf Q$. Shapiro with the usual Kummer conditions therefore gives the asserted vanishing for each faithful abelian twist.

It remains to check that the **whole** cyclic group acts trivially, since triviality at successive order-$p$ steps alone would not prove this. Direct inflation-restriction over $\mathbf Q$ identifies $S(L_j)^{\operatorname{Gal}(L_j/\mathbf Q)}$ with the downstairs global classes satisfying the original conditions at the split and unramified places and the local restriction kernels at $T$. Those kernels together are the dual of $(\mathbf Z/p^j)^s$. The compact global group $\mathscr T(\mathbf Q)$ has rank $d$. Its evaluation in the finite target $(\mathbf Z/p^j)^s$ is a direct summand of rank $d$ over $\mathbf Z/p^j$: its reduction has independent columns by (4), so a $d$-by-$d$ minor is a unit. By Poitou–Tate the invariant group modulo original Selmer is exactly $(\mathbf Z/p^j)^{s-d}$. Its order agrees with the entire index $p^{jr}$ already established by the stepwise argument. This proves (1). Equality $\operatorname{res} F(\mathbf Q)=p^jF(L_j)$ follows from the successive multiplication-by-$p$ equalities.

The number of places used is minimal among extensions of this tame type in which the faithful degree-$p$ twist has zero residual Selmer. A residual original class vanishing at every ramification prime satisfies every new local condition, so the strict kernel must be zero. Each good prime contributes at most two finite coordinates, forcing at least $\lceil s/2\rceil$ places.

Finally, at a ramification place with the prescribed Hilbert class, both possible residual Frobenius matrices have only eigenvalue one. For $\kappa(g)\ne1$ the singular local quotient on the $\kappa$ component is therefore zero at both orientations over $K$. At $p$ there is no local extension, and the other required descent conditions are precisely those in [the tame local density theorem](../notes/2026-12-13-exact-tame-local-densities-for-the-ramified-prime-selmer-components-over-the-entire-hilbert-class-field.md). This proves (3) and its generation assertion. The [earlier arbitrary-depth capitulation construction](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md) kills prescribed classes using rank gain, and [the integral transverse transitions](../notes/2026-12-12-integral-transverse-selmer-transitions-and-simultaneous-optimal-kurihara-components-on-one-conductor.md) compute modified finite Selmer groups and modular-symbol coefficients. The calculation here determines the full usual Selmer group over actual cyclic fields, its integral Galois action, and every old reduced $\Sha$ exponent. Formula (2) measures the original finite quotient even when its maximal divisible subgroup has positive corank; it supplies no upper bound on that corank.
