# R3178 — Primitive integral norms in any prescribed ordinary wild tower after one base change disjoint from the entire soluble closure

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-primitive-integral-norms-in-any-prescribed-ordinary-wild-tower-after-one-base-change-disjoint-from-the-entire-soluble-closure.md)。以下保留全部证明正文。

# Primitive integral norms in any prescribed ordinary wild tower after one base change disjoint from the entire soluble closure

Use the fixed $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, original rational basis $P_1,\ldots,P_r$ modulo torsion, fixed $m>0$, fixed number field $D\supset K$, and ordinary split primes $\mathcal S$ of the [primitive projective norm theorem](../notes/2026-12-13-a-common-procyclic-extension-carrying-primitive-regular-point-modules-from-every-original-rational-direction-at-all-ordinary-nonexceptional-primes.md). As there, finitely many primes and $a_p=\pm1$ are excluded. Prescribe **any** Galois extension
$$
                         A/D,\qquad \operatorname{Gal}(A/D)=
                          \Gamma=\prod_{p\in\mathcal S}\mathbf Z_p.
$$
In particular $A$ may be the compositum with $D$ of the actual pure wild anticyclotomic towers $K_{p,\infty}/K$ at these primes. In that case enlarge the fixed finite exceptional set to exclude prime divisors of $[D:K]$. Write $D^{\rm sol}$ for the union of finite soluble Galois extensions of $D$ in a fixed algebraic closure.

There is one algebraic extension $T/D$ with
$$
                          T\cap D^{\rm sol}=D                                         \tag{1}
$$
such that, for every finite intermediate field $A_0/D$ in $A$,
$$
                         mE(\mathbf Q)\subseteq \operatorname{Tr}_{TA_0/T}E(TA_0).     \tag{2}
$$
In particular $T$ is linearly disjoint from $D^{\rm sol}$ over $D$. Every finite soluble Galois $S/D$ satisfies $TS\cap S^{\rm sol}=S$. Consequently $E(S)_{\rm tors}=E(TS)_{\rm tors}$ and, for every integer $n\ge1$,
$$
             R\in E(TS),\quad nR\in E(S)\qquad\Longrightarrow\qquad R\in E(S).          \tag{3}
$$
All division fields of finite families of original point and Selmer cocycles retain their full Galois and translation groups after this base change.

For the degree-$p^e$ layer $A_{p,e}$ the integral traces in (2) admit representatives $R_i\in E(TA_{p,e})$ which generate a free copy
$$
                     ((\mathbf Z/p^h)[C_{p^e}])^r
                    \lhook\joinrel\longrightarrow E(TA_{p,e})/p^h
                              \qquad\text{for every }h\ge1.                           \tag{4}
$$
Each finite layer has a witness in a finite subfield $T_0$ of $T$ over $D$. For the actual $K_{p,\infty}$, **any** such finite witness with a single $p$-primitive original rational norm direction must have $p^{e-1}\mid[T_0:K]$. If the first primitive analytic orbit is nonzero then $p^e\mid[T_0:K]$. Thus the arithmetic degree loss in descending original native norms can grow at every step even though the base has no soluble subfield over $D$.

## The graph of the two towers and its exact soluble intersection

Let $M/D$ be the auxiliary projective division field from the primitive projective norm theorem, with $s$ nonisogenous non-CM representatives for all conjugates of the old marked curve. The integral product open image lets us remove a fixed finite set so that at the remaining study primes the entire product of common-determinant groups, jointly, occurs before projectivizing. Therefore $G=\operatorname{Gal}(M/D)$ contains the closed normal product of all $\mathrm{PSL}_2(\mathbf Z_p)^s$, with quotient exactly $\prod_{p\in\mathcal S} C_2$. The factors are the common determinant square classes. Each determinant-one projective factor is perfect. In particular (as proved in the cited result) this elementary 2-group is the maximal prosoluble quotient. Since $A/D$ is pro-odd-abelian, $M\cap A=D$ and $MA/D$ has group $G\times\Gamma$.

