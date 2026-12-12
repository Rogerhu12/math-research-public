# R2217 — Exact horizontal truncation of the usual primary groups in one two-generator anticyclotomic field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-horizontal-truncation-of-the-usual-primary-groups-in-one-two-generator-anticyclotomic-field.md)。以下保留全部证明正文。

# Exact horizontal truncation of the usual primary groups in one two-generator anticyclotomic field

In R2214 the ramification condition means **disjoint sets of ramified finite places, with no claim that these sets are finite in cardinality**.

Put $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $C(k,L)=\ker(H^1(k,E)\to H^1(L,E))$. Let $\mathcal P$ be any set of sufficiently large good rational primes split in $K$. Independently choose a finite positive integer $b(p)$ at each $p\in\mathcal P$. There is an algebraic extension $B/\mathbf Q$, real for one chosen embedding, with
$$
 C(\mathbf Q,B)
     =\bigoplus_{p\in\mathcal P}\Sha(E/\mathbf Q)[p^{b(p)}].
                                                               \tag{1}
$$
The equality is for the full Weil–Châtelet restriction kernel. In particular the $p$-primary kernel is finite for **every** rational prime, including when the original full usual $p$-primary group has positive divisible corank. There is no bound on the function $b(p)$ in (1). More generally one may prescribe, in place of each displayed truncation, a finite subgroup $D_p$ of the usual group whose positive elementary divisors occur in pairs at each exponent. The kernel is then exactly $\bigoplus D_p$.

The field $U=KB$ is abelian over $K$ with at most two topological generators, and complex conjugation acts by inversion. The field $B$ is fixed by this single complex conjugation. Every included prime has a finite primary degree in $U/K$, and primes away from the designated set have zero primary degree. Both $B$ and its normal cover $U$ may have the Northcott property with any prescribed succession of logarithmic height gaps between distinct finite normal stages. The full degree and local ramification assertions concern the distinct nontrivial components; omitted or zero subgroups need no component.

There is also a simultaneous extraction of the divisible parts. For each $p\in\mathcal P$ take $b(p)$ large enough to kill the finite reduced quotient of $\Sha(E/\mathbf Q)[p^\infty]$ by multiplication by $p^{b(p)}$. Then
$$
  \operatorname{res}_B\Sha(E/\mathbf Q)[p^\infty]
       \ \xrightarrow{\ \sim\ }\ \Sha(E/\mathbf Q)[p^\infty]_{\rm div},
  \qquad \operatorname{res}_B x\longmapsto p^{b(p)}x .          \tag{2}
$$
This choice uses existence of the finite reduced quotients, without a claim of effective knowledge of their exponents. In (1) the kernels are finite at every prime by construction. Equation (2) retains the possible genuine divisible part as an image at each original prime.

## Coprime composita and one reflection

By the paired elementary-divisor theorem [R2201](../notes/2026-12-12-optimal-capitulation-for-paired-mixed-elementary-divisors-by-frozen-tame-axes.md), for each $p$ with nonzero prescribed packet $D_p$ we may choose $U_p/K$ with group $G_p=(\mathbf Z/p^{M_p})^2$, where $p^{M_p}$ is the maximal order in $D_p$. It is anticyclotomic, tame, and split over $K$ at $p$ and the specified bad places. For a chosen complex conjugation $c$ in the absolute group, its restriction is a reflection. All the reflections in this odd-order generalized dihedral group are conjugate, so R2201's equality is valid for $B_p=U_p^{\langle c\rangle}$ with the same global rational packet:
$$
                         C(\mathbf Q,B_p)=D_p.                    \tag{3}
$$
Conjugating the point field does not change which rational classes it splits. R2201 also verifies the paired elementary-divisor hypothesis for the entire group $\Sha[p^{b(p)}]$ of this curve at the sufficiently large split primes in question, including the divisible group's finite truncation.

For finite $J\subset\mathcal P$ take $U_J=\prod_{p\in J}U_p$ (a field compositum) and $B_J=\prod_{p\in J}B_p$. Ignore trivial factors. The orders of the $G_p$ are pairwise coprime, so over $K$ the groups form their full direct product. $KB_J=U_J$, and $c$ fixes $B_J$. As $K$ is imaginary quadratic, $[U_J:B_J]=2$, and therefore
$$
 B_J=U_J^{\langle c\rangle},\qquad [B_J:\mathbf Q]=\prod_{p\in J}|G_p|.
$$
Set $U=\bigcup_J U_J$ and $B=\bigcup_J B_J$. Then $\operatorname{Gal}(U/K)=\prod_p G_p$ and $B=U^{\langle c\rangle}$. Two elements obtained from pairs of generators on the components topologically generate: they surject on each finite product by the Chinese remainder theorem.

