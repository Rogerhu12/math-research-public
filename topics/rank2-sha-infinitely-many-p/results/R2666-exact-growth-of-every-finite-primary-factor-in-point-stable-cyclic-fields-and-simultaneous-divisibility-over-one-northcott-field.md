# R2666 — Exact growth of every finite primary factor in point-stable cyclic fields and simultaneous divisibility over one Northcott field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-growth-of-every-finite-primary-factor-in-point-stable-cyclic-fields-and-simultaneous-divisibility-over-one-northcott-field.md)。以下保留全部证明正文。

# Exact growth of every finite primary factor in point-stable cyclic fields and simultaneous divisibility over one Northcott field

Fix the curve of R2
$$
 E:\quad y^2+y=x^3+x^2-2x .
$$
The two points $(0,0),(1,0)$ are independent by R2. Its invariants $c_4=112$ and $\Delta=389$ give a nonintegral $j$, so $E$ has no complex multiplication. Everything below works for any fixed non-CM elliptic curve over $\mathbb Q$. Let $\mathcal P$ consist of the primes $p\ge5$ for which the mod-$p$ image of the curve over $\mathbb Q$ is $\mathrm{GL}_2(\mathbb F_p)$. This set is cofinite by Serre's open image theorem. All the primary groups in this note are the usual everywhere locally soluble groups.

## Statements

Let $p\in\mathcal P$, and let $K/\mathbb Q$ be a finite extension whose normal closure is solvable. Write
$$
 S(K)=\Sha(E/K)[p^\infty],\qquad
 D(K)=S(K)_{\rm div},\qquad
 U(K)=S(K)/D(K).
$$
The $p$-primary group $S(K)$ is cofinitely generated, and $U(K)$ is finite. Put $d=\operatorname{corank}D(K)$, write the positive elementary-divisor exponents of $U(K)$ as $e_1,\ldots,e_f$, with multiplicities, and set $a=\dim_{\mathbb F_p}S(K)[p]=d+f$. Empty lists are allowed.

**Finite cyclic theorem.** Given any $n\ge1$ and any finite set of places of $K$, there are infinitely many cyclic extensions $L/K$ of degree $p^n$, split completely at the prescribed places, having the following properties at every intermediate field $L_i$ of degree $p^i$.

1. $E(L_i)=E(K)$ and restriction identifies the full usual $\operatorname{Sel}_p(E/K)$ with $\operatorname{Sel}_p(E/L_i)$. It also identifies $S(K)[p]$ with $S(L_i)[p]$.
2. Restriction embeds the entire $S(K)$ into $S(L_i)$ with image $p^i S(L_i)$. It identifies the two maximal divisible subgroups. The norm $S(L_i)\to S(K)$ is onto.
3. The finite reduction $U(L_i)$ has precisely the elementary divisors $p^{e_j+i}$ for $1\le j\le f$. In particular
   $$
      \frac{|U(L_i)|}{|U(K)|}=p^{if},\qquad
      S(L_i)/\operatorname{res} S(K)
         \simeq(\mathbb Z/p^i)^f .
   $$
   Thus a whole finite cyclic factor acquires exactly $i$ powers of $p$, including when $D(K)$ is nonzero. No finiteness assumption on $S(K)$ enters the statements.

**One-prime infinite tower.** Over $\mathbb Q$ and for each $p\in\mathcal P$ one can build an ascending tower of cyclic degree-$p$ steps with union $M_p$ such that $E(M_p)=E(\mathbb Q)$ and
$$
 \Sha(E/M_p)[p^\infty]\simeq
    (\mathbb Q_p/\mathbb Z_p)^{\,\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p]} .
$$
The restriction of the entire base group is injective. The finite-stage formulas in 1–3 hold with $i$ the number of steps. The tower need not be Galois over $\mathbb Q$. A single arbitrarily long finite string can instead be taken cyclic over its bottom as in the finite theorem.

