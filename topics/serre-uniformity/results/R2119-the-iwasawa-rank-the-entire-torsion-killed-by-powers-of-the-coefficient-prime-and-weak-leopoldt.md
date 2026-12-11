# The Iwasawa rank, the entire torsion killed by powers of the coefficient prime, and weak Leopoldt

Use the projective tower of [the exact persistence theorem](R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group.md) for a sufficiently large actual non-CM exceptional pair $(E,p)$. Put
$$
  K_\infty=\bigcup_m K_m,\qquad U=\operatorname{Gal}(K_\infty/K_1),\qquad
  \Lambda=\mathbf Z_p[[U]],\quad R=\mathbf F_p[[U]],\quad n=p+1.
$$
Keep $r$ of [the full fine source](R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts.md), so the residual fine group $W_m$ has dimension $r a_m+O(s^2)$ with $s=p^{m-1}$, $a_m=[K_m:K_1]$. For an admissible receiver $t$ write $T=T_t$, $V_l=T/p^l$, $V_\infty=T\otimes\mathbf Q_p/\mathbf Z_p$, $M=V_1$. Use the actual localized Kummer Selmer groups $S_l(m)$. Set
$$
             \mathscr S=\varinjlim_{m,l} S_l(m),\qquad
             X=\mathscr S^\vee,
$$
using restriction and coefficient inclusion, with Pontryagin dual and contragredient action. Write $\Sigma$ for $p,t$, infinity and the denominator primes of $j(E)$, with all places above these primes understood over each field.

**Theorem.** For the relative natural density-one set of fixed $t$ in the exact persistence theorem the module $X$ is finitely generated over $\Lambda$ and
$$
 \begin{split}
                \operatorname{rank}_\Lambda X&=2n=[K_1:\mathbf Q],\\
                   \operatorname{rank}_R X/pX&=2n+r,\\
              X[p^\infty]=X[p]&\simeq \widehat S_1
                  =\varprojlim_{\rm cor}S_1(m).
 \end{split}                                                              \tag{1}
$$
In particular the last module is torsion-free of rank $r$ over $R$. We have weak Leopoldt
$$
                             H^2(G_{K_\infty,\Sigma},V_\infty)=0 .         \tag{2}
$$
More precisely the maps on $H^2(G_{K_\infty,\Sigma},V_l)$ induced by $V_l\hookrightarrow V_{l+1}$ are zero, and the duals of these groups are torsion-free of rank $r$ over $R$. The assertion on $X[p^\infty]$ concerns only elements killed by powers of $p$. We do not determine all $\Lambda$-torsion here.

## 1. The local condition above the coefficient prime in the direct limit

Take compatible completions $F_i$ at $p$ of the projective fields. The localized torsion with coefficients $V_\infty$ over $F_\infty=\bigcup_i F_i$ is finite. Indeed its $p$-rank is one by absence of $\mu_p$ over these fields and the rational subline. Otherwise it would contain a sequence of points $P_j$ of order $p^j$ with $pP_{j+1}=P_j$, by cyclicity of the finite truncations. Since $F_\infty/\mathbf Q_p$ is Galois, the orbit of $P_j$ under the local absolute Galois group has size at most $p^j$.

Over the fixed good-model field $\mathbf Q_p(p^{1/n})$ use the height-two dimension-one formal factor of [the residual model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). Its special fiber has no geometric $p$-power points. In an integral parameter with $v(p)=1$, the valuations $v_j$ of the $P_j$ are positive and tend to zero since
$$
                        v_j\ge\min(p^2 v_{j+1},v_{j+1}+1/n).
$$
For all sufficiently small positive input valuations the unit term of degree $p^2$ dominates uniquely in the multiplication series. Thus eventually $v_j=p^2 v_{j+1}$. The denominator of $v_j$ grows as a positive constant times $p^{2j}$, contradicting the upper bound $n p^j$ on the local ramification index obtained from the orbit size over the good-model field. This proves finiteness.