Identify the Tate lattices at $p$ with the units' ambient ring $\mathcal O$ of the unramified quadratic extension of $\mathbf Q_p$. In the diagonal nonsplit projective torus $\mathcal O^\times/\mathbf Z_p^\times$ across the $s$ representatives, let $H_p$ be the norm-one principal subgroup, isomorphic to $\mathbf Z_p$, and let $U_p$ be the complete 2-Sylow subgroup of the tame cyclic group of order $p+1$. Its order is $2^{v_2(p+1)}$. Both are represented by the same multipliers in each factor and belong to $G$ by the common-determinant open image. The determinant square class on the tame torus is nontrivial. Indeed the finite-field norm $\mathbf F_{p^2}^\times\to\mathbf F_p^\times$ is onto and scalar changes have square norm. Hence $U_p$ surjects onto the $p$th $C_2$ in the displayed quotient of $G$, including when $4\mid p+1$. The groups $U_p$ and $H_p$ commute. These actions are transported to each conjugate of the old curve by the fixed integral Tate isogenies.

Put $U=\prod U_p$, $H=\prod H_p$, and choose a factorwise topological isomorphism $\iota:H\to\Gamma$. In $G\times\Gamma$ let
$$
                     \Delta=\{(uh,\iota(h)):u\in U,\ h\in H\},\qquad
                     T=(MA)^\Delta .
$$
The maximal prosoluble quotient of $G\times\Gamma$ is $(\prod C_2)\times\Gamma$. The image of $\Delta$ there is the full product: $U$ covers the entire first factor independently and $H$ covers the second with trivial determinant square class. It follows that the restriction of $\operatorname{Gal}(\overline D/T)$ to **any** finite soluble Galois extension $V/D$ is surjective. In detail its restriction to the maximal soluble subfield of $MA$ is surjective by the construction, and its subgroup fixing $MA$ restricts onto $\operatorname{Gal}(V/(V\cap MA))$. This proves linear disjointness with $D^{\rm sol}$ and (1). For finite soluble Galois $S/D$, any finite soluble Galois extension of $S$ has soluble normal closure over $D$, by taking all conjugates above $S$. Linear disjointness and the equality of these complete Galois groups after base change imply $TS\cap S^{\rm sol}=S$. One also obtains linear disjointness over $S$ there.

The CM field is in $D$. Therefore the fields of $n$-torsion and of all $n$-division points of any fixed point of $E(S)$ are soluble Galois over $S$, independently of $n$, including even $n$. This gives (3). The affine representation of any finite family in $H^1(S,E[n])$ has soluble image, an abelian translation kernel over the abelian torsion quotient. Consequently its whole group, considered together with its torsion quotient and translation kernel, is unchanged over $TS$. This assertion concerns finite Galois and Kummer data; it does not assert that a genus-one torsor has the same set of points over the two fields.

## Genuine points in the native cyclic layers

Retain the original closed marked non-CM point $x$, its conjugates $x^\tau$, and $f_i$ with $\sum_\tau f_i(x^\tau)=mP_i$. For $b=e+1$, let the full direction set denote the cyclic subgroups of order $p^b$ of one marked conjugate. The nonsplit projective torus acts simply transitively on directions at each fixed depth through its finite quotient. In particular $U_p$ acts freely on the $p+1$ first directions and $H_p/p^eH_p$ acts simply transitively on every first direction's fiber of $p^e$ descendants. Choose one lift for each first direction **equivariantly for $U_p$** by choosing a lift per free $U_p$-orbit and transporting it. Sum the $p+1$ corresponding $f_i$-images into $W_{i,\tau}$.

Other prime coordinates act trivially on this sum, $U_p$ fixes it by construction, and $p^eH_p$ fixes each selected quotient. It is therefore fixed by $\Delta\cap (G\times\operatorname{Gal}(A/A_{p,e}))$, hence lies in $E(TA_{p,e})$. Its native trace, under the degree-$p^e$ cyclic group identified by $\iota$, sums the entire sphere exactly once. Thus
$$
                  \operatorname{Tr}_{TA_{p,e}/T}W_{i,\tau}
                               = S_{e+1}(a_p,p)\, f_i(x^\tau),
 \qquad S_{e+1}\equiv a_p^{e-1}(a_p^2-1)\ne0\bmod p .                \tag{5}