**One common field.** There is one infinite totally real algebraic extension $M/\mathbb Q$, the union of number fields with solvable normal closures, with all of the following properties.

- $E(M)=E(\mathbb Q)$.
- For every $p\in\mathcal P$, the group $\Sha(E/M)[p^\infty]$ is divisible and restriction from $\Sha(E/\mathbb Q)[p^\infty]$ is injective. Its corank is at least $\dim_{\mathbb F_p}\Sha(E/\mathbb Q)[p]$ and at most countably infinite.
- $M$ has the Northcott property for the absolute logarithmic Weil height. At every finite rational prime $v$, every completion of $M$ above $v$ is a finite extension of $\mathbb Q_v$. For any given $v$ the local degrees have a common bound; the bound may depend on $v$.

The last two field properties can also be required of $M_p$. The exact corank formula concerns the single-prime tower. In the common field, steps of degree prime to $p$ can introduce additional $p$-primary classes.

## The residual hypotheses after solvable base change

Put $V=E[p]$. If $K^{\rm nor}/\mathbb Q$ is solvable, the residual image over $K^{\rm nor}$ is normal in $\mathrm{GL}_2(\mathbb F_p)$ with solvable quotient. Since $\mathrm{SL}_2(\mathbb F_p)$ is perfect for $p\ge5$, its image in that solvable quotient is trivial. Consequently the image over $K$ contains $\mathrm{SL}_2(\mathbb F_p)$. In particular $E(K)[p]=0$. All normal closures encountered in a finite tower of cyclic steps are solvable: after passage to the normal closure of the preceding field, the compositum of the finitely many conjugate cyclic extensions is abelian over that normal closure.

We use Mazur and Rubin, *Diophantine stability*, §§6–9, with the principal polarization, endomorphism ring $\mathbb Z$, and $\lambda=\lambda^\dagger=p$. Their hypotheses (H.1) and (H.2) are immediate. The natural $\mathrm{SL}_2$-module is irreducible, giving (H.3). The central scalar $-I$ kills the group cohomology $H^1(\operatorname{im}\rho,V)$, since it acts invertibly by its difference from $1$ on $V$, giving (H.4). By the Weil pairing the image over $K(\mu_p)$ is exactly $\mathrm{SL}_2$, which has no quotient of order $p$, giving (H.5). The matrices $-I$ and a nonidentity unipotent element in $\mathrm{SL}_2$ have respectively zero- and one-dimensional coinvariant space, giving (H.6) and (H.7). This argument is uniform in the successive fields; it imposes no uniform bound on how large the finite solvable extension $K$ may be.

## Arithmetic choice of each cyclic string

Let $s=\dim_{\mathbb F_p}\operatorname{Sel}_p(E/K)$. Include in the specified splitting set all places over $p$, all bad places, and the auxiliary places required in Mazur–Rubin Definition 9.9. Apply their Proposition 9.17(i) with $t=s$ and with the prescribed exponent $n$. It gives $s$ critical primes $T$ for which imposing the zero local condition annihilates the old Selmer group. At a critical prime $v$ the usual local space is $H^1_{\rm ur}(K_v,V)$ of dimension one. Thus evaluation is an isomorphism
$$
 \operatorname{Sel}_p(E/K)
    \ \xrightarrow{\ \sim\ }\ \bigoplus_{v\in T}H^1_{\rm ur}(K_v,V).
 \tag{1}
$$
Include two silent primes of different residue characteristics in $T_0$ and use their Lemma 9.15 and the proof of their Theorem 9.21. There are infinitely many degree-$p^n$ cyclic fields $L$ totally ramified at the chosen critical and silent primes, split at the specified places, and unramified elsewhere. Here the collection of silent primes may vary with $L$. At a silent prime the Frobenius on $V$ has no invariant vector and the norm of the prime is $1\bmod p$; the full local $H^1$ is zero. At each of these $L$ the theorem's proof gives the integral equality $E(L)=E(K)$. In brief, relative Selmer vanishing gives equal ranks, and a new point with a prime multiple in $E(K)$ would generate a nontrivial intermediate field ramified at the two silent primes of distinct residue characteristics. Good reduction makes the division torsor unramified at at least one of them. This proves the point equality at all intermediate fields.