For fixed $i,l$, the local Kummer subgroup at height $l$ over $F_j$ corestricts to zero over $F_i$ for all sufficiently large $j$. Choose a level $a\ge i$ above which all this local torsion is already rational. Choose $b>a$ such that $[F_b:F_a]$ is divisible by the exponent of the torsion, possible since the local indices are unbounded powers of $p$ relative to $F_1$. By §2 of [the cyclic-path theorem](R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) the corestriction from sufficiently high $F_j$ to $F_b$ lands in the Kummer image of torsion. Corestriction to $F_a$ kills that image by the intervening degree. This proves the assertion, also uniformly over the extensions of each of the finitely many places at fixed $i$, by conjugacy.

By self-annihilation of the local Kummer conditions and the local Tate restriction-corestriction formula, **every** class at height $l$ over $F_i$ restricts into the Kummer subgroup over all sufficiently high $F_j$. We only use this local relaxation after passing up the tower.

## 2. Global dimensions with and without the local conditions

The tower above $K_1$ is unramified outside $\Sigma$. Away from $p$ and the denominator primes the potentially good inertia is of order prime to $p$ for large $p$, whereas the relative tower is pro-$p$. At the denominator primes the decomposition image is infinite by the cyclotomic ratio in Tate uniformization. At $t$ we use infinite-order projective Frobenius, which holds for our set of primes. Thus the total number of finite places above $\Sigma$ at level $m$ is $O_t(s^2)$: at each prime away from $p$ an infinite-order element in the decomposition group has order at least a fixed positive multiple of $s$ at large levels by the principal power rule. At $p$ the bound follows from §2 of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md).

Put $Y_m=H^1(G_{K_m,\Sigma},M)$ and $Y=\varinjlim_{\rm res}Y_m$. Let $W_m^\Sigma$ be the subgroup of $Y_m$ locally zero at $\Sigma$. It is $W_m$ with the additional vanishing at $t$ and the denominator primes. This costs $O_t(s^2)$ by the place count and the bounded local cohomology dimensions away from $p$. By Poitou–Tate and self-duality of $M$, the locally zero part of $H^2(G_{K_m,\Sigma},M)$ is dual to $W_m^\Sigma$. The remaining dimension is $O_t(s^2)$ by local duality and the same place count, since each local $H^2$ has dimension at most two. The global Euler characteristic is $-[K_m:\mathbf Q]=-2n a_m$ since these fields are totally imaginary and the module has dimension two. Thus
$$
                       \dim Y_m=(2n+r)a_m+O_t(s^2).                       \tag{3}
$$
We use the finite-module duality and Euler characteristic in Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapter I, §§4–5.

We record the rank of $Y^\vee$ without requiring a control theorem for Selmer conditions. Over $K_1$ use the cocycle construction in §1 of the full fine source with the finite set $\Sigma$ and coefficients $R_m\otimes M$. The space $Y_m$ is middle cohomology of a fixed three-term complex of finite free $R$-modules reduced to $R_m$: use global coboundaries followed by the generator relation matrix. Restriction on the complex is additive transfer on each coefficient. Indeed this is the natural orbit sum inclusion on the induced modules, giving restriction by evaluation at the identity on the smaller absolute subgroup. In generator coordinates it commutes with all fixed right matrix multiplications and hence with both differentials.

The direct limit of the regular terms under transfer is $C(U,\mathbf F_p)$, the locally constant functions with left regular action. Its dual is $R$ by the permutation pairings. Thus $Y^\vee$ is the middle homology of the corresponding finite free dual complex over $R$, with transpose and group inversion on the matrices. Its rank is $2n+r$ by (3), since each fixed matrix has finite-level rank equal to its rank over the fraction division ring times $a_m$ up to $O(s^2)$ as in §2 of the full fine source.

