# R2653 — The exact usual primary growth from the second wild layer and elementary primitive norm kernels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md)。以下保留全部证明正文。

# The exact usual primary growth from the second wild layer and elementary primitive norm kernels

Take $A:y^2=x^3+225$ and a sufficiently large $p\equiv1\bmod360$. Let $K_j/K$, $K=\mathbf Q(\sqrt{-3})$, be the layers of the anticyclotomic tower of degrees $p^j$, and $F_j$ the fixed fields of one complex conjugation. Write
$$
 V_j=\ker\big(\operatorname{Res}_{F_j/\mathbf Q}A
                  \longrightarrow\operatorname{Res}_{F_{j-1}/\mathbf Q}A\big)
$$
for the last-step trace kernel. Put $S_j=\operatorname{Sel}_{p^\infty}(A/F_j)$ and $D_j=\Sha(A/F_j)[p^\infty]$. Write $\lambda_p$ for the original **unary** trivial-tame degree and $b_1\ge\cdots\ge b_s$ for the paired residual Smith orders of [the original axis](../notes/2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md). Put $j_0=1$ unconditionally. If the first primitive pure wild central value is nonzero one may take $j_0=0$ throughout.

**Theorem.** For every $j>j_0$, $V_j$ has rank zero and
$$
 \Sha(V_j/\mathbf Q)[p^\infty]\simeq(\mathbf Z/p)^{2\lambda_p}.
                                                                    \tag{1}
$$
On passing to $K$ and taking a single CM slot, the dual of this group has rotation module
$$
             \bigoplus_{i=1}^s\mathbf F_p[T]/(T^{b_i}).
                                                                    \tag{2}
$$
Here and below a slot over $K$ identifies additively with the rational group by restriction and projection. The largest block in (2) has length at least $p-1$ **if and only if** the first primitive pure wild central value vanishes.

Put $c=\operatorname{corank} S_{j_0}$. Take the positive elementary lengths of $D_{j_0}/D_{j_0,\mathrm{div}}$ and pad them with zeros to exactly $2\lambda_p-c$ entries $a_i$. For $j\ge j_0$ one has
$$
      D_j/D_{j,\mathrm{div}}\simeq
           \bigoplus_{i=1}^{2\lambda_p-c}\mathbf Z/p^{a_i+j-j_0}.
                                                                    \tag{3}
$$
Restriction identifies the divisible parts. At each such step restriction identifies $D_{j-1}$ with $p D_j$ and corestriction maps $D_j$ onto $D_{j-1}$. In addition, for $j>j_0$ the inclusion of the norm kernel induces
$$
       0\longrightarrow A(F_{j_0})/p
        \longrightarrow\Sha(V_j/\mathbf Q)[p^\infty]
        \longrightarrow D_j[p]\longrightarrow0.                     \tag{4}
$$

## Integral specialization at the study places

Let $M$ be the alternating minimal differential over $\Lambda=\mathbf Z_p[[T]]$ of the original axis, $X=\operatorname{coker}M$, $\omega_j=(1+T)^{p^j}-1$, and $N_j=\omega_j/\omega_{j-1}$. The terminal modules on the finite permutation coefficient and on its primitive quotient are
$$
                X/\omega_jX,\qquad X/N_j X.                        \tag{5}
$$
They give the Pontryagin duals of the usual discrete Selmer groups for $A/F_j$ and $V_j/\mathbf Q$, respectively, with the single-slot convention. To detail this use of the compact complex, over $K$ the permutation lattice is $\mathbf Z_p[C_{p^j}]$. The kernel lattice of the trace to the preceding permutation lattice is the image of multiplication by $\omega_{j-1}$, with kernel of this multiplication the ideal $(N_j)$. Thus the primitive coefficient is the integral quotient by $N_j$. Its dual lattice is also a free module of rank one over that quotient with inversion of rotation, by the top coefficient pairing in the monic polynomial basis. Geometrically the dual abelian variety over $K$ is the quotient by the preceding diagonal copy, isomorphic to the kernel via the same rotation difference. These assertions use the actual difference on each cyclic fiber, whose image is the entire zero-sum lattice.