To record exactly what vanishes, let $K=L_0\subset L_1\subset\cdots\subset L_n=L$, and let
$$
 B_i=\operatorname{Res}_{L_i/L_{i-1}}E,\qquad
 C_i=\ker\big(B_i\xrightarrow{\operatorname{Tr}}E\big).
$$
The kernel is connected, as is clear after geometric base change. By Mazur–Rubin Definition 6.1 the restriction of scalars of $C_i$ from $L_{i-1}$ to $K$ is precisely their faithful twist $A_{L_i}$. Lemma 9.16 and Proposition 9.17(ii) give vanishing of the relative Selmer group for every $L_i/K$, and Lemma 8.4 identifies it with the classical Selmer group of the prime element $1-\zeta_{p^i}$ on $A_{L_i}$. The coefficient ring here is $\mathbb Z[\zeta_{p^i}]$, with $p$ a unit times $(1-\zeta_{p^i})^{\varphi(p^i)}$. The Kummer exact sequence gives vanishing of both the quotient of the rational points by this prime element and the locally trivial group killed by it. Iteration gives vanishing of the point quotient by $p$ and of the entire $p$-primary locally trivial group. Kummer and Shapiro, including the local Shapiro identifications, therefore give
$$
 \operatorname{Sel}_p(C_i/L_{i-1})=0,\qquad
 \Sha(C_i/L_{i-1})[p^\infty]=0 .
 \tag{2}
$$
In particular, this is an assertion on the actual adjacent trace kernel at every layer, even though the fields and all the entrance local evaluations were chosen over $K$.

## Adjacent-layer control of the full usual groups

Write $F=L_{i-1}, F'=L_i$, let $g$ generate $\operatorname{Gal}(F'/F)$, and put $B=B_i,C=C_i$. On $B$ the endomorphism $g-1$ factors through $C$. By functoriality of the usual Kummer conditions and (2), it vanishes on $\operatorname{Sel}_p(B/F)$ and on $\Sha(B/F)[p^\infty]$. Shapiro identifies these with the groups over $F'$. Thus the adjacent cyclic group acts trivially on both.

Since $V(F')=0$, global inflation–restriction identifies $H^1(F,V)$ with $H^1(F',V)^{\operatorname{Gal}(F'/F)}$. At a prime unramified in $F'/F$ of good residue characteristic different from $p$, a class whose restriction is unramified was unramified already, since the inertia group has not changed. At split primes the local condition is unchanged. Over each original ramified prime the residual module and Frobenius stay the same at every level, since reduction is good and the extension is totally ramified with residue degree one. The silent primes therefore still have local $H^1=0$ by unramified cohomology and local duality. Thus any invariant Selmer class comes from the usual group over $F$ with conditions relaxed at the primes over $T$.

The finite local conditions at these critical primes are still one-dimensional. On their unramified classes restriction from $K_v$ is the identity under the residue-field identifications. Inductively suppose the usual Selmer group over $F$ is the restriction of the one over $K$; this holds initially. Then (1) identifies evaluation over $F$ with the direct sum of these finite local conditions. The relaxed group is the usual group: by global reciprocity, the singular local residues of a relaxed class annihilate the image of evaluation of the usual dual Selmer group. Here the dual is the same elliptic Selmer group, with local quotients perfectly dual to the finite local spaces. Evaluation is surjective so every residue vanishes. Therefore all classes over $F'$ come by restriction from the usual Selmer group over $F$, and restriction is an isomorphism. Kummer and $E(F')=E(F)$ give an isomorphism on $\Sha[p]$. This proves assertion 1 by induction.

Now abbreviate $S=S(F)$, $S'=S(F')$; use $r,c$ for restriction and corestriction. Since $r$ is an isomorphism on $p$-torsion and its source is $p$-primary, $r$ is injective. Both divisible coranks agree. Indeed the diagonal and trace-kernel inclusion give an isogeny $E\times C\to B$ over $F$. An isogeny induces an isomorphism of rational Tate modules of the corresponding usual $\Sha$ groups, since there is a reverse isogeny whose compositions are an integer multiplication. Now apply (2) and Shapiro. An inclusion of divisible $p$-groups of equal finite corank is surjective: the image is an injective abelian group and hence a direct summand, whose complement has corank zero and is divisible. Thus $rD(F)=D(F')$, and $r$ induces an inclusion on the finite reductions $U(F)\to U(F')$.