$$
The sphere recurrence and cusp normalization are given in the [mixed flag field calculation](../notes/2026-12-13-a-finite-index-subgroup-of-the-rational-mordell-weil-group-consists-of-actual-norms-from-every-mixed-flag-field-at-a-positive-density-of-ordinary-primes.md). Integral Bézout with $p^e$, then summation over $\tau$, proves each single-prime assertion (2). For a mixed native conductor of degree $n=\prod p^{e_p}$, the single-axis traces multiplied by $n/p^{e_p}$ are full traces from that mixed layer; these multipliers have gcd one. This proves (2). Compatible choices of $U_p$-equivariant lifts as $b$ grows also give the same ordinary trace-compatible classes in the $p$-completions as in the projective norm theorem.

The $mP_i$ are independent modulo $p$ over $TA_{p,e}$. Indeed $A_{p,e}/D$ is a $p$-extension and $E(D)[p]=0$ at these sufficiently large $p$, so $E(A_{p,e})[p]=0$ by the fixed-vector property of $p$-groups. If $pQ=P\in E(D)$ for $Q\in E(A_{p,e})$, then every conjugate difference of $Q$ is $p$-torsion, hence $Q\in E(D)$. Restriction from $\mathbf Q$ to $D$ preserves independence by the prime-to-$p$ degree, and (3) applies over $A_{p,e}$. Thus $E(TA_{p,e})[p]=0$ and all original generators are primitive even there. The map from the source in (4) taking its basis to the points in (2) is injective: its socle is generated by $p^{h-1}$ times the sums of the respective $C_{p^e}$-orbits, whose images $p^{h-1}mP_i$ are independent modulo $p^h$. Every nonzero submodule meets the socle.

## Finite witnesses and a lower bound on their necessary degrees

For the single-prime stage use the finite projective division field $M_{p,b}/D$ of the representatives, and take $T_0$ inside $M_{p,b}A_{p,e}$ fixed by the image of $\Delta$. This is a finite subfield of $T$ with $(M_{p,b}A_{p,e})^{U_p}=T_0A_{p,e}$, where $U_p$ denotes its finite image. The actual points used for (5) and the Bézout preimages already lie in this compositum. The proof of (4) remains valid before further base change. Taking composita gives finite witnesses for any finite collection of primes and depths. All these $T_0$ are linearly disjoint from every soluble Galois extension of $D$.

For the final lower bound take the native $A_{p,e}=DK_{p,e}$, and even allow arbitrary finite witness fields $T_0\supseteq D$ disjoint from $K_{p,e}$ over $K$. If $mP=\operatorname{Tr}_{T_0K_{p,e}/T_0} R$ for an original rational $P$ which is primitive modulo $p$ over $K$, transitivity yields
$$
              [T_0:K]mP
                   =\operatorname{Tr}_{K_{p,e}/K}
                        \operatorname{Tr}_{T_0K_{p,e}/K_{p,e}}R.                      \tag{6}
$$
By [integral stabilization of the original pure wild tower](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md), $E(K_{p,e})=E(K_{p,1})$ for $e\ge1$. The right side of (6) is divisible by $p^{e-1}$ in $E(K)$, forcing $p^{e-1}\mid[T_0:K]$. When the first primitive analytic orbit is nonzero, the same theorem gives $E(K_{p,e})=E(K)$, forcing $p^e\mid[T_0:K]$. Simultaneous witnesses obey the product of these prime-power divisibilities. In the borderline case $v_p([T_0:K])=e-1$ the first-layer trace contains a multiple prime to $p$ of each witnessed original direction, since $E(K)[p]=0$. Thus attaining the weaker bound for a primitive direction would itself force first-layer primitive analytic vanishing. Conditions (1)–(5) coexist with (6), and give no finite bound for the original usual primary Tate–Shafarevich group.