Here are local details since the primitive coefficient is ramified at $p$. All three lattices (permutation, kernel and quotient) have filtrations modulo $p$ with trivial rotation factors. At each study place the unramified CM line is residually nontrivial and so is the dual of the connected line. Indeed the trace cannot be $1$ for large $p$, by the rational three-torsion and $p\equiv1\bmod3$, and Hasse excludes other traces congruent to $1$. The connected line is residually nontrivial on inertia. Thus invariants and dual invariants vanish for both twisted lines. On rational coefficients the local Kummer subspace is full on the connected line and zero on the unramified line. This follows on permutation coefficients by good ordinary reduction over the finite local extensions (the étale projection of local points is finite, and the dimension on the connected line is the full local degree by the Euler characteristic). It passes to the primitive rational summand by the trace splitting up to isogeny. Integrally the local point lattice in degree one is saturated by the Kummer sequence, and the two line cohomology groups are torsion free by absence of residual invariants. Thus the same full and zero conditions hold on lattices, and on discrete duals by local duality. At good places away from $p$ the coefficients are unramified and the ordinary unramified complexes apply. At the fixed bad places inertia is unchanged and has no invariants, with order prime to large $p$ on this potentially good curve. This verifies usual local conditions in both base changes. The global residual invariants vanish as well.

Consequently perfect base change, compact-discrete duality and Shapiro give (5), with the opposite CM line on taking duals. Inversion makes no difference to the block lengths. For quadratic descent, conjugation interchanges the two slots and projection of its invariants to either is bijective, since $2$ is a unit. Restriction to $K$ and projection work also for the Kummer sequences. Trace and restriction between successive reflection fields after base change to $K$ are the ordinary maps between cyclic layers since $F_j K_{j-1}=K_j$ and the degrees agree over $F_{j-1}$. On the duals in (5) restriction has dual the projection and corestriction has dual multiplication by $N_j$, by the permutation coefficient maps.

## A strict bound for the nilpotence length

The determinant comparison on the original axis and [the full convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) give
$$
                   \sum b_i=2\lambda_p,\qquad b_1\le\lambda_p
$$
by pairing. In particular $\det M$ is nonzero modulo $p$. Weierstrass preparation makes $X$ finite over $\mathbf Z_p$, and injectivity of the reduced differential implies absence of $p$-torsion by the free presentation. Hence $X$ is free of rank $2\lambda_p$, with $T^{b_1}X\subset pX$. By [the second wild endpoint](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) and [the first-layer conditional bound](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md),
$$
                      e_j=\varphi(p^j)>b_1\qquad(j>j_0).
$$
In fact the following argument works whenever $e_j>b_1$. On $X$ one has
$$
        N_j=p U_j,\qquad
        U_j=1+Tg_j(T)+T^{e_j}/p,\quad g_j\in\mathbf Z_p[T].
$$
This follows by reducing the cyclotomic polynomial modulo $p$ and using its constant term at $1$. The last operator is integral, and its $k$-th power takes $X$ into $p^{\lfloor ke_j/b_1\rfloor-k}X$. It and $Tg_j(T)$ commute and are nilpotent modulo $p$. Thus $U_j$ is a $\mathbf Z_p$-automorphism commuting with $T$. In particular
$$
            N_j X=pX,\qquad \omega_j X=p\,\omega_{j-1} X.           \tag{6}
$$
This proves (1) and (2) from (5), including rank zero. Even at $j=1$ a strict bound $b_1<p-1$ would imply zero corank for the new factor, excluding vanishing by [the first-orbit corank gap](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md). Nonvanishing implies that strict bound by the conditional estimate. This proves the asserted equivalence.

## Maps on the whole usual groups

The free rank of $X/\omega_{j_0}X$ is $c$ and its torsion is dual to the reduced usual primary, by the Kummer sequence. The sublattice $\omega_{j_0}X$ has rank $2\lambda_p-c$. Multiplying it by $p^{j-j_0}$ adds $j-j_0$ to every one of its elementary lengths, including zero lengths. This proves (3). By (6) the dual of restriction is onto with kernel precisely the $p$-torsion of $X/\omega_j X$, and the dual of corestriction is injective with image $p(X/\omega_j X)$. Hence restriction has image $p S_j$ and corestriction is onto with kernel $S_j[p]$. By integral point stabilization in the corank gap theorem, restriction identifies the point tensor groups, and corestriction acts on them by $p$. Passing to the Kummer quotient gives the stated claims on $D_j$, including injectivity and the divisible parts.

Finally the map from the Selmer group of $V_j$ into $S_j$ is injective on global classes since the preceding permutation variety has no rational $p$-power torsion. Its image is in the kernel of trace and by (1) and (5) has exactly the order of $S_j[p]$. The point tensor subgroup is divisible, so taking $p$-torsion in the Kummer sequence gives (4), using again absence of rational $p$-power torsion. The larger fields and the primitive kernels therefore give explicit finite groups even in the presence of a divisible primary at the base. Formula (3) does not discard such a base contribution or bound its corank by zero.