The ordinary Cassels–Tate pairing on each finite reduction is perfect. The maps induced by $r$ and $c$ are adjoint. This follows also by using the principal polarizations on $E$ and its restriction of scalars, under which the diagonal and trace are dual. It follows that $c$ is onto on the finite reductions. It is onto on the divisible group as well, since $cr=p$ and multiplication by $p$ on a divisible group is surjective. Hence $c:S'\to S$ is onto. The opposite composite is the sum of the adjacent group actions, and each of them acts as the identity by the trace-kernel argument. Consequently
$$
 rc=p,\qquad rS=pS',\qquad \ker c=S'[p].
 \tag{3}
$$
In the finite reductions this identifies $U(F)$ with $pU(F')$. The two reductions have the same number of nonzero cyclic factors: this is $\dim S[p]-d$, preserved by 1 and by equality of the divisible coranks. Hence $U(F')$ has exactly the old exponents increased by one; there are no further factors of order $p$. This proves 2 and 3 by iteration. The composite restriction followed in the opposite order by composite corestriction still satisfies $r_{0i}c_{i0}=p^i$ by iterating (3) from the inside. This identity makes no assertion on the individual actions of the full degree-$p^i$ group beyond the adjacent calculation.

For clarity, this also computes every finite-level Selmer order. Write $R=\operatorname{rank}E(K)$. The Kummer sequence for the direct-limit Selmer group has divisible kernel $E(L_i)\otimes\mathbb Q_p/\mathbb Z_p$, so splits abstractly, and $E(L_i)[p]=0$ identifies its $p^m$-torsion with the classical $\operatorname{Sel}_{p^m}(E/L_i)$. Therefore for $m\ge1$
$$
 \log_p|\operatorname{Sel}_{p^m}(E/L_i)|
      =m(R+d)+\sum_{j=1}^f\min(m,e_j+i).
 \tag{4}
$$
In particular if $m\le i+1$ this Selmer group is free over $\mathbb Z/p^m$ of rank $R+a$. Both old finite and old divisible directions contribute a full cyclic summand at these depths.

## Infinite fields, local solubility and heights

For an ascending sequence of number fields $F_j$ and its algebraic union $F_\infty$, use local solubility at each completion of $F_\infty$. The ordinary group is
$$
 \Sha(E/F_\infty)=\varinjlim_j\Sha(E/F_j).
 \tag{5}
$$
Here are the local details. Torsors and any fixed rational point on them descend to finite stages when defined over the algebraic union, by finite presentation. A torsor representing a class over the union thus descends as a torsor to some $F_j$. Outside a finite set of places of $F_j$ its smooth proper good model has fibers which are torsors of an elliptic curve over a finite field, so it already has local points by Lang's theorem and Hensel's lemma. Fix one of the remaining places $v$. For any place $w$ over $v$ in $F_\infty$, the directed union of the finite completions along $w$ is henselian and dense in the completion at $w$. Smooth local coordinates and Hensel's lemma approximate any point of the latter by a point over the former; its finite collection of coordinates belongs to a finite completion. Existence of this point applies to a whole cylinder in the inverse limit of finite sets of places above $v$. Compactness gives a finite subcover, hence one stage at which local points exist at every place over $v$. Take a common stage for the finitely many exceptional $v$. This gives surjectivity in (5); injectivity follows by descending a trivializing point. The primary version follows by passing to primary torsion in the filtered colimit, or by descending also the equation $p^m x=0$.