Let $\mathscr S_1=\varinjlim_{\rm res}S_1(m)\subset Y$. Its dual is finitely generated over $R$ as a quotient of $Y^\vee$. Its rank is also $2n+r$. Indeed impose on $Y_m$ zero local classes at $t$ and the denominator primes, at cost $O_t(s^2)$. The resulting classes belong after restriction to the height-one Selmer group upstairs by §1 and good reduction elsewhere. Their kernel on restriction to the infinite level has dimension at most three for large $m$: by inflation-restriction the kernel comes from characters of the principal group above level $m$ on the rational line $M^{G_{K_\infty}}$, and that group has three generators. Thus $\mathscr S_1$ contains at least $(2n+r)a_m-O_t(s^2)$ independent vectors fixed by the group above level $m$. For any finitely generated compact $R$-module of rank $d$ the corresponding coinvariant dimension is $d a_m+O(s^2)$ by taking a finite presentation and applying the fixed-matrix estimate. This proves the claim.

The natural map $\mathscr S_1\to\mathscr S[p]$ is surjective with kernel of dimension at most one. At each finite field this is the ordinary Kummer diagram after the limit in coefficient height: the map on the Tate–Shafarevich terms killed by $p$ is the identity and on the point quotient it is surjective with kernel the localised global $p$-primary torsion modulo $p$, of dimension at most one since $\mu_p$ is absent. Taking the limit in fields preserves the assertions. We obtain the second equality of (1).

## 3. The integral rank and the subgroup killed by powers of $p$

The Kummer exact sequence in the two limits expresses $\mathscr S$ as an extension of $A_\infty$ of the exact persistence theorem by a divisible group (the localized point terms tensored with $\mathbf Q_p/\mathbf Z_p$ in the field limit). The group $p A_\infty$ is divisible by that theorem. Hence $p\mathscr S$ is divisible too, since its map to $p A_\infty$ has divisible kernel equal to the full point term. Also $\mathscr S/p\mathscr S\simeq A_\infty/p A_\infty$. Duality and (2) of the exact persistence theorem give
$$
                              X[p^\infty]=X[p]\simeq\widehat S_1 .
$$
Here $X/X[p]$ is the dual of $p\mathscr S$ and is $p$-torsion-free.

For completeness $\Lambda$ is a noetherian domain with a division ring of fractions. One can use the ordered generator expansion of §1 of the original projective module with $\mathbf Z_p$ coefficients. Existence and uniqueness of the expansion follow by lifting the mod-$p$ expansion one digit at a time, since $\Lambda$ is $p$-torsion-free and $p$-adically complete. Give the three generator differences weight one and $p$ weight two. Their commutators have weight at least three in the word filtration: group commutators belong to the closed subgroup generated by $p$-th powers, and $(1+X)^p-1$ has weight at least three. Thus the graded is polynomial in the four symbols. Explicitly one reorders words modulo successively higher weight, since each interchange contributes errors of strictly greater weight. These expansions converge in the completed group algebra because on each finite quotient modulo a power of $p$ the ideal of $p$ and the augmentation is nilpotent. Uniqueness of ordered expansions then gives independence of the symbols. Lifting generators of graded ideals gives noetherianity on both sides, and the domain and common multiple arguments apply as over $R$.

Since $X/pX$ is finitely generated over $R$, lifts of generators generate $X$ over $\Lambda$. Indeed their span is compact, and a compact abelian pro-$p$ quotient equal to its own $p$-multiple is zero. For $Z=X/X[p]$, reduction gives an exact sequence
$$
                       0\to X[p]\to X/pX\to Z/pZ\to0
$$
since $Z$ is $p$-torsion-free. Thus $Z/pZ$ has rank $2n$ over $R$. A finitely generated $p$-torsion-free $\Lambda$-module has rank equal to this residual rank. In fact lifts of independent rows modulo $p$ remain independent by dividing any relation by its common power of $p$ and reducing. Applying this lower bound both to the module and to the kernel of a finite free presentation gives equality, since the presentation sequence stays exact after reduction by $p$-torsion-freeness. As $X[p]$ has integral rank zero this proves (1).

