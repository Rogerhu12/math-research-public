# R2870 — Inverse translation markings put all strict usual classes in one ordinary class group of pure prime-power degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-inverse-translation-markings-put-all-strict-usual-classes-in-one-ordinary-class-group-of-pure-prime-power-degree.md)。以下保留全部证明正文。

# Inverse translation markings put all strict usual classes in one ordinary class group of pure prime-power degree

Choose one of the following two settings. In both, $p$ is any sufficiently large indicated prime, $N=p^m$, $m\ge1$, and $S$ contains the archimedean places, the places over $p$, and those of bad reduction.

1. Take $k=\mathbf Q$, $E:y^2=x^3+5x^2-12x$ and $T=T_pE$ of rank $d=2$. All sufficiently large $p$ are allowed.
2. Take $k=\mathbf Q(\sqrt{-3})$, the rank-two CM curve $E:y^2=x^3+225$ of R2314, and any sufficiently large $p$ splitting in $k$. Choose either one of the rank-one ordinary CM factors $T$ in $T_pE|_{G_k}$. Here $d=1$.

In each case $T^*=\operatorname{Hom}_{\mathbf Z_p}(T,\mathbf Z_p)$ denotes the **linear dual without a Tate twist**. There exists a primitive integral global cocycle $x$ in $H^1(G_{k,S},T^*)$. Any such class works. Let $J_b/k$ be the field of the stabilizer of the origin in its affine action on $T^*/p^b$, using compatible cocycles. Then
$$
                 [J_b:k]=p^{db}.
$$
For every $b\ge m$ the ordinary ideal class group of $J_b$ has a quotient of elementary-divisor type dominating
$$
                \mathbf Z/p^m\ \oplus\ \Sha(E/\mathbf Q)[p^m].       \tag{1}
$$
Indeed it surjects onto the finite dual of the **entire** strict rational usual group, using the one CM projection in setting 2. There is no adjoining of torsion fields or roots of unity in $J_b$, no loss in exponent, and no condition on local point divisibility at $p$. In setting 1 one additional cyclic condition can force splitting of every prime above $p$ and still retain the full usual truncation $\Sha[p^m]$. In setting 2 the same is true at all places above one *designated* $\mathfrak p\mid p$ of $k$.

In particular the non-CM case has absolute degree $p^{2m}$ at its original depth. The split CM case has degree $p^m$ over its fixed quadratic field, hence absolute degree $2p^m$. These tests use genuine number fields but the origin is a point of a cohomological affine torsor; a division point on a fixed elliptic curve is not asserted. R2866 gives a single fixed geometric division point on a quadratic twist and a totally real abelian scalar field at a larger degree. R2314 used a strict mark in the original CM character and a ray group over the degree-$p$ complement field. Here the opposite character and constant central coefficient give the **ordinary** class group of the new complement at every precision.

## Existence and primitivity of the mark

The rational Euler characteristic gives
$$
 \dim_{\mathbf Q_p}H^1(G_{k,S},T^*\otimes\mathbf Q_p)
  -\dim_{\mathbf Q_p}H^2(G_{k,S},T^*\otimes\mathbf Q_p)=1
$$
in both cases. Over $\mathbf Q$ complex conjugation has one negative eigenvalue. Over the imaginary quadratic field there is one complex place and the coefficient has rank one. In both settings the global invariants vanish. Integral degree-one cohomology is finitely generated and torsion-free, since there are no residual global invariants. Choose any primitive member $x$ of this nonzero group. Its reduction modulo $p$ is nonzero by the coefficient exact sequence. This choice gives an integral tower without compatibility assumptions on the finite usual Tate–Shafarevich groups.

Put $F_b=k(T/p^b)$; this also trivializes $T^*/p^b$. In the non-CM case $\operatorname{Gal}(F_b/k)=\operatorname{GL}_2(\mathbf Z/p^b)$ for all sufficiently large $p$. In the CM case the image is $(\mathbf Z/p^b)^\times$, by the ordinary CM character on its connected place. Restriction of the residual class to $G_{F_b}$ stays nonzero since a central scalar acts nontrivially on the coefficient and kills the inflation group. Absolute irreducibility of the residual dual makes its translation image full, and Nakayama gives
$$
                  x_b(G_{F_b})=T^*/p^b .