For a single $p$, take one of the degree-$p$ fields at each step. The solvable base-change verification applies at every stage. Equations (3) and (5) give an injective direct system in which every element becomes $p$-divisible in the next group. Its union is divisible and its $p$-torsion has dimension exactly $a$ since the transition maps on $p$-torsion are isomorphisms. Classification of divisible abelian groups proves the formula for $M_p$.

For a common field, schedule the countably many primes of $\mathcal P$ in a sequence in which each occurs infinitely often. At stage $j$ apply the degree-$\ell$ theorem with the scheduled prime $\ell$ and bottom the current field $F_j$. For each $p\in\mathcal P$, restriction at steps of degree $p$ is injective on the entire $p$-primary by (3); at steps of degree $\ell\ne p$ it is split injective by $\ell^{-1}\operatorname{cor}$. A class at any finite stage therefore persists, and its image at the next $p$ step is a multiple of $p$. Equation (5) proves simultaneous divisibility for the whole usual groups. Finite-stage groups are countable and there are only countably many stages. The lower bound on corank follows from the injection on the original $p$-torsion. All point groups at the finite stages equal $E(\mathbb Q)$, so the same equality holds at the union.

During either construction, at the $j$-th choice require complete splitting at every place of the current field above the first $j$ rational primes. Fixing a rational prime now gives a finite stage beyond which its completions never grow. Odd cyclic degrees preserve total reality from $\mathbb Q$. Finally fix the usual absolute logarithmic Weil height $h$ on algebraic numbers. For the candidate base $F_j$ and prime degree $\ell$, only finitely many algebraic numbers $\alpha$ have $[\mathbb Q(\alpha):\mathbb Q]\le\ell[F_j:\mathbb Q]$ and $h(\alpha)\le j$, by Northcott's theorem. A candidate extension $F'/F_j$ containing one of them outside $F_j$ must be $F_j(\alpha)$, because $[F':F_j]=\ell$. Only finitely many candidate fields are excluded, and the arithmetic construction supplied infinitely many even after the finite splitting prescriptions. Choose a remaining field. For each fixed height bound all elements of the union meeting it then belong to one finite stage, which contains only finitely many of that height. This proves the Northcott assertions.

## Relation to the fixed-curve question

Mazur–Rubin supply the cyclic extensions, relative Selmer vanishing and equality of points. The further conclusions here compute the usual groups over those extensions via (1)–(3). R2662 gave a distinct example at the single auxiliary prime $3$ in a CM elementary tower, where new mod-$3$ classes accumulate and the divisible group at the union has countably infinite corank. In the single-prime construction here the mod-$p$ group is fixed once and for all. The result applies to all sufficiently large actual study primes on the same non-CM curve. It allows arbitrary $d$ in the finite-stage formulas. Proving $d=0$ for infinitely many $p$ over $\mathbb Q$ remains the missing step. In particular the common-field divisibility and its Northcott property alone do not give such a conclusion.

Primary sources: B. Mazur and K. Rubin, [*Diophantine stability*](https://arxiv.org/abs/1503.04642), Definition 6.1, Lemmas 8.4, 9.15–9.16, Proposition 9.17 and the proof of Theorem 9.21; J.-P. Serre, [*Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf); B. Poonen and M. Stoll, [*The Cassels–Tate pairing on polarized abelian varieties*](https://doi.org/10.2307/121064); and J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I, §6. R2 supplies the elementary rational-point certificate for the displayed curve.