Suppose $x\in H^1(\mathbf Q,E)[p^\infty]$ dies over $B$. A point on its torsor is already defined over a finite $B_J$. If $p$ is unselected, or has zero packet, $[B_J:\mathbf Q]$ is prime to $p$, so $x=0$ by transfer. Otherwise enlarge $J$ to include $p$. The degree $[B_J:B_p]$ is prime to $p$; hence $x$ already restricts trivially to $B_p$. Equation (3) proves the claim on this component, and the converse holds by inclusion of fields. All Weil–Châtelet classes have finite order, since a closed point gives a finite splitting extension. This proves (1) and its packet variant. Likewise the kernel over any finite subproduct consists of the prescribed packets of its component primes. No rank claim about mixed-character Mordell–Weil contributions from the different primes is needed here.

Selmer cofiniteness gives $\Sha[p^\infty]/\Sha[p^\infty]_{\rm div}$ finite. For the choices in (2), multiplication by $p^{b(p)}$ has image precisely the divisible subgroup: it contains that subgroup by divisibility and has zero projection to the finite quotient. Its kernel coincides with restriction by (1), giving the asserted canonical isomorphism.

## Height gaps on the anticyclotomic side

In R2201 every conductor prime is chosen by a Chebotarev condition away from an arbitrary finite exclusion. Choose all conductor primes of each new $U_p$ larger than a prescribed bound and away from the old components' ramification. Their inertia groups generate $G_p$: the quotient by their span is everywhere unramified and abelian over $K$, and $K$ has class number one. This also follows from the specified generating inertia labels in the construction. The old finite $W/K$ is unramified at these primes, and $\operatorname{Gal}(WU_p/W)=G_p$ by coprime degrees. The inertia above them continues to generate $G_p$ after this unramified base change. Locally the inertia group is preserved under finite unramified base change, even if the unramified part of the decomposition field changes. Consequently every nontrivial intermediate extension of $WU_p/W$ is ramified at a prime above one of the new conductors. For $\alpha\in WU_p\setminus W$, let $l=W(\alpha)$ and $e=[l:W]\le p^{2M_p}$. The norm to $\mathbf Q$ of its relative discriminant is at least the smallest new rational conductor prime. The relative Silverman bound in [R2211](../notes/2026-12-12-a-common-northcott-field-for-the-integral-detection-of-all-elliptic-weil-chatelet-classes.md) now gives any specified lower bound on $h(\alpha)$ by increasing the conductor cutoff in advance. Induction over a countable enumeration and Northcott's theorem in a finite stage prove the height assertions. The auxiliary choices here keep (3) unchanged.

## Descending the mixed-point calculation to nonnormal point fields

We give an additional construction covering inert primes as well, without relying on an angular capitulation theorem. In the notation of [R2214](../notes/2026-12-12-the-entire-usual-tate-shafarevich-group-as-the-torsion-of-a-single-quotient-of-mordell-weil-groups.md), take independent normal fields $U,V$ with $E(UV)_{\rm tors}=E(\mathbf Q)_{\rm tors}$ of odd order, and $\operatorname{Gal}(U/\mathbf Q)$ with pro-$2$ abelianization. Let $L\subset U$, $M\subset V$ be any intermediate fields, possibly infinite and nonnormal. Then
$$
 \left(E(LM)/(E(L)+E(M))\right)_{\rm tors}
             \ \simeq\ C(\mathbf Q,L)\cap C(\mathbf Q,M).           \tag{4}
$$
For $nR\in E(L)+E(M)$ with $R\in E(LM)$, the mixed differences in $UV$ vanish by R2214's argument. Its associated cocycle $c(\sigma)=(\sigma-1)R$ from the first normal group to $E(U)$ vanishes identically on $\operatorname{Gal}(U/L)$, because that subgroup acts trivially on $LM$. On the absolute group of $M$ the inflated cocycle is the coboundary of $R$, since its second coordinate fixes $M$. If this cocycle is a global coboundary of $P$, then $P\in E(L)$ by its vanishing on the absolute group of $L$, and $R-P\in E(M)$ by the second trivialization. This proves well-definedness and injectivity.

Conversely take a class split on both point fields. Choose a global cocycle representative identically zero on the absolute group of $L$ by subtracting a coboundary there. Since $U$ is Galois over $\mathbf Q$ and contains $L$, that representative factors through $\operatorname{Gal}(U/\mathbf Q)$ with values in $E(U)$. Its restriction to the absolute group of $M$ is the coboundary of a point $R$. It vanishes on the absolute group of $UM$, so $R\in E(UM)$, and it vanishes also on the copy of $\operatorname{Gal}(U/L)$ acting trivially on $M$, putting $R$ in $E(LM)$. If the original class is killed by $n$, the cobounding point for its $n$-multiple is in $E(L)$, and subtracting it from $nR$ gives a point in $E(M)$. This proves (4).