$$
Thus the affine action has full translation subgroup and the asserted size of the orbit. The fields $J_b$ are nested. In particular for $b\ge m$ its absolute subgroup annihilates $x_m$ as a cocycle, rather than merely as a cohomology class.

## Original rational classes and a constant central coefficient

Let $B_m$ be all rational ordinary $p^m$-Selmer classes with zero localization at $p$. It has type dominating (1), by the rational basis and the elementary generators of $\Sha[p^m]$ at their own precisions, followed by a single cyclic local condition as in R2826. In both cases the rank is two, and for large good $p$ the rational local Kummer group is cyclic: the first curve has rational two-torsion, the second rational three-torsion, so $p\nmid\#E(\mathbf F_p)$ by Hasse, and there is no formal $p$-torsion over $\mathbf Q_p$.

In the first case regard $B_m$ as classes with coefficient $T_m=T/p^m$. In the second restrict to the quadratic field and project to the chosen $T_m$. This is injective: prime-to-$p$ restriction identifies the rational classes with conjugation-invariant pairs, which are determined by their first component since the two CM factors are exchanged by conjugation. All these classes $y$ are unramified outside $S$ and locally zero at the finite members of $S$. For the CM case this includes *both* $p$-places, since their completions are $\mathbf Q_p$ and the original rational class is strict. The finite bad-place local Kummer groups vanish at all large coefficient primes. Moreover $H^0(k_v,T_m)=0$ at the finite $v\in S$ in the two cases: use the same absence of local $p$-torsion at the wild places, and fixed local torsion bounds at the others.

Now let $R_m=\mathbf Z/p^m$ be the **constant** coefficient and use its natural evaluation pairing $\langle\ ,\ \rangle:T_m^*\otimes T_m\to R_m$. Form
$$
  0\longrightarrow R_m\longrightarrow M_x\longrightarrow T_m
                  \longrightarrow0,\qquad
  g(z,t)=(z+\langle x_m(g),gt\rangle,gt).                            \tag{2}
$$
In either base field one has $H^2(G_{k,S},R_m)=0$ for all large $p$ and every $m$. Over $\mathbf Q$ the maximal abelian pro-$p$ quotient unramified outside $S$ is $\mathbf Z_p$ and restriction to wild inertia characters is an isomorphism onto $\operatorname{Hom}(1+p\mathbf Z_p,R_m)$. Over the fixed imaginary quadratic $k$ it is $\mathbf Z_p^2$, with restriction an isomorphism onto the two local principal-unit character groups at the two split $p$-places. These are direct class field theory statements: exclude prime divisors of the fixed class number, of the finite global units, and of $\#\kappa(v)^\times$ at the fixed old finite places. Then the full $p$-ray group is precisely the product of the local principal units at $p$ in the inverse limit. In setting 1 the rational units are also finite. Hence at precision $p$ the global $H^1$ with constant coefficients has dimension one or two, respectively. The global Euler characteristic with trivial coefficients ($H^0$ has dimension one) gives $H^2=0$ in both cases. Dévissage proves the finite-level assertion.

Consequently every $y\in B_m$ has an unrestricted global lift through (2), with ambiguity exactly $H^1(G_{k,S},R_m)$ since $H^0(k,T_m)=0$. We normalize it as follows. Locally a lift over $v\in S$ differs from a coboundary in $M_x$ by a constant-coefficient local character, since $y$ is locally zero. The class of this character is unique because $H^0(k_v,T_m)=0$. At fixed old places every such character is unramified for large $p$. At the place or places above $p$, take its restriction to local units. By the preceding class field theory isomorphism there is a **unique** global constant character with exactly these ramified parts. Subtract it from the lift. The resulting global class is canonical, additive in $y$, and locally represented at every finite member of $S$ by a coboundary plus an unramified constant character. It is unramified outside $S$ from the outset. Normalizations commute with reduction of integral or finite compatible inputs, by uniqueness. In particular imposing unramifiedness has consumed no generator of $B_m$.