## 4. The second cohomology in the projective extension

At every finite place of $\Sigma$ the local degrees in the tower are unbounded with relative $p$-power degrees. For each fixed $l$ the local invariant subgroups of $V_l$ eventually stabilize. Corestriction on these invariants from sufficiently high levels to a fixed lower one vanishes by multiplication by the intervening degree after stabilization. Thus the restriction limit of the local second cohomology groups with coefficients $V_l$ vanishes by local duality. The same argument applies to the finite direct sums over all places above $\Sigma$ by conjugacy.

Use continuity of Galois cohomology over the increasing fields and Poitou–Tate for the locally zero degree-two classes. It gives
$$
        H^2(G_{K_\infty,\Sigma},V_l)^\vee
                \simeq\varprojlim_{\rm cor} W_{l,m}^\Sigma,\qquad
        W_{l,m}^\Sigma=\ker\left(
         H^1(G_{K_m,\Sigma},V_l)\longrightarrow
                              \bigoplus_{v\mid\Sigma} H^1(K_{m,v},V_l)
                                 \right).
$$
The right side embeds into $\widehat S_l$ since away from $\Sigma$ the unramified classes satisfy the Kummer conditions. It has rank $r$ over $R$. Indeed by §1 the compatible Selmer classes already have zero image locally at $p$, and away from $p$ the localization at the remaining primes factors through modules of $R$-rank zero. To verify the latter assertion for fixed $l$, use the inverse limit under corestriction of the direct sums of the finite local cohomology groups. Over each prime of $K_1$ in question, the inverse limit of the groups at one compatible place is finite since their orders are uniformly bounded by local duality and the Euler characteristic at residue characteristic different from $p$. The full inverse limit is the completed induction of this finite module from the decomposition subgroup, as verified below. Its generators are killed by nonzero elements from the group algebra of this infinite subgroup. For the image of $\widehat S_l$, which is killed by $p$ by (1), one uses the same induction on the subgroup killed by $p$, giving rank zero over $R$.

Here are details of the induction assertion. Write $H\subset U$ for the decomposition subgroup and $U_i$ for the kernel of projection to $\Gamma_i$. Let $L_i$ be the local cohomology group at the chosen level-$i$ place. The finite direct sum at level $i$ is the induction of $L_i$ from $H U_i/U_i$, with transition given by local corestriction on the chosen coordinates and summation over coinciding places after projection. For the inverse limit one may independently vary the coset level $i$ and the coefficient level $j$ by using the completed tensor product
$$
                \mathbf Z_p[[U]]\ \widehat\otimes_{\mathbf Z_p[[H]]}
                                      \varprojlim_j L_j .
$$
Indeed at the two finite indices take $\mathbf Z_p[\Gamma_i]\otimes_{\mathbf Z_p[[H]]}L_j$. On the diagonal these are the indicated induced groups, and the diagonal is cofinal. For fixed $i$, replacing $L_j$ by its stable image from above leaves the inverse limit unchanged. Those images are eventually isomorphic by bounded order, and equal to the projections of $L=\varprojlim L_j$. Thus for $i$ large enough that $H\cap U_i$ acts trivially on the finite $L$, the limit in $j$ is the ordinary induction of $L$ at level $i$. Taking the subgroup killed by $p$ commutes with these inductions and inverse limits. The resulting module is generated over $R$ by the finite $L[p]$, killed on those generators by $g-1$ for some nonidentity $g\in H$ acting trivially on $L$. This proves the rank assertion.

In particular the dual second cohomology is torsion-free over $R$ as a submodule of $\widehat S_l$. The dual of coefficient inclusion at successive heights is induced by projection on the displayed inverse limits. By (1) it is zero even on the ambient $\widehat S_{l+1}$. This proves the asserted zero transition on second cohomology, and the direct limit over $l$ gives (2).