For arbitrary prime inputs (split, inert, or small), take any finite integer $b(p)\ge1$ at the selected primes and let $D_p=\Sha[p^{b(p)}]$. Choose an elementary-divisor basis of the finite group $D_p$, with generator orders $p^{a_{p,1}},\ldots,p^{a_{p,d_p}}$. Define
$$
          t(p)=\sum_{j=1}^{d_p}\max(a_{p,j},\lceil\log_p 8\rceil)
$$
and put $t(p)=0$ at unselected primes. There are independent point towers $L,M$ with normal closures $U,V$ as in (4), disjoint sets of ramified finite places and Northcott compositum $UV$, for which the mixed-point torsion $D$ in (4), identified with an original usual subgroup, satisfies
$$
 \Sha[p^{b(p)}]\ \subseteq\ D[p^\infty]\ \subseteq\ \Sha[p^{t(p)}]
                         \qquad (p\ \text{selected}).
                                                               \tag{5}
$$
All unselected primary parts are zero. In particular every primary part of this single mixed-point quotient is finite.

For the proof, at the block for $p$ process only the finitely many displayed generators once on each side. At the corresponding step the current restriction is a locally soluble class of order dividing $p^{a_{p,j}}$. The local-global period–index equality gives an actual divisor line bundle of degree its order, also when the restriction is trivial. Hence it has a line bundle of degree $n=p^{\max(a_{p,j},\lceil\log_p8\rceil)}$. Apply R2214 with this degree $n$, retaining the fixed bad and split places, isolated inertia and auxiliary torsion-field disjointness. The new actual point degree is exactly $n$, even though the normal closures may involve many smaller primes. All original listed classes split on both sides, and any class split on both sides is everywhere locally soluble by the disjoint-ramification argument of R2214. At every finite point-field stage the $p$-part of its degree is at most $p^{t(p)}$, irrespective of the number of subsequent stages at other primes. Transfer bounds by this same exponent every $p$-primary class killed over $L$, which proves the upper inclusion in (5). If there are finitely many nonzero packets the finite towers suffice; if none, the trivial fields suffice. The infinitude of the constructed extension is not a hypothesis in (1) or (5).

For the split-prime formula (1) one can also obtain the **exact** kernel as mixed-point torsion, even if the chosen packets vary with $p$. Here is the additional synchronization. Fix the bad rational prime $5$ of $E_{225}$, inert in $K$. All R2201 components split above $5$ over $K$. Let $m$ be the order of the finite elliptic torsion group over the quadratic completion $K_5$ and fix $F=K(E[m])$. Take the split primes under consideration sufficiently large that they do not divide $[F:K]$. Build the anticyclotomic normal components $U_p$ and a second symmetric-group normal tower $V$ alternately. The second tower makes each listed packet split, stays totally split over the rational primes ramified in $F$, over $5$, and over the previously ramified primes of $U$. Choose each new $U_p$ to have all its conductors away from previously ramified primes of $V$ and from those of $F$; this is only a finite exclusion at that time. Consequently $UF$ and $V$ are Galois over $\mathbf Q$ with disjoint sets of ramified finite places. Their intersection is $\mathbf Q$, since $\mathbf Q$ has no nontrivial number field unramified at all finite primes. The same holds for infinite extensions by taking finite Galois subextensions. Coprime degrees also give $F\cap U=K$ and hence $F\cap UV=K$.

As $UV$ embeds into $K_5$ we obtain $E(UV)_{\rm tors}\subseteq E(K)_{\rm tors}$. This group has odd order: the irreducible rational cubic $x^3+225$ has no root in a quadratic field. The second group $\operatorname{Gal}(V/\mathbf Q)$ fixes this torsion and has pro-$2$ abelianization. Thus the mixed differences vanish using the second factor in the homomorphism test of R2214: for fixed first coordinate, varying the second gives a continuous homomorphism to odd torsion. The proof of (4), which only used the vanishing of the mixed differences, applies to $B\subset U$ and $V$. Its kernel is exactly (1), since $V$ splits every $D_p$. In particular one has a single integral realization
$
 \left(E(BV)/(E(B)+E(V))\right)_{\rm tors}
                 \ \simeq\ \bigoplus_{p\in\mathcal P}D_p .
$
The total normal compositum can again have arbitrary height gaps: for an anticyclotomic update its generating new inertia survive over the previous normal stage, unramified at those primes; for a symmetric update use the isolated transposition over that previous stage as in R2214. The finite auxiliary $F$ can be included throughout. This synchronization concerns the stated sufficiently large split primes; (5) needs no exclusion.

The exact split-prime computation (1) and the all-prime upper bound (5) allow an arbitrary but finite precision at each different prime, chosen beforehand or existentially as in (2). To establish finiteness for the entire original primary group at infinitely many primes, one must still prove that the residual divisible image in (2) vanishes infinitely often, or supply a bound on the original groups independent of the chosen depth.