Over $G_{J_b}$ the coefficient extension splits by the chosen origin. Restrict the normalized lift and project to the constant coordinate. At an old or wild place a local coboundary remains a coboundary after this restriction and projection, and the unramified constant correction stays unramified. At other places both the global classes and the extension are unramified. Thus there is a homomorphism
$$
          \Phi_{b,m}:B_m\longrightarrow
                 \operatorname{Hom}(\operatorname{Cl}(J_b),R_m).    \tag{3}
$$
Extra complete splitting at all places over a prescribed one $v\mid p$ follows if the unramified value of the normalized local constant character at that $v$ is zero. This imposes at most one cyclic condition on $B_m$. The kernel still dominates the whole type of $\Sha[p^m]$.

## Faithfulness and actual class quotients

Suppose that $\Phi_{b,m}(y)=0$. Over $F_b$ all coefficient actions are trivial and the associated class-two law on $(x_m,y,z)$ has central commutator
$$
          \langle x_m(g),y(h)\rangle-\langle x_m(h),y(g)\rangle .
$$
For $g,h\in G_{F_b}$ their commutator fixes the chosen origin at level $b$, since $x_b$ is additive there. Thus the displayed expression vanishes. For $h\in\ker(x_m|_{G_{F_b}})$, arbitrary $g$ and the full first translation imply $y(h)=0$. Hence $y|_{G_{F_b}}=f\circ x_m|_{G_{F_b}}$ via an equivariant additive map $f:T_m^*\to T_m$. A central unit scalar $\lambda$ with $\lambda^2-1$ a $p$-unit acts as $\lambda^{-1}$ on the source and $\lambda$ on the target. It follows that $f=0$ integrally at precision $p^m$. The scalar lemma also gives $H^1(\operatorname{Gal}(F_b/k),T_m)=0$, so $y=0$ globally. In the CM case injectivity of the initial projection gives its vanishing over $\mathbf Q$ as well. This proves (3) is faithful for every $b\ge m$.

Evaluation against the finite group of characters in (3) surjects from $\operatorname{Cl}(J_b)$ onto $\operatorname{Hom}(B_m,R_m)$: the annihilator of any proper image would be a nonzero element of $B_m$ evaluating to zero. This proves (1), including the stated ordinary class groups in pure prime-power relative degree. The same argument works for the extra local splitting condition. For $b'>b\ge m$, restriction of a fixed-depth normalized character from $J_b$ to $J_{b'}$ is exactly the character of (3) at $b'$; the corresponding evaluation quotients have the usual ideal norm transition. For integral strict marks, reduce one normalized lift to obtain compatible classes throughout the nested tower. Consequently $p^m$ divides the class number of $J_m$ unconditionally in both settings, even if all usual primary groups of the elliptic curve happen to be trivial. If the usual group has extra divisible corank $r$, at least $1+r$ independent full factors are present at every $m$.

The CM fields here are usually nonnormal over $k$; their normal closure has affine group $(\mathbf Z/p^b)\rtimes(\mathbf Z/p^b)^\times$. In particular a bound for a cyclic degree-$p$ extension of the fixed base obtained solely by counting its ramified primes does not compute the class group of these complement fields. An upper bound for the ordinary classes in (3) with enough control as $p$ varies remains additional arithmetic.

- [R1095, the inert full scalar division-field comparison](R1095-one-ordinary-division-field-class-group-recovers-every-truncated-usual-primary-group.md).
- [R2314, a one-sided ray group over a strict marked degree-$p$ field](R2314-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md).
- [R2826, elementary divisors of the strict usual subgroup](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2866, a geometric point marking with a twisted cyclotomic central coefficient](../notes/2026-12-13-the-complete-usual-group-in-a-class-field-of-one-twisted-division-point-and-a-totally-real-abelian-field.md).
